---
name: frost
description: Frost, the design language of Wenxuan's site www.whexy.com, in light and dark, with a calm content mode (blog, docs, profile) and a richer dashboard mode (data, admin, tools). Use whenever a task designs, redesigns, builds, restyles or reviews UI that uses Frost or should look like whexy.com - a page, dashboard, component, chart or dark mode - and before choosing any color, size, component or layout there. Covers installing it, building pages and components, and a pass/fail review.
---

# Frost

Frost is glassmorphism on an Apple-like canvas: a flat canvas,
frosted-glass cards with soft colored glows behind them, opaque paper
for reading, neutral text, and one dusty-rose accent. It has a light
and a dark theme that follow the system unless the page picks one.

It is extracted from www.whexy.com (source: github.com/whexy/blog-1999).
Beyond what the site ships, the user decided charts, the dark theme,
status colors and the dashboard components ahead of the site.

## 1. Pick the mode

Tokens, type, color, the accent and both themes are shared. Everything
else depends on the mode:

| The screen is | Mode | Read |
| ------------- | ---- | ---- |
| A post, article, docs, about or profile page, a list of entries, an error page | **Content**: the blog. Clean, restrained, calm; one 720px reading column, paper, little decoration, motion only on hover | [references/content.md](references/content.md) |
| A dashboard, analytics, admin or settings screen, an internal tool, monitoring | **Dashboard**: richer and live. Full width, glows behind glass, status colors, controls that re-query, loading and live data | [references/dashboard.md](references/dashboard.md) |
| Both (a post with a live chart, docs with a settings form) | Ask the user which mode it is | |

## 2. Route by task

Paths are inside this skill's directory.

| Task | Read |
| ---- | ---- |
| Install Frost into a project, or `styles/frost/` is missing | [references/setup.md](references/setup.md) |
| Build or redesign a page, screen or section | [references/build-page.md](references/build-page.md), then the mode's reference |
| Show data (charts, figures, stats) | [references/charts.md](references/charts.md) |
| Add or change a component | [references/build-component.md](references/build-component.md) |
| Dark mode, or any color, size or motion choice | [references/foundations.md](references/foundations.md) |
| Review a screen, diff or PR | [references/review.md](references/review.md) |

To see either mode working, open a specimen in a browser and switch
its theme: [assets/content-specimen.html](assets/content-specimen.html),
[assets/dashboard-specimen.html](assets/dashboard-specimen.html),
[assets/charts-specimen.html](assets/charts-specimen.html). The first
two are built from the real classes; copy their markup.

## Files

| File | What it holds |
| ---- | ------------- |
| [assets/tokens.css](assets/tokens.css) | Every primitive, semantic and themed token, and the dark theme. The only source of values |
| [assets/components.css](assets/components.css) | Component classes for both modes (`glass-card`, `btn-glass`, `segmented`, `badge`, `data-table`, …) |
| [assets/charts.css](assets/charts.css), [assets/charts.ts](assets/charts.ts) | Chart classes and SVG geometry helpers |
| [assets/code.css](assets/code.css), [assets/prism-gruvbox.css](assets/prism-gruvbox.css) | Code blocks, footnotes, inline code, diagrams |
| [assets/fonts.ts](assets/fonts.ts) | next/font setup for Lato, Fira Sans, Noto Sans SC, JetBrains Mono |
| [assets/AGENTS.frost.md](assets/AGENTS.frost.md) | The design rules, pasted into the project's AGENTS.md |
| [assets/specimen.src.css](assets/specimen.src.css), [assets/specimen.css](assets/specimen.css) | The specimens' stylesheet, compiled from the files above |
| [references/foundations.md](references/foundations.md) | What each token is for; type, spacing, radius, shadow, motion, layout; light and dark |
| [references/content.md](references/content.md), [references/dashboard.md](references/dashboard.md) | Each mode's character, limits, dark appearance, blocks and page stacks |
| [references/components.md](references/components.md) | Every component: mode, when to use, default, good/bad example, states, dark |
| [references/charts.md](references/charts.md) | Chart forms, series colors, marks, axes, interaction, dark, chart blocks |
| [references/open-questions.md](references/open-questions.md) | Undecided choices the user decides |

## Ground rules

1. Values come from `tokens.css`. If none fits, ask; never add one.
2. Components come from `components.md`, from the screen's mode. If
   none fits, follow build-component.md, and ask before inventing a
   new look.
3. Pages are stacks of the mode's blocks and the chart blocks. If none
   fits, ask whether the section belongs.
4. Every screen works in both themes through tokens alone; pages never
   write `dark:`.
5. Anything in `open-questions.md` is the user's call.
