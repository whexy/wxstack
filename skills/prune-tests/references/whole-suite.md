# Purge a whole suite

For a suite that is slow, flaky and full of junk. The rules in `SKILL.md`
decide each test; this adds the evidence and the numbers. The result is one
pull request, left unmerged.

## 1. Baseline

Record the commit, the number of tests, the suite's time, CI wall time (median
of recent runs), and how often CI failed and then passed on the same commit.

Run the full suite 10 times on an unchanged tree to find flakes, with the
worker count and memory limited to what the machine can spare. Vary the test
order if the runner can. If one run takes very long, repeat fewer times and
say so. Save the time and result of each test.

## 2. Find the tests that earned their place

Go through the last 30 days, or longer in a quiet repository: failed CI runs
on pull requests, and failed test runs in local agent history if you can read
it. A test that failed and led to a change in the product code caught a real
mistake. Mark it **proven**. Tests added with a bug fix are proven too.

A proven test stays, or is merged into one that catches the same failure. That
a test never failed is not a reason to remove it.

## 3. Sort the rest

Give each test file and the code it covers to an agent; small, cheap models are
enough. Each test gets keep, trim or delete, with the reason. Besides the
cases in `SKILL.md`, look for tests that:

- cannot fail, whatever the code does;
- repeat what the type checker already proves;
- test the framework or a library instead of this project;
- check that a removed feature is still gone, with no requirement behind it.

Then have a separate agent argue for keeping each test marked delete, by naming
a regression only that test would catch. Keep it if one exists. For tests of
payments, auth, permissions, data loss or migrations, prove the redundancy by
breaking the code and watching a surviving test fail.

A flaky test is not junk by itself. If it guards real behavior, fix the wait,
the shared state or the clock that makes it flaky.

## 4. Verify

Run the suite 10 times again. Compare coverage with the baseline, and explain
each line that lost it. If CI wall time did not drop, find what holds it up:
usually setup, one slow shard, or a step beside the tests. Load the
`speed-up-ci` skill for that if it is installed, and put its fixes in separate
pull requests.

Put a before and after table in the description: tests, suite time, CI wall
time, flaky tests, coverage. List what was deleted, grouped by reason, and the
tests the reviewer should look at because the evidence was weakest.
