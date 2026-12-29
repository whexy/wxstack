---
name: audit-slop
description: Audit a whole codebase for slop, the junk agents leave behind - dead wrappers, needless compatibility code, impossible error handling, duplicated logic, comments that repeat the code, tests that cannot fail - and report what can go, with evidence. Use when the user asks for a slop audit, an anti-slop pass, or to find and remove AI-generated cruft. Not for reviewing one diff.
---

# Audit Slop

Slop is code that costs reading and maintenance and gives nothing back. It is
judged by what the code does, never by who or what wrote it.

The audit changes no code. Its result is a report the user picks from.

## 1. Set the scope

Record the commit you audit. List every tracked source, test, script and
config file with its line count. Leave out generated, vendored and lock files,
and name what you left out. Read the project's instruction files: a pattern
they ask for is not slop.

Split the files into groups that belong together, each small enough for one
agent to read in full. Keep the list; it proves coverage at the end. If the
repository is too large to read completely, agree on a part with the user
instead of sampling.

## 2. Fix the catalog

Start from this one. Add patterns you see in this project's language and
history; search the web for examples when the stack is unfamiliar.

| Type | Looks like | Not slop when |
| --- | --- | --- |
| Empty layer | a wrapper, interface or factory with one caller that adds nothing | it is a boundary the project swaps, mocks or publishes |
| Dead code | unused exports, flags nobody sets, unreachable branches | something outside the import graph uses it |
| Ghost compatibility | shims, aliases and migrations for versions nobody runs | stored data, old clients or forks still need it |
| Impossible case | checks for states the types or callers rule out; a catch that hides the error | the value crosses a trust boundary: user input, network, disk |
| Copy | the same logic written again beside an existing helper | the copies change for different reasons |
| Reinvention | hand-written code for what the platform or an installed dependency does | it avoids a known bug or cost |
| Noise comment | restates the code, tells the edit's history, marks sections | it gives a reason the code cannot show |
| Empty test | cannot fail, tests its own mock, repeats the types | it is the only check on a real contract |
| Speculation | options, hooks and generality with one use | a second use is already planned |
| Stale text | docs, examples and TODOs for things that are gone | |

## 3. Read everything

Give each group to an agent with the catalog. It reads every line, not search
hits. For each finding it returns: file and line range, type, what the code
does now, why it looks unneeded, and how many lines can go. It also reports
real bugs, separately, and lists the files it read.

Afterwards, one agent looks for duplication across groups, which no group's
reader can see.

Use the harness's subagents, as many at once as the machine and the usage
limits allow. Without subagents, go through the groups in order yourself.

## 4. Defend the code

Give each finding to a second agent that did not make it. Its job is to prove
the code is **needed**. No import is not proof that nothing uses it. It checks:

- config files, entry points, package exports, build and CI scripts;
- dynamic loading, reflection, dependency injection, names built from strings;
- templates, generated code, SQL, and other languages in the repository;
- what outsiders use: public API, CLI flags, environment variables, file
  formats, forks;
- `git log` and `git blame` for the reason it was added, and any linked issue.

The verdict is `remove`, `keep` or `unsure`, with the evidence. Keep the
finding only on `remove`; list `unsure` ones as questions for the user. When
a run can settle it cheaply, delete the code in a scratch worktree and run the
checks. Confirm each reported bug the same way, with a reproduction where
possible.

## 5. Merge and report

Merge overlapping findings so each line counts once. Check that every file in
scope was read, and say which were not. Then report:

1. Lines that can go, out of the lines in scope, and the commit.
2. One row per group of findings that can be removed together: type, places,
   lines, risk (high, medium, low), and what makes it risky.
3. The clearest examples, with file and line.
4. Real bugs, most severe first.
5. Questions: the `unsure` findings.
6. The two or three habits that produced most of it, and the instruction or
   lint rule that would stop each.

Order the groups by lines saved at the lowest risk. For a large report, write
the full list of findings to a file outside the repository and link it.

## When the user picks groups to remove

Check the findings again if the code has moved since the audited commit.
Make one pull request per group, deletions only: no renames, no rewrites, no
fixes along the way. Bugs get their own pull requests. Run the project's full
checks, and give the lines removed and the evidence that nothing used them.
Leave the pull requests unmerged. For tests, follow the `prune-tests` skill if
it is installed.
