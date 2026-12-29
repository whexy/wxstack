---
name: hunt-wins
description: Hunt a codebase for what makes users wait or costs money - slow startup and rendering, repeated database trips, over-fetching, missing caches, large payloads, noisy logs, idle jobs - and deliver measured wins, one pull request each. Use when the user asks for performance wins, a 10x win hunt, or to cut hosting, database or API costs. Not for CI time or for one known slow function.
---

# Hunt Wins

**No number, no theory.** A candidate without a measurement is a guess and
does not get built.

If the user only wants to know what is slow or expensive, stop after step 3
and report.

## 1. Learn what matters

- Find the paths users take most and the work that runs most: traces, logs,
  metrics, query statistics, job schedules.
- Find what the project pays for or runs out of. Read bills and usage where
  you already have access. On hardware the user owns, count CPU, memory, disk
  and traffic instead of money. When only the user can supply a bill or a
  login, ask early and go on with the rest.
- Pick a few baselines a user or a bill would notice, such as time to a usable
  page, p95 of an endpoint, queries per request, or bytes per load. Write down
  how to repeat each measurement.

Measure production read-only. Never run load tests or expensive queries
against it; use a local copy with realistic amounts of data, since an almost
empty database hides most wins.

## 2. Hunt

Give each area that exists in this project to its own agent: startup,
rendering, network and payloads, database, caching, memory, background work,
logs and telemetry, third-party calls. Each one measures what happens today,
then returns candidates with the number, the cause in the code, the expected
gain and how to verify it.

Look first for work that need not happen: the same data fetched twice, a query
per row, columns and rows nobody reads, polling where an event exists,
recomputing what did not change. Making needed work faster comes second.

## 3. Try to prove each one wrong

A separate agent gets each candidate and argues against it: the path is rare,
the measurement was cold or on unreal data, the time only moves elsewhere, a
cache would serve stale or another user's data, the gain is within noise. Drop
what does not survive, and keep a list of what was dropped and why, so later
rounds do not raise it again.

Rank the survivors by size of win and risk (high, medium, low).

## 4. Build

One small pull request per win, each by its own agent in its own worktree.
Run benchmarks one at a time: agents that share a machine spoil each other's
numbers.

- Measure before and after with the same method, data and machine, several
  times. Report the median and the spread.
- Try the bad conditions that apply: a very large account, a slow or dropped
  connection, an old device, a cold cache, concurrent writes.
- Behavior stays the same. If a win needs a visible change, such as slightly
  stale data, say so at the top and let the user decide.
- Billing, auth, migrations and deleting data are high risk. Propose those
  and wait for a yes before building.

Start each pull request description with:

```text
Win: <what got better>, 1.8 s -> 240 ms p95 (-87%), n=20
Why it matters: <how often it happens, or what it costs>
Risk: low. <what could break, and how to undo it>
```

Follow each pull request until CI is green, and try to bring its risk down
before you hand it over.

## 5. Go again

Start each new round with a fresh agent that knows the baselines, the wins
found and the list of dropped ideas, and ask what else can go. The first wins
found are rarely the biggest, so have it look where nobody has yet. Stop when
two rounds in a row find nothing worth shipping, or at the budget the user
set. Do not pad the list with tiny ones.

Finish with the pull requests, biggest win at lowest risk first, the baselines
before and after, the ideas dropped, and what waits for the user's decision.
Leave every pull request unmerged.
