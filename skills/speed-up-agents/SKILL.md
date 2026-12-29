---
name: speed-up-agents
description: Audit the history of coding agents in a repository (Claude Code, Codex, OpenCode) for slow tool calls, waiting, repeated failures, and CPU, memory or disk limits, then fix the tooling behind the biggest ones. Use when the user says agents are slow, wait too long or overload the machine, or asks which tooling to improve for them.
---

# Speed Up Agents

Agents repeat the same commands hundreds of times. This skill finds from real
history where that time and compute go, and fixes the repository or the
workflow. If the user only wants to know where it goes, stop after step 3 and
report.

History holds private prompts and sometimes secrets. Read it locally, never
copy it into a pull request, an issue or an outside service, and quote only
commands and timings.

## 1. Collect

`scripts/tool_times.py`, in this skill's directory, totals tool calls from the
local history of Claude Code, Codex and OpenCode. It prints program names,
never arguments:

```sh
python3 <skill directory>/scripts/tool_times.py --repo <repository name> --days 30
```

`--repo` matches any session whose working directory contains the text, so
worktrees count too. It covers one machine. If the user works on several, run
it on each one you can reach. For another agent, find its history and look at
the format before you count anything.

The first lines show how far back each agent's history goes. If that is too
short to judge, say so.

## 2. Read the numbers correctly

- A long call is not always a slow one. It can hold a wait for the user's
  permission, a deliberate wait for CI, or a subagent's whole run.
- A command sent to the background returns at once. Its real cost shows up in
  the calls that wait for it.
- Calls overlap, so their sum is more than the time the user waited.
- The script counts a call that never returned as `unfinished`. Those are
  often the worst: a hang, a killed process, a restart.

For the biggest rows, open some of the sessions and find out what happened.
Look for:

- **Waiting**: slow builds, tests, type checks and installs; fixed sleeps and
  polling.
- **Running too much**: the full suite for a one-file change, because no
  narrower command exists or no instruction names it.
- **Doing it again**: the same command retried after the same error, a cold
  install in each worktree, facts rediscovered in each session.
- **Limits**: exit code 137, "out of memory", "no space left", load far above
  the core count, several agents building at once. Compare with the machine's
  logs from the same time.
- **Output**: huge logs that fill the context and make the agent rerun a
  command with a filter.

## 3. Challenge and rank

Reproduce each candidate now and time it; history may describe a problem
already fixed. Then have a separate agent try to prove it wrong. Estimate the
gain as time saved per call times calls in 30 days, and rank by that and by
risk (high, medium, low). Look for the changes that save 10x, not 10%.

## 4. Fix

Prefer the first of these that solves it:

1. Make the command itself cheaper: caching, incremental builds, a shared
   package store across worktrees, a warm service.
2. Add a narrow command: one test file, one package, changed files only.
3. Limit it: set worker counts and memory so several agents fit on the
   machine, and queue the heaviest jobs behind a lock.
4. Make it say less: a short result on success, the full error on failure.
5. Write one line in the project's agent instructions. An instruction costs
   every session, so use it only for what tooling cannot solve.

One pull request per fix, in its own worktree, measured before and after with
the same command on the same quiet machine. Report peak memory too when
compute is the problem. Full checks still have to run somewhere before a
merge. Changes outside the repository, such as machine or agent settings, are
proposals for the user.

Start each pull request description with:

```text
Agent win: `<command>` 94 s -> 11 s (-88%), n=5
30 days: 210 calls, about 4.8 h less waiting (estimate)
Risk: low. <what could break, and how to undo it>
```

Finish with the pull requests, biggest win at lowest risk first, then the
proposals and what the history could not show. Leave every pull request
unmerged. To check the effect later, run the script again over the days after
the merge.
