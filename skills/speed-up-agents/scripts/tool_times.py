"""Total the time coding agents spent in tool calls, from local history.

Reads Claude Code, Codex and OpenCode history without changing it. Prints
tool and program names only, because arguments can hold secrets.
"""

import argparse
import json
import math
import os
import re
import sqlite3
import statistics
import sys
import time
from collections import defaultdict
from datetime import datetime
from pathlib import Path

HOME = Path.home()
# Programs whose first argument names the actual work.
SUBCOMMANDS = set(
    "git gh npm pnpm yarn bun npx cargo go nix docker kubectl make just uv "
    "turbo woodpecker-cli systemctl terraform".split()
)
# Glue around the command that takes the time.
GLUE = set(
    "cd echo printf cat head tail grep rg sed awk tee wc sort uniq tr cut ls "
    "true export set source done fi for break test [ exit".split()
)
WRAPPERS = {"timeout", "time", "env", "sudo", "nice", "command", "exec"}
WRAPPERS |= {"if", "then", "else", "while", "until", "do", "!"}


def label(command):
    """Name the programs in a shell command, without their arguments."""
    # Heredoc bodies and quoted text are data, not commands.
    command = re.sub(
        r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n.*?(\n\s*\2\b|\Z)", r"\3", command, flags=re.S
    )
    command = re.sub(r"'[^']*'|\"(?:\\.|[^\"\\])*\"", "_", command, flags=re.S)
    names = []
    for part in re.split(r"&&|\|\||[;|\n]", command):
        words = part.split()
        while words and (
            re.match(r"\w+=", words[0])
            or words[0] in WRAPPERS
            or re.fullmatch(r"[\d.]+[smh]?", words[0])
        ):
            words.pop(0)
        if not words or not re.fullmatch(r"[\w./\[][\w./+-]*", words[0]):
            continue
        name = os.path.basename(words[0])
        if name in SUBCOMMANDS and len(words) > 1:
            if re.fullmatch(r"[a-z][a-z:-]*", words[1]):
                name += " " + words[1]
        if name not in ("", "_") and name not in names:
            names.append(name)
    work = [n for n in names if n not in GLUE] or names[-1:]
    return "$ " + " + ".join(work[:3]) if work else "$ (other)"


def lines(path):
    with open(path, errors="replace") as file:
        for line in file:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict):
                yield row


def seconds(stamp):
    return datetime.fromisoformat(stamp.replace("Z", "+00:00")).timestamp()


def recent(root, since):
    if root.is_dir():
        for path in root.rglob("*.jsonl"):
            if path.stat().st_mtime >= since:
                yield path


def claude(repo, since):
    root = Path(os.environ.get("CLAUDE_CONFIG_DIR") or HOME / ".claude")
    for path in recent(root / "projects", since):
        calls = {}
        for row in lines(path):
            message = row.get("message")
            content = message.get("content") if isinstance(message, dict) else None
            if not isinstance(content, list) or not row.get("timestamp"):
                continue
            at = seconds(row["timestamp"])
            for item in content:
                if not isinstance(item, dict):
                    continue
                if item.get("type") == "tool_use" and repo in (row.get("cwd") or ""):
                    name = item.get("name", "?")
                    command = (item.get("input") or {}).get("command")
                    if isinstance(command, str):
                        name = label(command)
                    calls[item.get("id")] = (name, at)
                elif item.get("type") == "tool_result":
                    call = calls.pop(item.get("tool_use_id"), None)
                    if call:
                        failed = bool(item.get("is_error"))
                        yield item["tool_use_id"], *call, at - call[1], failed
        for key, (name, at) in calls.items():
            yield key, name, at, None, False


def codex(repo, since):
    root = Path(os.environ.get("CODEX_HOME") or HOME / ".codex")
    for folder in ("sessions", "archived_sessions"):
        for path in recent(root / folder, since):
            for row in lines(path):
                item = (row.get("payload") or {}).get("item")
                if not isinstance(item, dict) or item.get("type") != "CommandExecution":
                    continue
                if repo not in (item.get("cwd") or "") or not row.get("timestamp"):
                    continue
                took = item.get("duration")
                if isinstance(took, dict):
                    took = took.get("secs", 0) + took.get("nanos", 0) / 1e9
                command = item.get("command") or ""
                if isinstance(command, list):
                    command = command[-1] if command else ""
                failed = item.get("exit_code") not in (0, None)
                at = seconds(row["timestamp"]) - (took or 0)
                yield item.get("id"), label(command), at, took, failed


def opencode(repo, since):
    data = Path(os.environ.get("XDG_DATA_HOME") or HOME / ".local/share")
    path = data / "opencode/opencode.db"
    if not path.is_file():
        return
    db = sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)
    query = """select part.id, part.data, part.time_created from part
               join session on session.id = part.session_id
               where part.time_created >= ? and instr(session.directory, ?) > 0"""
    for key, raw, created in db.execute(query, (since * 1000, repo)):
        part = json.loads(raw)
        if part.get("type") != "tool":
            continue
        state = part.get("state") or {}
        command = (state.get("input") or {}).get("command")
        name = label(command) if isinstance(command, str) else part.get("tool", "?")
        span = state.get("time") or {}
        took = None
        if "start" in span and "end" in span:
            took = (span["end"] - span["start"]) / 1000
        yield key, name, created / 1000, took, state.get("status") == "error"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default="", help="text in the working directory")
    parser.add_argument("--days", type=float, default=30)
    parser.add_argument("--top", type=int, default=30, help="rows to print")
    args = parser.parse_args()
    since = time.time() - args.days * 86400

    rows = defaultdict(lambda: {"took": [], "failed": 0, "unfinished": 0})
    for agent, read in (("claude", claude), ("codex", codex), ("opencode", opencode)):
        seen, oldest = set(), None
        try:
            for key, name, at, took, failed in read(args.repo, since):
                # Resumed and forked sessions repeat earlier calls.
                if at < since or key in seen:
                    continue
                seen.add(key)
                oldest = min(oldest or at, at)
                row = rows[agent, name]
                if took is None:
                    row["unfinished"] += 1
                else:
                    row["took"].append(max(took, 0))
                    row["failed"] += failed
        except sqlite3.Error as error:
            print(f"{agent}: cannot read history: {error}", file=sys.stderr)
        first = f", oldest {datetime.fromtimestamp(oldest):%Y-%m-%d}" if oldest else ""
        print(f"{agent}: {len(seen)} calls{first}")

    layout = "{:>8} {:>6} {:>8} {:>8} {:>8} {:>6} {:>10}  {:<8} {}"
    head = "total_h calls median_s p90_s max_s failed unfinished agent call"
    print("\n" + layout.format(*head.split()))
    ranked = sorted(rows.items(), key=lambda pair: -sum(pair[1]["took"]))
    for (agent, name), row in ranked[: args.top]:
        took = sorted(row["took"]) or [0]
        print(
            layout.format(
                f"{sum(took) / 3600:.2f}",
                len(row["took"]) + row["unfinished"],
                f"{statistics.median(took):.1f}",
                f"{took[math.ceil(0.9 * len(took)) - 1]:.1f}",
                f"{took[-1]:.0f}",
                row["failed"],
                row["unfinished"],
                agent,
                name,
            )
        )


if __name__ == "__main__":
    main()
