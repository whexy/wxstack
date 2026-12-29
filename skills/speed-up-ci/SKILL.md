---
name: speed-up-ci
description: Make a repository's CI faster and cheaper on GitHub Actions or Woodpecker - measure where the time goes, fix the critical path, and deliver one pull request per win with before and after numbers. Use when the user says CI is slow, expensive or flaky, or asks to clean up, speed up or parallelize it.
---

# Speed Up CI

Aim for at least half the wall time a person waits for on a pull request. If
the user only asks what is slow, stop after step 3 and report.

## 1. Measure

Find every CI system the repository uses (`.github/workflows/`,
`.woodpecker.yaml`, `.woodpecker/`) and measure each. Take the last 30 days,
or at least 20 runs, per event (pull request, push, tag):

- **Wall time**: from the event to the last required check, median and p90.
- **Queue time**: from created to started. A faster job does not fix a full
  queue.
- **Runner time**: the sum of all jobs. This is the cost.
- **Step times**: which steps form the critical path.
- **Flakes**: a failure followed by a pass on the same commit.
- **Repeats**: the same tree checked more than once, such as on the pull
  request and again after the merge.

GitHub Actions:

```sh
gh run list --workflow <file> --limit 100 --json databaseId,event,headSha,attempt,conclusion,createdAt,startedAt,updatedAt
gh run view <id> --json jobs
```

A run's `startedAt` moves when it is re-run; `createdAt` does not. Leave
re-runs out of the timings and count them as flake candidates.

Woodpecker (times are Unix seconds, and `--output json` prints a table, so use
a template):

```sh
woodpecker-cli pipeline ls <owner/repo> --limit 200 --output \
  'go-template={{range .}}{{.Number}} {{.Event}} {{.Status}} {{.Created}} {{.Started}} {{.Finished}} {{.Commit}}{{"\n"}}{{end}}'
woodpecker-cli pipeline ps <owner/repo> <number> --format '{{ .step.Name }} {{ .step.Started }} {{ .step.Stopped }} {{ .step.State }}'
woodpecker-cli pipeline log show <owner/repo> <number> <step>
```

Read the full log of one typical run of each slow job. Split its time into
setup, download, build, test and upload.

## 2. Look for wins

Only the critical path shortens the wait; work beside it only saves cost. Look
in this order, since each kind makes the next one smaller:

1. **Do not run it.** Checks repeated on an identical tree, jobs whose inputs
   did not change, superseded runs that keep running, steps whose output
   nobody uses.
2. **Do not redo it.** Dependency and build caches with the right key.
   Compare the restore and save time with what the cache saves, and check in
   the logs that it hits. A cache of a few seconds of work is a loss.
3. **Do less of it.** Shallow clones, smaller images, no emulated
   architectures, building an artifact once and handing it to later jobs.
4. **Do it at the same time.** Split independent checks, shard slow tests.
   Each new job pays for its own setup, so compare that with the time it
   saves.
5. **Use the machine.** Test workers and build jobs that match the cores the
   job really has. In a container, tools often count the host's cores
   instead, which slows the step or gets it killed.
6. **Use a better machine.** See below.

Slow or flaky tests are often the critical path. Fix their setup, waits and
isolation here. To remove tests, load the `prune-tests` skill if it is
installed; never delete or skip a test here just because it is slow.

### GitHub Actions

- `concurrency` with `cancel-in-progress` for pull requests, never for
  releases or deploys.
- A required check skipped by a workflow-level `paths` filter stays pending
  and blocks the merge. Filter inside the workflow with a job `if:` instead.
- When stock runners are the limit after the steps above, compare larger
  GitHub runners, hosted alternatives such as Blacksmith and Depot, and any
  runners the user already hosts. Look up current prices. A new vendor sees
  the code and secrets and costs money, so propose it and let the user decide.

### Woodpecker

- Steps run one after another until a step has `depends_on`; from then on the
  whole workflow follows the graph, and a step without it starts at once. Give
  every step its real dependencies in the same change.
- Steps of one workflow share a workspace. Separate workflows do not, can land
  on different agents, and each clone again. Prefer parallel steps for work
  that shares an install; use workflows for work that shares nothing.
- Parallel steps that write the same directory race. Check caches,
  `node_modules` and build output.
- Self-hosted capacity is finite. Compare the summed CPU and memory of
  parallel steps with the agent's limits, and check that the queue time of
  other repositories does not grow.
- A step killed without an error in its log usually hit its memory limit.
- Run `woodpecker-cli lint --strict` on the changed file, with the
  `--plugins-privileged` list the server allows.

## 3. Challenge and rank

For each candidate, write down the measured time it removes and whether it is
on the critical path. Then have a separate agent try to prove it wrong: the
time is not on the critical path, the cache cannot hit, the skipped check
catches something, a required check changes its name. Drop what does not
survive.

Rank the rest by size of win and risk (high, medium, low). Dropping a check,
or changing release, deploy or secret handling, is never low risk.

## 4. Build

One branch and one pull request per win, each in its own worktree. If two wins
edit the same lines, stack them and say so.

- Keep the same checks and the same ability to fail. After restructuring,
  break something on purpose on the branch, see the right check go red, and
  remove the breakage before handing over.
- Keep required check names, or list the ruleset change the user has to make.
- Never move a secret into a job that runs code from outside contributors.
- Measure on real CI: at least three runs with a cold cache if caching
  changed, and three with a warm one. Report medians. One fast run proves
  nothing.
- If the time did not drop, find what holds it up or close the attempt. Do
  not open a pull request for a win you could not measure.

Start each pull request description with:

```text
CI win: 6m10s -> 3m40s median wall time on pull requests (-41%), n=5
30 days: 82 h -> 49 h runner time, from 800 runs (estimate, ~$X saved)
Risk: low. <what could break, and how to undo it>
```

Give money only for runners that are billed, at a price you looked up. For
self-hosted CI, give hours.

## 5. Report

List the pull requests, biggest win at lowest risk first, with their numbers.
Add what you tried and dropped, and the wall time to expect once all are
merged; wins on the same path do not add up. Leave every pull request
unmerged.
