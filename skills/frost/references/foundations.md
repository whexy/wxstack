# Foundations: primitives and semantic tokens

Every value here is defined in [`../assets/tokens.css`](../assets/tokens.css).
This page says what each value is for and where www.whexy.com uses it.
"Site" below means the whexy/blog-1999 source; "(dashboard)" marks
what the user decided for [dashboard mode](dashboard.md) ahead of the
site. Everything here is shared by both modes unless marked.

Contents: [Colors](#colors) · [Typography](#typography) ·
[Spacing](#spacing) · [Radius](#radius) ·
[Shadow, blur, depth](#shadow-blur-depth) · [Motion](#motion) ·
[Layout](#layout) · [Light and dark](#light-and-dark) ·
[Off-scale values](#off-scale-values-found-on-the-site)

## The look in one paragraph

Frost is glassmorphism on an Apple-like canvas. The page is a flat
light gray. Chrome and cards are frosted glass (translucent white, blur,
150% backdrop saturation) with a hairline `black/5` border, a faint
`shadow-sm shadow-black/5`, and soft colored blobs glowing behind them.
Long-form reading sits on opaque white paper. Text and controls stay
neutral; the one functional color is a dusty rose (`#eecfcf`) used as a
link highlighter, focus ring and selection color.

It comes in two modes on the same tokens. [Content](content.md) is the
blog: one centered 720px column that goes edge to edge on phones,
paper for words, decoration in one place, motion only on hover.
[Dashboard](dashboard.md) is the instrument: full width, glows behind
the page, status colors, controls that answer at once.

The dark theme is the same page with the lights off: the gray ramp
mirrors, so the canvas turns near-black, paper and glass turn dark gray,
hairlines turn white at the same low opacity, and the colored glows
behind the glass carry the depth.

## Colors

### Primitives

| Token                 | Value                 | Notes                                              |
| --------------------- | --------------------- | -------------------------------------------------- |
| `white-readable`      | `#f5f5f7`             | Canvas                                             |
| `black-readable`      | `#1d1d1f`             | Ink                                                |
| `secondary`           | `#f6f6f6`             | Hover wash                                         |
| `highlight`           | `#eecfcf`             | Dusty rose, the brand accent                       |
| `neutral-50`…`900`    | Tailwind neutral      | The only gray ramp (chroma 0); mirrored in dark    |
| `neutral-950`         | `oklch(14.5% 0 0)`    | The dark canvas and the scrim. Never flips         |
| `white`, `black`      | `#fff`, `#000`        | Glass fills (`white/20`…`/80`), hairlines (`black/5`, `/10`) |
| Decorative palette    | Tailwind values       | blue 100/200/500/600, cyan 200/600, purple 50/200/500, pink 100/200/500, yellow 200/600, orange 100/200/500/600, red 50/100/200/500/700 |
| Status palette        | Tailwind values       | emerald 300/500/700, amber 300/500/700, red 300 (+ red 500/700). Only through the status tokens |

`tokens.css` resets Tailwind's color, radius and shadow ramps to
`initial`, so `text-gray-500`, `bg-green-600`, `rounded-sm` or
`shadow-lg` produce no CSS at all. That is deliberate: those values are
not part of the site.

The decorative palette only appears as gradient stops: `glass-tint`,
`glow-blob`, `icon-tile`, `bubble-me` (blue 500→600), and the series
card (red/orange). It never carries meaning. The one exception is
chart identity, through the `series-*` tokens below
([charts.md](charts.md)).

Code blocks use the gruvbox dark palette, written as hex inside
`prism-gruvbox.css` and `code.css`. Those files are the only place raw
hex is allowed.

### Semantic tokens

Use these in components. Each points at the primitive the site already
uses for that job.

| Token            | Points to        | Use for                                                       | Site examples                                       |
| ---------------- | ---------------- | ------------------------------------------------------------- | --------------------------------------------------- |
| `canvas`         | `white-readable` | Page background                                               | `body`, `<main>`                                    |
| `ink`            | `black-readable` | Body text, headings, solid button fill                        | `<main>` text, `btn-solid` bg, hero name            |
| `ink-strong`     | `neutral-900`    | Hover or active text of a neutral control                     | `nav-link:hover`, `segmented-active`, TOC hover      |
| `ink-glass`      | `neutral-800`    | Text on glass: buttons, peer bubble, card titles, quotes      | `btn-glass`, series title, Quote body               |
| `ink-soft`       | `neutral-700`    | Idle nav links and idle list rows                             | `nav-link`, idle series rows                        |
| `ink-subtle`     | `neutral-600`    | Idle segment, citation, "temporarily unavailable" notice      | `segmented-idle`, Quote cite, Notion fallback        |
| `ink-muted`      | `neutral-500`    | Metadata, "information unavailable", idle TOC entries         | TOC links, GithubRepo/Bilibili fallback text        |
| `ink-faint`      | `neutral-400`    | Placeholder icons and values                                  | Fallback avatar glyph, `-` stats                    |
| `on-ink`         | `white-readable` | Text on a solid ink fill                                      | `btn-solid` text                                    |
| `accent`         | `highlight`      | Link highlighter, focus ring, `::selection`, a selected chart range. Nothing else. | Prose links, every `focus-visible:outline-*`        |
| `wash`           | `secondary`      | Hover wash on rows and embed cards (`secondbg`)               | Post list row hover, GithubRepo, Bilibili           |
| `placeholder`    | `neutral-200`    | Disc behind a missing avatar or thumbnail                     | GithubRepo/Bilibili fallback                        |
| `rule`           | `neutral-200`    | Hairline rails, chart gridlines                               | TOC left border                                     |
| `series-1`…`6`   | blue-500, orange-500, pink-500, cyan-600, purple-500, yellow-600 | Chart entities, assigned in this order | Charts only ([charts.md](charts.md)) |
| `series-other`   | `neutral-400`    | Chart entities folded into "Other"                            | Charts only                                         |
| `series-total`   | `neutral-800`    | Chart values of no one entity (totals)                        | Charts only                                         |
| `series-muted`   | `neutral-300`    | Chart series pushed back while another is emphasized          | Charts only                                         |
| `axis`           | `neutral-300`    | Chart baseline, crosshair, marker hairlines                   | Charts only                                         |
| `line`           | `black/5`        | Glass border, table rule, drawer edge (dashboard)                   | Same value as the site's `border-black/5`           |
| `line-strong`    | `black/10`       | Input border, switch track, glass button border in dark (dashboard) | |
| `fill`           | `black/5`        | Track, idle wash, badge and chip ground (dashboard)                 | Same value as `bg-black/5` on the segmented track   |
| `raised`         | `white` · dark `neutral-200` | The selected segment (dashboard)                       | `segmented-active` |
| `ok` · `ok-ink`  | `emerald-500` · `emerald-700` (dark `emerald-300`) | Healthy, done, within limits (dashboard) | |
| `warn` · `warn-ink` | `amber-500` · `amber-700` (dark `amber-300`) | Near a limit, needs attention, partial data (dashboard) | |
| `danger` · `danger-ink` | `red-500` · `red-700` (dark `red-300`) | Failed, over a limit, destructive action (dashboard) | |
| `on-hue`         | `#fff` in both themes | Text on a saturated fill: author bubble, danger button, active numbered badge, labels inside a segmented whole | `bubble-me` |
| `accent-band`    | `highlight` · dark `highlight` at 35% | The highlighter band under a prose link | Prose links |
| `on-accent`      | `neutral-950`    | Text on an accent fill: `::selection`, a hovered prose link | |
| `terminal` · `on-terminal` | `#282828` · `#ebdbb2` in both themes (gruvbox bg0 · fg1) | The always-dark surface and its text: terminals, consoles, log panes, code blocks | Code blocks (`prism-gruvbox.css`) |

**Ink is text, never a surface.** `ink` turns near-white in dark, so
`bg-ink` with `text-on-ink` turns a dark pane white. A pane that must
stay dark (a terminal, a console, a log) is `bg-terminal
text-on-terminal`. The one inverting fill is `btn-solid`, which is
meant to invert.

**Status colors** mark state and nothing else: a dot, bar or border in
the bare color, text in its `-ink` token, a wash at 12–16% (`badge`,
`chip`, `notice` with `status-ok|warn|danger`). They never mark
identity (that is a series slot) or decorate. There is no info color:
a neutral notice is information. Chart marks never take a status color;
a meter may, when its share is a state.

**Line and fill.** `line`, `line-strong` and `fill` name the hairlines
Frost writes as `black/5` and `black/10`. Write the token in new code;
existing components keep `border-black/5`, which is the same value in
both themes.

**Undecided, check with the user first:** a darker accent, an info
color, and the selected chart range in dark. See
[open-questions.md](open-questions.md).

The site also mutes text with opacity (`opacity-60` post summaries,
`opacity-80` captions, `text-black-readable/80` hero subtitle,
`/40` TOC label). Keep those exact recipes when you rebuild those
components; for new text pick an `ink-*` token instead.

### Surfaces

Surfaces are component classes, not colors (`components.css`):

| Need                         | Class         | Recipe                                                         |
| ---------------------------- | ------------- | -------------------------------------------------------------- |
| Raised card, chrome          | `glass-card`  | `bg-white/30` blur-md saturate-150, `rounded-3xl`, `border-black/5`, `shadow-sm shadow-black/5` |
| Page container for a list    | `panel`       | `bg-white/80` blur-sm saturate-150, `rounded-3xl` (square on mobile), `border-white/20` |
| Long-form reading            | `paper`       | Opaque `bg-white`, `shadow-sm shadow-black/5`, `sm:rounded-3xl` |
| Sticky header                | `header-bar`  | `bg-white/80` blur-sm saturate-150, `z-50`                     |
| Hover wash                   | `secondbg`    | `bg-wash/90`, `border-black/10`, `backdrop-blur`               |
| Glows behind a dashboard     | `canvas-glow` on `<body>` | Two 512px gradient circles, `blur-3xl`, fixed: pink→orange top left, blue→purple right (dashboard) |
| Menu, dialog, drawer         | `popover`, `dialog`, `drawer` | Opaque `bg-white`, `shadow-md`; text and forms never float on glass (dashboard) |

`canvas-glow` gives every glass surface color to frost, which is most
of what makes a dashboard feel alive, and in dark it is the only color
behind the page. Dashboard mode only; content pages keep the flat
canvas, as on the site.

### Decorations in both themes

Two recipes, one per mode, and both read in both themes:

| Recipe | Mode | Tint | Blobs |
| ------ | ---- | ---- | ----- |
| Pastel (the site's) | Content: Profile hero, Error card, Series card | `from-blue-100/30 via-purple-50/20 to-pink-100/30` | `from-blue-200/20 to-cyan-200/20`, `from-purple-200/15 to-pink-200/15`, `from-yellow-200/15 to-orange-200/15` |
| Mid-tone | Dashboard: Metric hero, App header | `from-blue-500/8 via-purple-500/4 to-pink-500/8` | `from-blue-500/15 to-cyan-600/15` (h-24, `blur-xl`), `from-purple-500/15 to-pink-500/15`, `from-yellow-600/15 to-orange-500/15` (h-20/h-16, `blur-lg`); App header `from-pink-500/20 to-orange-500/15` and `from-blue-500/15 to-purple-500/20`, h-32, `blur-2xl` |

In dark, `tokens.css` turns each pastel step (50–200) into its
mid-tone hue at reduced strength, so the pastel recipe lands close to
the mid-tone one: a deep colored glow, never a milky haze. Neither
recipe needs a `dark:` class.

## Typography

Fonts (loaded by [`../assets/fonts.ts`](../assets/fonts.ts), next/font):

| Token          | Family                          | Weights loaded   | Use for                                           |
| -------------- | ------------------------------- | ---------------- | ------------------------------------------------- |
| `font-title`   | Lato → Noto Sans SC             | 400, 700         | Headings, nav, buttons, post titles, wordmark     |
| `font-article` | Fira Sans → Noto Sans SC        | 400–700          | Article body, summaries, hero subtitle            |
| `font-sans`    | Fira Sans → system              | 400–700          | Default; bylines, captions, embeds, TOC           |
| `font-mono`    | JetBrains Mono                  | 400, 700         | Code, the error page digits                       |
| `font-serif`   | System serif                    | –                | Only the decorative quote marks in Quote          |

Lato has no 600, so `font-semibold` on `font-title` renders at 700.

Size scale in use (Tailwind defaults; nothing else is used):

| Class                   | Site use                                                                    |
| ----------------------- | --------------------------------------------------------------------------- |
| `text-xs` (12)          | TOC label, `Small` on mobile, bubble link arrow, Bilibili description       |
| `text-sm` (14)          | **Default UI size**: nav, buttons, segments, captions, byline, TOC, series rows, license |
| `text-base` (16)        | Bubbles, Quote body, callout title, summaries on `sm+`, hero subtitle       |
| `text-lg` (18)          | Post-list title (mobile), series title, compact profile name, embed name, hero subtitle `sm+` |
| `text-xl` (20)          | Post-list title `sm+`                                                       |
| `text-2xl` (24)         | Wordmark                                                                    |
| `text-3xl`/`4xl`        | Hero name (mobile/`sm+`)                                                    |
| `text-9xl`              | Error page digits (one-off)                                                 |
| `prose md:prose-lg`     | Article body and its headings (typography plugin scale)                     |

Weight and tracking:

- Titles: `font-bold tracking-tight leading-tight` (hero) or
  `leading-snug` (list titles).
- Small UI labels and buttons: `font-medium tracking-wide`.
- All-caps labels: `text-xs font-semibold tracking-wide uppercase` (TOC
  label); `tracking-wider uppercase` for the license line.
- Body: `leading-relaxed`.

## Spacing

Tailwind's 4px scale. Values in use: `0.5 1 1.5 2 3 4 5 6 7 8 10 12 16`,
plus `4.5` (18px) for the icon in an icon-only ghost button.

Page rhythm:

| Where                            | Value                                         |
| -------------------------------- | --------------------------------------------- |
| `<main>` column                  | `max-w-content mx-auto px-0 py-4 sm:px-4 sm:py-10` |
| Between top-level blocks         | `space-y-8`                                   |
| Header inner                     | `px-4 py-2`, `gap-x-8`; nav links `gap-6`     |
| Hero card padding                | `p-6 lg:p-8` (compact: `p-4`)                 |
| List panel padding / item gap    | `px-6 py-8 sm:px-8 sm:py-12` / `gap-12 sm:gap-16` |
| Paper / prose                    | `py-10 sm:px-8` / `px-4`                      |
| Inner card (series)              | `p-6`, outer `m-4`, header-to-list `mb-6`, rows `space-y-2` |
| Row                              | `px-4 py-3 gap-3`                             |
| Button                           | `px-4 py-2 gap-2`; ghost `px-3 py-2`; icon-only `p-2`; small `px-3 py-1` |
| Dashboard card (`paper`/`glass-card`) | `flex flex-col gap-4 p-4 sm:p-6`; Metric hero `p-6 lg:p-8` |
| App header                       | `px-6 py-4 gap-3`                             |
| Dashboard shell                  | `gap-6` between header, notice and content; `gap-8` between cards |

## Radius

`md` 6 · `lg` 8 · `xl` 12 · `2xl` 16 · `3xl` 24 · `full`.

| Radius        | Use                                                             |
| ------------- | --------------------------------------------------------------- |
| `rounded-3xl` | Page surfaces and primary cards (`glass-card`, `panel`, `paper`), bubbles, Quote |
| `rounded-2xl` | Cards nested in a surface (callout, series card, hover wash area) |
| `rounded-xl`  | Buttons, icon tiles, list rows, embed cards                     |
| `rounded-lg`  | Segmented track, number badges, images, code blocks             |
| `rounded-md`  | Segments, inline-code chip, bubble tail corner                  |
| `rounded-full`| Avatars, glow blobs                                             |

Nested surfaces step down one radius at a time. Page-level surfaces go
square and edge-to-edge below `sm` (`max-sm:rounded-none`, built into
`panel` and `paper`); nested cards keep their radius.

## Shadow, blur, depth

- Shadows: `shadow-sm shadow-black/5` on cards and paper;
  `shadow-sm` on the active segment, active series row and avatar photo;
  `shadow-md` on bubbles and the active series badge. Never darker.
- Borders: hairlines only: `border-black/5` (glass), `border-white/20`
  to `/50` (panel, buttons), `border-black/10` (`secondbg`).
- Backdrop blur: `sm` (panel, header, buttons, icon tile, callout),
  `md` (glass-card), `xl` (bubbles, Quote), plain `backdrop-blur` (`secondbg`).
  Always paired with `backdrop-saturate-150` on surfaces.
- Glow-blob blur grows with size: `h-16`–`h-20` → `blur-lg`,
  `h-24` → `blur-xl`, `h-32` → `blur-2xl`. Blob opacity `/15`–`/30`,
  tint opacity ≤ `/40`.
- Z order: decorations `-z-10`, content `relative z-10`, TOC `z-10`,
  header `z-50`.

## Motion

| Duration                     | Use                                                               |
| ---------------------------- | ----------------------------------------------------------------- |
| `duration-150`               | Color changes on links, nav, segments, switch track               |
| `duration-200`               | Everything else: button lift, row background, title color, opacity, switch thumb, meter width, the busy fade |
| `transition-*` (no duration) | Tailwind's default 150ms                                          |
| 900ms linear, infinite       | The spinning refresh icon while data loads (`busy-spin`, dashboard) |

- Lifts never exceed `hover:scale-[1.02]` (the only arbitrary value
  allowed outside the flagged list).
- Hover always changes more than color: a lift, more translucency
  (`hover:bg-white/40`), or the `secondbg` wash.
- `Depth3D` (react-spring) tilts the hero and error cards toward the
  cursor: `perspective(1000px)`, scale `0.96` while hovered, `hardness`
  60 on the hero, 20 on the error card.
- Smooth scrolling (TOC) honors `prefers-reduced-motion`, and the base
  layer in `components.css` zeroes every CSS transition and animation
  under it. Depth3D's spring is JavaScript and is not covered (open
  question).
- Content mode moves only when the pointer asks. Dashboard mode adds
  loading, live data and moving controls, all in
  [dashboard.md](dashboard.md#dynamics).

## Layout

- Content mode: one column, `max-w-content` (720px), centered.
  Dashboard mode: the full-width
  [Dashboard shell](dashboard.md#dashboard-shell).
- Breakpoints are Tailwind's defaults. `sm` (640): surfaces become
  rounded cards with gutters. `md` (768): hero goes side by side,
  prose goes `prose-lg`. `lg` (1024): hero padding grows. `xl` (1280):
  the TOC appears in the right gutter.
- Mobile has zero side gutter: content first.

## Light and dark

Both modes have both themes, and nothing in a page decides which one it
is. The site itself still ships light only; the user decided the dark
theme for all of Frost ahead of it.

- **Which theme.** The system's `prefers-color-scheme`, unless `<html>`
  carries `data-theme="light"` or `data-theme="dark"`, which wins. A
  theme switch, if the product has one, sets or removes that attribute
  and stores the choice ([setup.md](setup.md#5-dark-mode)). Set it on
  `<html>` only: tokens resolve there, so a dark subtree is not
  supported.
- **How it works.** Section 4 of `tokens.css` mirrors the neutral ramp,
  swaps `white` and `black`, and turns the pastel decorative steps into
  mid-tones. Every component reads those, so glass, paper, hairlines,
  ink and glows turn together. The accent, the 500/600 hues, the chart
  series and the status hues keep their values.
- **Pages never write `dark:`** or `prefers-color-scheme`. A value that
  must differ by theme is a token (`raised`, the status `-ink` tokens,
  `accent-band`); if none fits, ask. `components.css` uses `dark:` only
  where a light recipe means "lighter" (`btn-glass`) or reads a pastel
  that turns translucent in dark (author bubble links).
- **What stays fixed.** `on-hue` (white on a saturated fill),
  `neutral-950` (scrim), the accent, and `terminal` / `on-terminal`:
  terminals and code blocks are dark in both themes (in dark they sit a
  step lighter than the paper).

| Role | Light | Dark |
| ---- | ----- | ---- |
| Canvas | `#f5f5f7` | `oklch(14.5% 0 0)` |
| Paper, popover, dialog (`white`) | `#fff` | `oklch(20.5% 0 0)` |
| Glass (`white/30`) | translucent white | translucent dark gray |
| Hairline (`black/5`, `line`) | black at 5% | white at 5% |
| Ink | `#1d1d1f` | `oklch(97% 0 0)` |
| Prose body · headings | `neutral-700` · `neutral-900` | 92.2% · 98.5% (the mirrored ramp, set in `components.css`) |
| Link | rose highlighter band (`accent-band`); fills on hover, text `on-accent` | band at 35% rose; fills with the full rose on hover, text `on-accent` |
| Pastel glows (content) | pastel at /15–/30 | deep mid-tone at ≈9–15% |
| Selected segment (`raised`) | white | `neutral-200` (37.1%) |
| Glass button | `white/20` fill, `white/30` border | `fill`, `line-strong` border |
| Status text (`-ink`) | 700 step | 300 step |
| Selection | rose, `on-accent` text | rose, `on-accent` text |
| Terminal, code (`terminal`) | `#282828`, `#ebdbb2` text | unchanged |

Per mode:

- **Content** stays calm in dark: paper is one step above the canvas,
  prose is light gray rather than white, the identity card's glow is a
  deep tint, and nothing else gains color. The Notion page passes
  `darkMode` to its renderer when the resolved theme is dark.
- **Dashboard** gets its depth from `canvas-glow` and the mid-tone
  glows, and its state from the status `-ink` tokens
  ([dashboard.md](dashboard.md#dark)).

Check every screen in both themes; the review's visual check does.

## Off-scale values found on the site

These exist on www.whexy.com but are not part of the scale. Do not copy
them into new work; each is listed in [open-questions.md](open-questions.md).

| Value                                   | Where                                         |
| --------------------------------------- | --------------------------------------------- |
| `#dd9999` / `#bb6666` (`border-[#d99] text-[#b66]`) | Active TOC entry: an untokenized darker rose |
| `duration-300`                          | Post-list row hover wash                      |
| `duration-[0.25s]`                      | Prose link highlighter                        |
| `2.5` (10px): `mb-2.5`, `gap-2.5`, `mt-2.5`, `py-2.5` | Hero card margin, post-list row, 404 button |
| `15` (60px): `h-15 w-15`, `mr-15`       | Embed fallback avatar, 404 title bar          |
| `max-w-175` (700px)                     | Notion page column (everything else is 720)   |
| `text-black` (`#000`)                   | Wordmark, active nav link, post-list rows      |
| `text-[#666]`, `text-[#999]`, `shadow-[0_4px_6px_rgba(0,0,0,0.3)]`, terminal hexes | 404 page terminal mock (deliberate one-off) |
| `0.3em` inline-code radius              | `prism-gruvbox.css`                           |
| `mt-[25vh]`, `max-h-[70vh]`, `min-h-[80vh]` | Error card offset, TOC height, `<main>` height |
