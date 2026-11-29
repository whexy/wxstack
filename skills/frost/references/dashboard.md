# Dashboard mode

The richer Frost of data, admin, tool and monitoring screens. The
same tokens, type and accent as the blog, but the page is a live
instrument: color glows behind frosted glass, the full width is used,
state is shown in status colors, and every control answers at once.
It was decided by the user from a usage dashboard built on Frost, so
it is ahead of www.whexy.com, which has no such page yet.

**Use it for** dashboards, analytics, admin and settings screens,
internal tools and monitoring. A post, docs or profile page is
[content mode](content.md). A page that needs both is the user's call:
ask which mode it is.

A complete example, built from the real classes, is
[`../assets/dashboard-specimen.html`](../assets/dashboard-specimen.html):
open it in a browser and copy its markup.

Contents: [Character](#character) · [What it uses](#what-it-uses) ·
[Dynamics](#dynamics) · [Do not borrow from content mode](#do-not-borrow-from-content-mode) ·
[Dark](#dark) · [Blocks](#blocks) · [Pages as stacks](#pages-as-stacks)

## Character

- **Glows behind glass.** `canvas-glow` on `<body>` puts two soft
  color fields behind the page; the App header and Metric hero carry
  their own theme-safe glows. Data still sits on opaque `paper`.
- **Full width.** The Dashboard shell drops the 720px column; cards
  sit in a grid from `lg`.
- **State has color.** `ok`, `warn` and `danger` mark health, limits
  and failures (`badge`, `notice`, `meter`, `error-text`). Identity
  stays in the series slots; everything else stays neutral.
- **Controls up front.** The page's controls (range, measure, grouping,
  refresh) sit in the App header, as segmented controls and icon-only
  ghost buttons, and drive every card from one data source.
- **Dark is first class.** It follows the system and looks as finished
  as light.

## What it uses

| Kind | Use |
| ---- | --- |
| Blocks | The blocks below, and the chart blocks in [charts.md](charts.md#blocks) (Metric hero, Chart card, Stat row) |
| Surfaces | `canvas-glow`, `glass-card` (header, hero, control bar), `paper` (every card with data or a form), `popover`, `dialog`, `drawer` + `scrim` |
| Components ([components.md](components.md)) | Buttons (`btn-glass`, `btn-solid`, `btn-ghost`, `btn-sm`, `btn-danger`, disabled), Segmented control (`aria-pressed`), Switch, Field and input, Badge, Chip, Notice and toast, Error text, Empty state, Data table, Meter, Popover, Dialog, Drawer, Loading, Icon tile |
| Charts | Every form in [charts.md](charts.md) |
| Terminals and logs | [Terminal](components.md#terminal): `bg-terminal text-on-terminal`, dark in both themes |
| Not used | Prose, Callout, Quote, Chat bubbles, List row, Numbered row, TOC, Embed card, Depth3D |

## Dynamics

Motion stays small (150/200ms, no lift past 1.02); a dashboard feels
dynamic because it answers:

- **Loading keeps the page.** While a request runs, the page shell
  carries `aria-busy="true"`: content stays and dims to 55%
  (`busy-fade`), and the refresh icon spins (`busy-spin`). No
  skeletons, no blank page, no overlay. Before the first answer, show
  nothing but the header.
- **Newest request wins.** Number each request; drop an answer that
  arrives after a newer one started.
- **One data source.** Every control re-renders the hero figure,
  legend totals, ranked bars, table and plots together.
- **Choices persist.** The reader's range, measure and grouping are
  stored (localStorage) and restored on the next visit.
- **Live data stays live.** A Now marker or live figure refreshes on a
  timer (a minute), skipped while the tab is hidden or the reader is
  pointing at that chart.
- **Charts answer the pointer and keyboard**: crosshair, tooltip,
  legend emphasis ([charts.md](charts.md#interaction)).
- **Controls move**: the switch thumb slides, a meter grows to its new
  width, a toast appears for five seconds.
- **Reduced motion** zeroes all of it (base rule in `components.css`).

## Do not borrow from content mode

- No 720px reading column, Site header nav or Profile hero; the App
  header names the tool.
- No Prose: help text is one `text-ink-muted` line or a `title`
  tooltip, never paragraphs.
- No Depth3D tilt and no pastel decoration recipe; use the theme-safe
  one ([foundations.md](foundations.md#decorations-in-both-themes)).
- No rose highlighter on actions: links inside a dashboard are buttons
  or ghost buttons; the accent stays focus rings, selection and a
  selected chart range.

## Dark

Decided and on by default: the page follows the system unless `<html>`
carries `data-theme`. The canvas is near-black, cards dark gray, and
the glows read as colored light behind them, which gives dark its
depth. Glass buttons and the selected segment lighten instead of
whitening; status text moves to the 300 steps. Terminals, consoles
and logs stay dark (`terminal`), never `bg-ink`, which turns white.
Nothing in a dashboard page is theme-specific: check it in both themes, and if something
needs a different value in dark, ask for a token.

## Blocks

### Dashboard shell

The page shell for dashboards: full width, header first.

```html
<body class="canvas-glow bg-canvas text-ink font-sans text-sm">
  <main class="box-border flex w-full flex-col gap-6 px-0 py-4 sm:px-4 sm:py-10 lg:px-8" aria-busy="false">
    <!-- App header -->
    <!-- Notice row, when there is something to say -->
    <div class="busy-fade flex flex-col gap-8">
      <div class="grid items-start gap-8 lg:grid-cols-3">
        <div class="flex min-w-0 flex-col gap-8"><!-- Metric hero, ranked bars --></div>
        <div class="flex min-w-0 flex-col gap-8 lg:col-span-2"><!-- chart cards --></div>
      </div>
      <!-- a wide trend or table: one full-width card -->
      <div class="grid items-start gap-8 lg:grid-cols-2"><!-- two peer cards --></div>
    </div>
  </main>
</body>
```

- The headline goes top left: Metric hero over the list it sums up
  (ranked bars), beside the main chart in `lg:col-span-2`.
- A long time series or a table gets a full-width row; peers share a
  `lg:grid-cols-2` row.
- `gap-6` between header, notice and content; `gap-8` between cards.
- Plot heights stay fixed at every width; only the x-axis stretches.
- `min-w-0` on every column, so a chart can shrink below its SVG width.
- Page-level cards go square and edge to edge below `sm`
  (`max-sm:rounded-none` on glass; `paper` does it itself). Text
  outside a card keeps a `mx-4 sm:mx-0` gutter.

### App header

The tool's identity and its controls, from the Profile hero: a glass
bar with two glows, the logo in an icon tile, the name, then the
page's controls pushed right.

```html
<header class="glass-card flex flex-wrap items-center gap-3 px-6 py-4 max-sm:rounded-none">
  <div class="glow-blob -top-12 -left-8 h-32 w-32 from-pink-500/20 to-orange-500/15 blur-2xl"></div>
  <div class="glow-blob right-8 -bottom-16 h-32 w-32 from-blue-500/15 to-purple-500/20 blur-2xl"></div>
  <div class="relative z-10 flex flex-1 flex-wrap items-center gap-3">
    <span class="icon-tile text-ink-glass bg-white/60 shadow-sm"><!-- 20px logo --></span>
    <h1 class="font-title text-ink-glass text-lg leading-snug font-bold tracking-tight">Usage</h1>
    <span class="flex-1"></span>
    <div class="segmented" role="group" aria-label="Range"><!-- segmented-item[aria-pressed] --></div>
    <button type="button" class="btn-ghost p-2" aria-label="Refresh" title="Refresh">
      <svg class="busy-spin size-4.5" aria-hidden="true"><!-- 18px stroke icon --></svg>
    </button>
  </div>
</header>
```

- Controls: segmented groups for choices that re-query, icon-only
  `btn-ghost p-2` for actions (refresh, settings), each with
  `aria-label` and `title`. At most three segmented groups.
- On phones the controls wrap under the name.
- The page `h1` is the tool's name only; no subtitle.

### Notice row

A page-wide `notice`, between the header and the content, for
something true of the whole page: a failed load (`status-danger`),
partial or estimated data (`status-warn`), a neutral fact (no status).
Hidden when there is nothing to say. One at a time; a transient
confirmation is a toast instead.

```html
<p class="notice status-warn mx-4 sm:mx-0">DeepSeek has no price, so its tokens are left out of the cost.</p>
```

### Control bar

A glass card holding controls that belong to one section below it (a
quota section's lookback, forecast and toggles), when they are too many
for the App header.

```html
<div class="glass-card flex flex-col gap-4 p-4 max-sm:rounded-none sm:p-6">
  <div class="flex flex-wrap items-center justify-between gap-3">
    <h2 class="chart-title">Quota</h2>
    <span class="text-ink-muted inline-flex items-center gap-1">
      Nov 10 – Nov 17 <!-- btn-ghost p-2 ‹ · btn-ghost btn-sm "Today" · btn-ghost p-2 › -->
    </span>
  </div>
  <div class="flex flex-wrap items-center gap-x-4 gap-y-3">
    <!-- labeled segmented, labeled select.input w-auto, labeled switch -->
  </div>
</div>
```

A control's label sits before it in `font-title text-ink-subtle
font-medium`, joined with `inline-flex items-center gap-2`. A pager
disables "Today" and "next" when already at the latest period.

### Breakdown table

A `data-table` on paper, ranked, each row's identity drawn as a
`rank-track` under its name so the table also reads as a bar chart.

```html
<section class="paper flex flex-col gap-4 p-4 sm:p-6">
  <div class="flex flex-wrap items-center justify-between gap-3">
    <h2 class="chart-title">Breakdown</h2>
    <!-- optional segmented: Model · Day -->
  </div>
  <div class="overflow-x-auto">
    <table class="data-table">
      <thead><tr><th class="w-9">#</th><th>Model</th><th class="text-right">Cost</th><th class="text-right">Share</th><th class="text-right">Tokens</th></tr></thead>
      <tbody>
        <tr>
          <td class="text-ink-muted">1</td>
          <td><div class="text-ink-glass">claude-opus</div><div class="rank-track max-w-xs"><div class="rank-fill bg-series-1" style="width:100%"></div></div></td>
          <td class="text-right">$13,119.96</td><td class="text-right">41.6%</td><td class="text-right">5.5B</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>
```

Numbers right-aligned and `tabular-nums` (built into `data-table`). A
value that cannot be computed is `–` in `text-ink-faint`; say why once,
in a Notice row. An empty table is one `empty-state` row.

### Limit card

A quantity that drains toward a limit and resets (quota, budget,
balance): who it is, how much is left, when it runs out, and the
recorded-and-projected chart.

```html
<section class="paper flex flex-col gap-4 p-4 sm:p-6">
  <div class="flex flex-wrap items-center gap-x-2.5 gap-y-1">
    <h3 class="chart-title inline-flex items-center gap-2"><span class="chart-key bg-series-1"></span>Claude</h3>
    <span class="text-ink-muted">2 accounts · 7-day limit</span>
  </div>
  <p class="figure-hero">124<span class="figure-unit">% of 200%</span></p>
  <div class="stat-row"><!-- Pool empty · Next reset · Burn · Accounts, each with a stat-note --></div>
  <ul class="chart-legend"><!-- chart-key-line Recorded · chart-key-dash Projected --></ul>
  <div class="chart-plot" tabindex="0" aria-label="Claude quota, recorded and projected"><!-- 300px plot with Now marker --></div>
</section>
```

Peers share a `lg:grid-cols-2` row under their Control bar. The plot
follows charts.md ("Measured, then forecast").

## Pages as stacks

| Page | Stack (top to bottom) |
| ---- | --------------------- |
| Usage dashboard | Dashboard shell › App header › Notice row? › [lg:grid-cols-3: (Metric hero, Chart card: ranked bars) \| lg:col-span-2 (Chart card: multi-series line, Chart card: segmented whole + stat row)] › Breakdown table › Control bar › [lg:grid-cols-2: Limit card × n] |
| Settings or editor | Dashboard shell › App header › Notice row? › paper cards of `field`s, or a Breakdown table whose rows open a `drawer` |

The first row is what [`../assets/dashboard-specimen.html`](../assets/dashboard-specimen.html)
renders.
