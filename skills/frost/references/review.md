# Review a screen against Frost

A fixed checklist of search commands and yes/no checks, with a
pass/fail report. Run every check below, in order, and report every
check, including the ones that pass. Do not skip a check because it
"obviously" passes, and do not add checks of your own; put other
observations under "Notes" in the report.

Reference files: [foundations.md](foundations.md) (including the
**Off-scale values** table), [components.md](components.md), the
screen's mode ([content.md](content.md) or
[dashboard.md](dashboard.md)), [charts.md](charts.md),
[open-questions.md](open-questions.md).

## Results

Each check ends in one result:

- **pass**: no hits, or every hit is allowed by the check's rule.
- **known**: the only hits are values listed in the Off-scale values
  table, in the same component the table names. Reproducing the site
  is allowed; report them so they stay visible.
- **fail**: any other hit. It must be fixed before shipping.
- **ask**: the hit touches an open question. Name the question number.

## 0. Scope

Pick the mode from the request:

- **Diff mode** (a PR, a branch, "review my change"): the files are
  `git diff --name-only <base>...HEAD` plus uncommitted changes,
  limited to `*.tsx *.jsx *.ts *.css *.mdx *.html`. Only hits on lines
  the change added or modified count (check with
  `git diff -U0 <base> -- <file>`).
- **Screen mode** ("review the home page"): the files are the route's
  page and layout files and every component they render, recursively,
  within the project.

Never review `styles/frost/**`; those files are the shared system.
Write the file list into the report.

Name the screen's **mode**, content or dashboard
([build-page.md](build-page.md#1-pick-the-mode)). Checks marked with a
mode apply to that mode only. A screen whose mode is unclear is
**ask**.

Set `FILES` to that list. Every command below runs as written, with
ripgrep (`rg`), from the project root.

## 1. Mechanical checks

Run each command exactly as written; it prints the hits. Then apply the
rule.

**C1 Raw colors**

```sh
rg -n -e '#[0-9a-fA-F]{3,8}\b' -e 'rgba?\(' -e 'oklch\(' -e 'hsla?\(' $FILES
```

Fail, except a lookup table of third-party data colors with a comment
naming the source (e.g. GitHub language colors).

**C2 Arbitrary values**

```sh
rg -no '[a-z0-9:-]+-\[[^\] ]+\]' $FILES
```

Pass only: `scale-[1.02]`; the Prose link classes
`prose-a:shadow-[inset_0_-0.4rem_0_var(--color-accent-band)]` and
`prose-a:duration-[0.25s]`; `min-h-[80vh]` in the Page shell and Dashboard shell;
`mt-[25vh]` in the Error card; `right-[max(...)]` and `max-h-[70vh]` in
the TOC rail. Anything else fails, or is **known** per the Off-scale
values table.

**C3 Non-neutral grays**

```sh
rg -n '\b(gray|slate|zinc|stone)-[0-9]' $FILES
```

Any hit fails.

**C4 Undeclared palette colors**

```sh
rg -no '\b(red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose)-[0-9]+' $FILES \
  | rg -v ':(blue-(100|200|500|600)|cyan-(200|600)|purple-(50|200|500)|pink-(100|200|500)|yellow-(200|600)|orange-(100|200|500|600)|red-(50|100|200|500|700))$'
```

Any hit fails: either tokens.css does not declare it, so the class
generates no CSS, or it is a status primitive (`emerald`, `amber`,
`red-300`) that pages reach only through the status tokens.

**C5 Hue used for meaning**

```sh
rg -no '\b(text|bg|border|ring|outline|fill|stroke|shadow|decoration)-(red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|blue|indigo|violet|purple|fuchsia|pink|rose)-[0-9]+' $FILES
```

Pass only: the icon color inside an `icon-tile` (`text-red-700` in the
series card). Any other hit fails. A state takes a status class or
token (`status-warn`, `text-danger-ink`); a chart entity takes its
`series-N` token, never the hue behind it.

**C6 Primitive instead of semantic**

```sh
rg -no '\b(text|bg|border|outline|ring|fill|stroke)-(neutral-[0-9]+|black-readable|white-readable|highlight|secondary)\b' $FILES
```

Fail; fix with the C6 mapping below. `neutral-50` and `-100` have no
token: pass only inside Quote and code chips, otherwise **ask**.

**C7 Durations**

```sh
rg -no 'duration-\[?[0-9.]+m?s?\]?' $FILES
```

Pass: `duration-150`, `duration-200`. `duration-300` on the List row
wash and `duration-[0.25s]` on Prose links are **known**. Anything else
fails.

**C8 Off-scale radius, shadow, scale**

```sh
rg -noP '(?<![\w-])(rounded(?:-(?:xs|sm|4xl))?(?![\w-])|shadow-(?:xs|lg|xl|2xl|inner)\b|scale-[0-9]+)' $FILES
```

Any hit fails: these generate no CSS, or exceed the 1.02 lift.

**C9 Theme-specific code**

```sh
rg -n -e 'dark:' -e 'prefers-color-scheme' $FILES
```

Any hit fails: pages follow the theme through tokens. Pass only a
script that reads the stored theme and sets `data-theme` on `<html>`
(setup.md, step 5). If the screen needs a value that differs by theme
and no token has it, **ask**.

**C10 Font families**

```sh
rg -noP '(?<![\w-])font-[a-z]+\b' $FILES \
  | rg -v ':font-(title|article|sans|mono|medium|semibold|bold|normal)$'
```

`font-serif` passes only for the Quote marks. Anything else fails.

**C11 Column width**

```sh
rg -no '\bmax-w-[a-z0-9]+' $FILES | rg -v ':max-w-(content|full|none)$'
```

Pass only: `max-w-xs` on bubbles and on a Breakdown table's
`rank-track`, `max-w-xl` on embeds, `max-w-4xl` on Quote and the 404
page. `max-w-175` on the Notion page is **known**. Anything else fails.

**C13 Series color on text**

```sh
rg -no '\btext-series-[a-z0-9]+' $FILES
```

Any hit fails: series colors mark keys and marks; text stays `ink-*`.

**C12 Focus ring removed**

```sh
rg -n -e 'outline-none' -e 'outline-0' -e 'outline: *none' $FILES
```

Any hit fails: the base layer gives every focusable element the accent
ring, and nothing may take it away.

**C14 Ink as a surface**

```sh
rg -noP '(?<![\w-])((bg|from|via|to|fill)-ink|text-on-ink)(?![\w-])' $FILES
```

Any hit fails: `ink` turns near-white in dark, so a surface painted
with it turns white and its text unreadable. A pane that stays dark is
`bg-terminal text-on-terminal`; a primary action is `btn-solid`.

**C15 Borrowed from the other mode**

Content mode:

```sh
rg -n -e 'status-(ok|warn|danger)' -e '\b(badge|notice|toast|meter|error-text|canvas-glow|busy-fade|busy-spin|data-table|btn-ghost|switch|drawer)\b' -e '(text|bg|border)-(ok|warn|danger)' $FILES
```

Dashboard mode:

```sh
rg -n -e '\bprose\b' -e 'Depth3D' -e '\b(panel|nav-link|bubble|max-w-content)\b' $FILES
```

Any hit fails, unless the user asked for that piece; then **ask** to
confirm it is meant.

C6 mapping:

| Found | Replace with |
| ----- | ------------ |
| `text-neutral-900` | `text-ink-strong` |
| `text-neutral-800` | `text-ink-glass` |
| `text-neutral-700` | `text-ink-soft` |
| `text-neutral-600` | `text-ink-subtle` |
| `text-neutral-500` | `text-ink-muted` |
| `text-neutral-400` | `text-ink-faint` |
| `fill-`/`stroke-`/`bg-neutral-300` in a chart | `series-muted` (a pushed-back series) or `axis` (baseline, crosshair, hairline) |
| `fill-`/`stroke-`/`bg-neutral-400` in a chart | `series-other` |
| `fill-`/`stroke-`/`bg-neutral-800` in a chart | `series-total` |
| `stroke-neutral-200` | `stroke-rule` |
| `bg-neutral-200` | `bg-placeholder` |
| `border-neutral-200` | `border-rule` |
| `*-black-readable` | `*-ink` |
| `bg-white-readable` / `text-white-readable` | `bg-canvas` / `text-on-ink` |
| `*-highlight` | `*-accent` |
| `bg-secondary` | `bg-wash` |

## 2. Structural checks

Answer each with yes or no by reading the code. "No" is a fail unless
the rule says **ask**.

| ID | Question |
| -- | -------- |
| S1 | Can every section of the screen be named as a block of its mode (content.md, dashboard.md, or a chart block in charts.md)? Write the stack (e.g. `Page shell › Site header › space-y-8 [Profile hero, Entry list]`). A section with no block → **ask** |
| S2 | Is all long-form text (more than one paragraph), every table and every form on an opaque surface (`paper`, `dialog`, `drawer`, `popover`), never on `glass-card` or `panel`? |
| S3 | In every decorated card, are decorations in the order tint → blobs → shine, at `-z-10` (shine without z-index), with content wrapped in `relative z-10`? Tint opacity ≤ `/40`, blob opacity `/15`–`/30`? |
| S4 | Do page-level surfaces go square edge to edge below `sm` (`max-sm:rounded-none` on `glass-card`, or `panel`/`paper`), and does each nested surface use a smaller radius than its parent? |
| S5 | Does every component appear at a documented variant, and does every state it renders appear in that component's states table in components.md? An invented pressed state → **ask** (Q10) |
| S6 | Is every state truthful: the current/active item, `aria-current`, labels, counts and fallback notes derived from the same data that decides them (no hardcoded "current", no label that can disagree with the state it describes)? |
| S7 | Is `accent` used only for link highlighting, focus rings, selection and a selected chart range? |
| S8 | At most one `Depth3D` and at most one `btn-solid` per group of actions on the screen? |
| S9 | Is every persistent line of copy data, identity, navigation, an action, a state or a warning (no taglines, eyebrow labels or filler descriptions)? |
| S10 | Does anything new honor `prefers-reduced-motion` if it animates beyond a hover transition? |
| S11 | Is every chart a form from the "Pick the form" table in charts.md, on `paper`, with a single y-axis, and no pie, donut or 3D? |
| S12 | Do chart entities take `series-N` in slot order, keep the same slot everywhere on the screen, stop at 6 plus `series-other` (3 for scatter-like forms), with totals in `series-total` and no status color? |
| S13 | Does every chart with 2+ series have a legend (and one series none), label only the endpoint or a few marks, show the tooltip on hover and on keyboard focus, and compute its figure, legend totals and stats from the same data as its plot? |
| S14 | Dashboard: does every status class mark the state of something (not identity, decoration or a greeting), and does the same state look the same everywhere on the screen? |
| S15 | Dashboard: while data loads, does the page keep its content (`aria-busy` on the shell, `busy-fade`, `busy-spin`) rather than blanking or showing skeletons, and does a newer request's answer always win over an older one? |
| S16 | Are SVG chart marks colored through CSS variables, so a theme switch restyles them without a redraw (or does the chart redraw on a theme change)? |

## 3. Visual check

Do this when the project can run (`dev` server or a build). Otherwise
mark V1–V5 "not run" with the reason.

| ID | Check |
| -- | ----- |
| V1 | At 390px wide: page-level cards touch both screen edges with square corners; header nav sits on its own row |
| V2 | At 768px: page-level cards are rounded with gutters; content stays within a 720px column, except on a Dashboard shell page |
| V3 | Hover one `btn-glass`: it lifts slightly and brightens. Press Tab to the first link or button: an accent (dusty-rose) outline ring appears |
| V4 | Charts only, at 390px: x-axis labels never touch, the tooltip stays inside the card, and the chart card is square and edge to edge. At 1280px on a Dashboard shell page: cards sit in the grid and no plot overflows its card |
| V5 | With `data-theme="dark"` on `<html>`, at 390px and 1280px: all text is legible, no white surface or black hairline is left over, decorations are deep glows rather than a milky haze, a glass button and the selected segment are lighter than their card, and status text is the light `-ink` shade. Then remove the attribute and check the system theme is followed |

Take a screenshot at each width, in each theme, and attach or link it.

## 4. Report

```
Frost review — <diff mode|screen mode>: <target>
Mode: <content|dashboard>
Files: <list>
Stack: <S1 stack>

| ID  | Result | Where           | Fix |
| --- | ------ | --------------- | --- |
| C1  | pass   |                 |     |
| C2  | fail   | app/x.tsx:12    | `p-[18px]` → `p-4` |
| ... (every check C1–C15, S1–S16, V1–V5) |

Open questions hit: <Q numbers, or none>
Notes: <anything else, or none>
```

The review passes only when no row is **fail**. **ask** rows go to
the user; **known** rows need no action.
