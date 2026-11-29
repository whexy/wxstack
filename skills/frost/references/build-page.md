# Build a page or section from blocks

Read first: the reference of the page's mode
([content.md](content.md) or [dashboard.md](dashboard.md)),
[components.md](components.md), [foundations.md](foundations.md), and
the rules in [`../assets/AGENTS.frost.md`](../assets/AGENTS.frost.md).
If the page shows data, also [charts.md](charts.md).

If `styles/frost/tokens.css` is missing from the project, follow
[setup.md](setup.md) first.

## 1. Pick the mode

| The page is | Mode |
| ----------- | ---- |
| A post, article, docs, about or profile page, a list of entries, an error page | Content |
| A dashboard, analytics, admin or settings screen, an internal tool, monitoring | Dashboard |
| Both (a post with a live chart, a docs page with a settings form) | Ask the user |

A redesign keeps the page's mode unless the user says otherwise.

## 2. Write the stack before any code

List the page top to bottom as named blocks, in the format of the
"Pages as stacks" table of its mode:

```
Page shell › Site header › space-y-8 [Profile hero, Entry list]
Dashboard shell › App header › [lg:grid-cols-3: (Metric hero, Chart card) | lg:col-span-2 (Chart card)] › Breakdown table
```

For every section, name the block it is (the mode's blocks, or the
chart blocks in charts.md). If a section matches no block:

- It is a known block with different content (a different list, a
  different identity) → reuse the block.
- It needs a new shape → **stop and ask the user** whether it belongs.
  Show the user the stack and the section that does not fit. A screen
  that needs a new block is a design decision, not an implementation
  detail.

## 3. Build each block from its recipe

- Start from the mode's shell (or the Notion/404 exceptions only if
  the page is one of those). For a dashboard,
  [`../assets/dashboard-specimen.html`](../assets/dashboard-specimen.html)
  is a full page to copy from; for content,
  [`../assets/content-specimen.html`](../assets/content-specimen.html).
- Copy each block's structure and classes, then fill in the content.
  Keep its spacing, padding, radius and breakpoints.
- Inside blocks, use components from components.md that belong to the
  page's mode, at their default variant. Their states are the only
  states.
- Between top-level blocks: `space-y-8` (content), `gap-6` around the
  header and `gap-8` between cards (dashboard).
- Write colors as semantic tokens (`text-ink-muted`, not
  `text-neutral-500`), and nothing theme-specific: no `dark:`.
- Dashboard: wire loading (`aria-busy` on the shell), one data source
  for every view, and persisted control choices
  ([dashboard.md](dashboard.md#dynamics)).

## 4. Write only useful copy

Every line is data, identity, navigation, an action or a state. No
taglines, eyebrow labels, or description paragraphs added to fill
space. If a block needs text you do not have (a name, a role, nav
labels), ask.

## 5. Check the breakpoints and both themes

Render (or reason through) these widths, each in light and with
`data-theme="dark"` on `<html>`:

| Width | Expect |
| ----- | ------ |
| 390 | Page-level cards edge to edge and square; content: header nav on its own row, hero photo above text; dashboard: header controls wrap under the name |
| 768 | Rounded cards with gutters; content: hero side by side, prose at `prose-lg` |
| 1280 | Content: TOC rail in the right gutter (articles with 2+ headings); dashboard: cards in the `lg` grid |

In dark, everything must stay legible with no change to the page's
markup; if something does not, it needs a token, so ask.

## 6. Review

Follow [review.md](review.md) on the files you changed and fix every
**fail**. Do not ship with an unresolved fail.

## 7. Report

Give the page's mode and stack, the files you changed, and any open
question you hit (with its number from open-questions.md).
