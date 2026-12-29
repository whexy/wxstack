# wxstack

Agent skills by [Wenxuan Shi](https://github.com/whexy). Each one is a
folder under [`skills/`](skills) holding a `SKILL.md`, the
[Agent Skills](https://agentskills.io/) format that Claude Code, Codex,
OpenCode, Cursor and most other coding agents read.

## Install

```sh
npx skills add whexy/wxstack
```

The [`skills`](https://github.com/vercel-labs/skills) CLI asks which skills
and agents to install for. Pass `--skill <name>` to pick skills, `-g` to
install for every project.

Claude Code can also install each set as a plugin:

```sh
claude plugin marketplace add whexy/wxstack
claude plugin install frost@wxstack
```

## Skills

### Frost

The design language of [www.whexy.com](https://www.whexy.com), for projects
that should look like it, in light and dark.

| Skill | Use it to |
| ----- | --------- |
| [frost](skills/frost/SKILL.md) | Design, build or review UI in Frost: a calm content mode for posts and docs, a richer dashboard mode for data and tools. It also installs Frost into a project |

### Ownership

Keeping ownership of work an agent produced. The middle of the work — writing,
iterating, debugging — moves to the model; what stays with you is the framing
before it starts and the evidence after it ends. Each skill below covers one
moment, and none of them run on their own.

| Skill | Use it to |
| ----- | --------- |
| [brief](skills/brief/SKILL.md) | Turn a vague intent into a hypothesis, a brief and a definition of done, before any work starts |
| [audit](skills/audit/SKILL.md) | Collect evidence from returned work, extract the decisions made on your behalf, and apply the sign-off gate |
| [fresh-eyes](skills/fresh-eyes/SKILL.md) | Get a second read from a reviewer that shares none of your context |
| [counter](skills/counter/SKILL.md) | Have a different model argue the strongest case against a position you have already taken |
| [exam](skills/exam/SKILL.md) | Get a report and a quiz on the work, to find out whether you understand it well enough to sign |
| [postmortem](skills/postmortem/SKILL.md) | Recover what you left unspecified, and record what you stopped practising |

The moments they serve:

```
before the task      brief
work in progress     nothing, deliberately
returned, undecided  audit -> fresh-eyes -> counter -> exam
decision             audit (gate step)
after the decision   postmortem
```

Install them together to get the whole loop:

```sh
claude plugin install ownership@wxstack
```

### Workflow

Habits for a repository's day-to-day work.

| Skill | Use it to |
| ----- | --------- |
| [ship-pr](skills/ship-pr/SKILL.md) | Commit, rebase, open a pull request, watch CI and rebase-merge it, or stop before the merge |
| [nix-blueprint](skills/nix-blueprint/SKILL.md) | Find where a file goes, and which output it becomes, in a flake built with numtide/blueprint |
| [own-fork](skills/own-fork/SKILL.md) | Fork an upstream project onto your own stack, keep your commits rebased on it, and let an agent repair failed syncs and builds |
| [prune-tests](skills/prune-tests/SKILL.md) | Remove redundant tests, or purge a whole slow and flaky suite, while preserving coverage for distinct regressions |

### Upkeep

Improving a whole codebase. Each skill measures first, has a second agent
attack every finding, and leaves its pull requests for you to merge. Adapted
from [Theo's prompts](https://x.com/theo/status/2136193752117252340).

| Skill | Use it to |
| ----- | --------- |
| [speed-up-ci](skills/speed-up-ci/SKILL.md) | Make GitHub Actions or Woodpecker CI faster and cheaper, one pull request per win |
| [audit-slop](skills/audit-slop/SKILL.md) | Find the junk agents leave in a codebase, with evidence that it can go |
| [hunt-wins](skills/hunt-wins/SKILL.md) | Find and fix what makes users wait or costs money |
| [speed-up-agents](skills/speed-up-agents/SKILL.md) | Find slow tool calls and compute limits in agent history, and fix the tooling behind them |
| [token-burner](skills/token-burner/SKILL.md) | Have a T3 Code super thread spend leftover quota on all of the above at once |

### celld

Working on [celld](https://celld.dev), a self-hosted runtime for Cloudflare
Workers-style apps: one fleet of nodes serves one app from an object-storage
bucket.

| Skill | Use it to |
| ----- | --------- |
| [celld](skills/celld/SKILL.md) | Build, run locally, deploy, debug and operate Workers on a celld fleet |

## License

[MIT](LICENSE)
