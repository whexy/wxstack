# Components

Every component of Frost: those www.whexy.com ships, and the
dashboard components the user decided ahead of the site. If a screen
needs something that is not here, it is not part of Frost yet: follow
[build-component.md](build-component.md), and ask the user before
inventing a new look.

Each entry gives: the modes it belongs to ([content](content.md),
[dashboard](dashboard.md)), when to use it, what to use instead, the
default variant, a good and a bad example, its states, and how it looks
in dark. Site examples come from whexy/blog-1999 with colors rewritten
to semantic tokens; dashboard examples from the dashboard Frost was
extended from. Examples marked *(constructed)* are typical mistakes.

States written as **none** do not exist. Do not invent them; if you
need one, it is an open question. Focus is the same everywhere: the
accent ring, from the base layer of `components.css` when a component
does not set it itself.

Contents, shared and content mode: [Glass card](#glass-card) ·
[Panel](#panel) · [Paper and Prose](#paper-and-prose) ·
[Buttons](#buttons) · [Segmented control](#segmented-control) ·
[Nav link](#nav-link) · [Icon tile](#icon-tile) · [List row](#list-row) ·
[Numbered row](#numbered-row) · [Table of contents](#table-of-contents) ·
[Callout](#callout) · [Quote](#quote) · [Chat bubbles](#chat-bubbles) ·
[Image and caption](#image-and-caption) · [Code block](#code-block) ·
[Terminal](#terminal) ·
[Embed card](#embed-card) · [Avatar](#avatar) · [Depth3D](#depth3d) ·
[Empty state](#empty-state)

Dashboard mode: [Switch](#switch) · [Field and input](#field-and-input) ·
[Badge](#badge) · [Chip](#chip) · [Notice and toast](#notice-and-toast) ·
[Error text](#error-text) · [Data table](#data-table) ·
[Meter](#meter) · [Popover](#popover) · [Dialog](#dialog) ·
[Drawer](#drawer) · [Loading](#loading)

---

## Glass card

`glass-card` plus decorations (`glass-tint`, `glow-blob`, `glass-shine`).
Both modes.

- **Use for** a raised card that carries identity or navigation: the
  profile hero, the series card, the error card, a callout.
- **Instead:** a list of many entries → [Panel](#panel). Long-form
  text → [Paper](#paper-and-prose). Never put article body text on glass.
- **Default:** `glass-card`, `rounded-3xl`, padding set per instance
  (`p-4`, `p-6 lg:p-8`). Nested inside another surface → `rounded-2xl`.
  Page-level → add `w-full max-sm:rounded-none`.

Good (profile hero):

```tsx
<div className="glass-card mb-2.5 w-full p-6 max-sm:rounded-none lg:p-8">
  <div className="glass-tint from-blue-100/30 via-purple-50/20 to-pink-100/30" />
  <div className="glow-blob top-4 left-4 h-24 w-24 from-blue-200/20 to-cyan-200/20 blur-xl" />
  <div className="glow-blob right-6 bottom-4 h-20 w-20 from-purple-200/15 to-pink-200/15 blur-lg" />
  <div className="glow-blob top-8 right-4 h-16 w-16 from-yellow-200/15 to-orange-200/15 blur-lg" />
  <div className="glass-shine" />
  <div className="relative z-10">{/* content */}</div>
</div>
```

Bad *(constructed)*: re-deriving the surface, opaque border, dark
shadow, content not lifted above the decorations.

```tsx
<div className="rounded-3xl border border-neutral-300 bg-white/30 shadow-lg backdrop-blur-md">
  <div className="glow-blob ... " />
  <p>content</p>
</div>
```

Tint palettes in use: blue/purple/pink (+cyan, yellow/orange blobs) for
identity cards; red/orange for the series card; neutral for Quote.
Content cards use the pastel recipe, dashboard cards (App header,
Metric hero, Control bar) the mid-tone one
([foundations.md](foundations.md#decorations-in-both-themes)).

| State    | Look                                   |
| -------- | -------------------------------------- |
| Hover    | None on the card itself; wrap in [Depth3D](#depth3d) for tilt (content) |
| Pressed, loading, empty, disabled, error | none |
| Dark     | Translucent dark gray, white/5 hairline; the glows behind it become deep colored light |

## Panel

`panel`: translucent white container that holds a list. Content mode.

- **Use for** the page-level list of entries (the post list).
- **Instead:** one raised card → Glass card; reading → Paper.
- **Default:** `panel flex w-full flex-col gap-12 overflow-hidden px-6 py-8 sm:gap-16 sm:px-8 sm:py-12`.

Good (post list):

```tsx
<div className="panel flex w-full flex-col gap-12 overflow-hidden px-6 py-8 sm:gap-16 sm:px-8 sm:py-12">
  {posts.map(post => <PostRow key={post.slug} {...post} />)}
</div>
```

Bad *(constructed)*: `<div className="glass-card p-8">` around a long
list: glass is for a single raised card, and the list loses the white
legibility of `panel`.

| State | Look |
| ----- | ---- |
| Empty | One [empty state](#empty-state) line inside the panel |
| Others | none |
| Dark | `white/80` turns a dark gray panel |

## Paper and Prose

`paper` is the opaque reading surface; `Prose` is the typography
wrapper inside it. Paper in both modes (every dashboard card with data
or a form); Prose in content mode.

- **Use for** any long-form text: articles, docs, about pages.
- **Instead:** short UI text → glass or panel.
- **Default** (site `components/Layouts/Prose.tsx`):

```tsx
<div className="paper mx-auto w-full max-w-full py-10 sm:px-8">
  <div className="prose prose-neutral md:prose-lg prose-headings:font-title prose-a:break-words prose-a:no-underline prose-a:shadow-[inset_0_-0.4rem_0_var(--color-accent-band)] prose-a:transition-all prose-a:duration-[0.25s] prose-a:hover:bg-accent mx-auto !max-w-none px-4 break-words">
    {children}
  </div>
</div>
```

Links are a rose highlighter: a 0.4rem inset underline in
`accent-band` that fills the word with `accent` on hover. Headings render in `font-title`; body in `font-article`
(set on the `<article>`). Headings get `scroll-mt-24` so anchors clear
the sticky header. Components embedded in prose that bring their own
styling add `not-prose`. Small print inside prose is
`<Small>`: `text-xs opacity-80 md:text-sm`.

Bad *(constructed)*: `prose-a:text-blue-600 prose-a:underline`. Links
are never blue text; the accent is the highlighter.

| State | Look |
| ----- | ---- |
| Link hover | Highlighter fills the link background with `accent` (0.25s, off-scale; see open questions) |
| Link focus | Accent ring |
| Others | none |
| Dark | Paper one step above the canvas; prose on the mirrored ramp; the link band at 35% rose; on hover the full rose fills it and the text turns `on-accent` ([content.md](content.md#dark)) |

## Buttons

`btn-glass` and `btn-solid` (both modes); `btn-ghost` and the
`btn-sm` / `btn-danger` modifiers (dashboard). All render as `<Link>`
or `<button>`.

- **Use `btn-glass`** for actions sitting on glass (hero social links,
  "Try again", "Discard"). It is the default.
- **Use `btn-solid`** for the single primary action in a group
  ("Return to Homepage", "Save changes").
- **Use `btn-ghost`** for in-page actions that should not compete with
  the data: the App header's icon buttons (`btn-ghost p-2`, 18px
  stroke icon, `aria-label` and `title`), a pager, "Add row".
- **`btn-sm`** in dense places (a pager's "Today", a table row).
  **`btn-danger`** for a destructive action: danger text on glass or
  ghost, a `danger` fill with `on-hue` text on solid.
- **Instead:** navigation inside text → a prose link; header
  navigation → [Nav link](#nav-link).
- **Icons:** 20px (`h-5 w-5`), `fill="currentColor"`, before the label;
  `gap-2` is built in.

Good (error card):

```tsx
<div className="relative flex justify-center gap-3">
  <button type="button" className="btn-glass" onClick={() => reset()}>
    Try again
  </button>
  <Link className="btn-solid" href="/">Return to Homepage</Link>
</div>
```

Bad (site 404 page, re-implements `btn-solid` inline with off-scale
padding and its own hover):

```tsx
<Link href="/" className="bg-black-readable text-white-readable inline-block rounded-xl px-5 py-2.5 text-sm font-medium transition-opacity hover:opacity-90 sm:px-6 sm:py-3 sm:text-base">
```

Bad *(constructed)*: `<button class="btn-ghost text-red-500">Delete</button>`.
A destructive action is `btn-danger`; the hue comes from the token.

| State    | `btn-glass`                                                    | `btn-solid` | `btn-ghost` |
| -------- | -------------------------------------------------------------- | ----------- | ----------- |
| Hover    | `scale-[1.02]`, `bg-white/40`, `border-white/50`, 200ms         | none (open question) | `bg-fill`, `text-ink-strong`, 150ms |
| Focus    | `outline-2 outline-offset-2 outline-accent`                    | same        | same        |
| Disabled | `disabled`: 50% opacity, no lift, `cursor-not-allowed`         | same        | same        |
| Loading  | The icon spins while the page is busy (`busy-spin`, [Loading](#loading)); the label does not change | none | same as glass |
| Pressed  | none (open question) | none | none |
| Dark     | `fill` with a `line-strong` border; hover `line-strong` | Inverts: near-white fill, dark text | Hover fill is white/5 |

## Segmented control

`segmented` track + `segmented-item` with `segmented-active` or
`segmented-idle`, or with `aria-pressed`. Both modes. The site uses it
as the language switcher; dashboards for range, measure and grouping.

- **Use for** switching between 2–4 parallel views of the same data
  (languages, ranges, measures).
- **Instead:** site sections → nav links; actions → buttons; on/off →
  [Switch](#switch); more than 4 choices → a `select.input`.
- **Default:** links, the current one marked `aria-current="page"`. As
  buttons that re-query: `<div class="segmented" role="group"
  aria-label="Range">` with `<button class="segmented-item"
  aria-pressed="true|false">`; the classes follow `aria-pressed`. A
  label for the group sits before it (`font-title text-ink-subtle
  font-medium`), joined with `aria-labelledby`.

Good (`LanguageSwitcher`):

```tsx
<div className="segmented">
  {locales.map(l => (
    <Link
      key={l}
      href={pathFor(l)}
      hrefLang={l}
      aria-current={l === lang ? "page" : undefined}
      className={`segmented-item ${l === lang ? "segmented-active" : "segmented-idle"}`}>
      {labels[l]}
    </Link>
  ))}
</div>
```

Bad *(constructed)*: a blue pill for the active item
(`bg-blue-500 text-white`). Active is a raised white segment, not color.

| State   | Look |
| ------- | ---- |
| Active  | `bg-raised text-ink-strong shadow-sm` |
| Hover (idle) | `text-ink-subtle` → `text-ink-strong`, 150ms |
| Focus   | accent outline |
| Disabled | A disabled item: 50% opacity (dashboard) |
| Pressed | none |
| Dark    | Track white/5; the active segment is `neutral-200` (37.1%), lighter than the card |

## Nav link

`nav-link` (+ `nav-link-active`): Lato `text-sm font-medium`. Content
mode (the Site header).

- **Use for** top-level site sections in the header.
- **Instead:** in-page actions → buttons; prose → prose links.
- **Default:** idle `text-ink-soft`; current section adds
  `nav-link-active` and `aria-current="true"`. External links (About)
  stay plain `nav-link`.

Good:

```tsx
<Link href={`/${lang}`} aria-current={isBlogPage ? "true" : undefined}
  className={`nav-link ${isBlogPage ? "nav-link-active" : ""}`}>
  Blogs
</Link>
```

Bad *(constructed)*: `text-gray-600 hover:text-blue-600 underline`.

| State  | Look |
| ------ | ---- |
| Hover  | `text-ink-strong`, 150ms |
| Active | `text-black` (pure black; open question) |
| Focus  | accent outline |
| Dark   | Idle light gray; active pure white |

## Icon tile

`icon-tile`: 40px `rounded-xl` tile behind a 20px icon. Both modes.

- **Use for** the leading icon of a card header (series card), or the
  tool's logo in the App header (`bg-white/60 shadow-sm`).
- **Default:** gradient stops inline from the card's tint palette, icon
  one shade darker: `icon-tile bg-gradient-to-br from-red-500/20 to-orange-500/20` with `h-5 w-5 text-red-700`.

Bad *(constructed)*: a bare icon with no tile next to a card title, or
a solid `bg-red-500` tile.

States: none. Dark: the gradient tile keeps its hue; a `white/60`
tile turns dark gray.

## List row

The post-list entry (site `PostCard`). A title and an optional summary,
the whole row is one link. Content mode.

- **Use for** entries in a `panel` that each lead to a page.
- **Instead:** ordered steps in a sequence → [Numbered row](#numbered-row).

Good:

```tsx
<Link href={url} className="group">
  <div className="group-hover:secondbg -m-4 rounded-2xl p-4 transition-all duration-300">
    <h3 className="font-title text-lg leading-snug font-bold tracking-tight transition-colors duration-200 group-hover:text-ink-glass sm:text-xl">
      {title}
    </h3>
    <p className="font-article mt-2.5 text-sm leading-relaxed opacity-60 transition-opacity duration-200 group-hover:opacity-80 sm:text-base">
      {summary}
    </p>
  </div>
</Link>
```

The `-m-4 p-4` lets the hover wash bleed past the text without shifting
it. The site wraps the row in `text-black`, `duration-300` and
`mt-2.5`; all three are off-scale (see open questions).

Bad *(constructed)*: a bordered card per post
(`border rounded-xl p-4 mb-4`). Rows are borderless; the wash appears
only on hover.

| State | Look |
| ----- | ---- |
| Hover | `secondbg` wash on a `rounded-2xl` area; title to `ink-glass`; summary 60→80% opacity |
| Focus | Accent ring (base layer) |
| Loading, disabled | none |
| Dark | Wash is dark gray; title near-white; summary at the same opacities |

## Numbered row

The rows of the series card: a numbered badge and a title. Content
mode.

- **Use for** an ordered sequence where one item is "you are here".
- **Default:** inside a glass card, `space-y-2`:

```tsx
<Link href={href} className={`group relative flex items-center gap-3 rounded-xl px-4 py-3 transition-all duration-200 ${
  isActive ? "bg-white/40 shadow-sm" : "hover:bg-white/20"}`}>
  <span className={`flex h-7 w-7 shrink-0 items-center justify-center rounded-lg text-sm font-medium transition-all ${
    isActive
      ? "bg-gradient-to-br from-red-500 to-orange-600 text-on-hue shadow-md"
      : "bg-white/30 text-ink-subtle group-hover:bg-white/50"}`}>
    {index + 1}
  </span>
  <span className={`text-sm leading-tight ${
    isActive ? "font-semibold text-ink-strong" : "text-ink-soft group-hover:text-ink-strong"}`}>
    {title}
  </span>
</Link>
```

Bad *(constructed)*: marking the current item with a checkmark or a
green badge.

| State   | Look |
| ------- | ---- |
| Current | Raised `bg-white/40 shadow-sm`; gradient badge with `on-hue` number; semibold title |
| Hover   | `bg-white/20`; badge `bg-white/50`; title `ink-strong` |
| Focus   | Accent ring (base layer) |
| Others  | none |
| Dark    | The raised row is a dark step; the gradient badge is unchanged |

## Table of contents

Site `JumpTable`: a fixed rail in the right gutter of the 720px column.
Content mode.

- **Use for** long articles with 2+ headings, on `xl` screens only.
- **Default:**

```tsx
<nav aria-label="Table of contents"
  className="fixed top-32 right-[max(1.5rem,calc((100vw-720px)/2-15rem))] z-10 hidden max-h-[70vh] w-56 overflow-y-auto font-sans xl:block">
  <p className="text-ink/40 mb-3 text-xs font-semibold tracking-wide uppercase">On this page</p>
  <ul className="border-rule space-y-1 border-l">
    {/* li > a: "-ml-px block border-l py-1 text-sm leading-snug transition-colors duration-200", pl-4 (h2) / pl-7 (h3) */}
  </ul>
</nav>
```

Active section is tracked with an IntersectionObserver
(`rootMargin: "-96px 0px -70% 0px"`); clicks smooth-scroll unless
`prefers-reduced-motion`.

Bad (site code, off-token colors for the active entry):
`border-[#d99] font-medium text-[#b66]`. Keep it as is when reproducing
the site; do not reuse these hexes elsewhere (open question
"Accent strong").

| State  | Look |
| ------ | ---- |
| Idle   | `border-transparent text-ink-muted` |
| Hover  | `text-ink-strong` |
| Active | rose border and text, `font-medium` |
| Focus  | Accent ring (base layer) |
| Empty  | Renders nothing with fewer than 2 headings; hidden below `xl` |
| Dark   | Rail and idle entries mirror; the active rose is unchanged |

## Callout

An aside inside an article: optional title, optional faded emoji or
image watermark top-right. Content mode.

- **Use for** a self-contained note, definition, or digression.
- **Instead:** someone else's words → [Quote](#quote); the author
  talking to the reader → [Chat bubbles](#chat-bubbles).
- **Default:** `glass-card z-10 rounded-2xl px-4 py-1 backdrop-blur-sm`;
  title `font-sans text-base font-semibold md:text-lg`; body
  `prose-sm md:prose`; emoji watermark `h-24 w-24 opacity-30`
  (Twemoji), image watermark `opacity-20`, 96px.

```tsx
<Callout title="When Not to Use ORM" icon="🤔">…</Callout>
```

Bad *(constructed)*: a colored "warning" callout (`bg-amber-50
border-amber-400`). Callouts are neutral glass; there are no status
variants.

States: none. Inline code inside a callout uses a `neutral-200` chip
(`code.css`). Dark: dark glass, body text on the mirrored ramp.

## Quote

Pull quote with large serif quote marks and an optional citation link.
Content mode.

- **Use for** quoting someone else.
- **Default:** a neutral variant of glass, kept inline in the
  component (single-use flourish):
  `rounded-3xl border border-white/20 bg-gradient-to-br from-neutral-100/80 via-neutral-50/60 to-neutral-100/40 p-8 shadow-sm backdrop-blur-xl`;
  body `text-base leading-relaxed font-medium tracking-wide text-ink-glass`;
  marks `font-serif text-neutral-300/60`; cite
  `border-l-2 border-neutral-200/50 pl-4`, `text-sm font-semibold text-ink-subtle`,
  subcite `text-sm text-ink-muted`.

Bad *(constructed)*: Markdown `>` blockquote styled with a colored left
border. Use the component.

| State | Look |
| ----- | ---- |
| Cite hover (with `url`) | `translate-x-1`; cite to `ink-glass`, subcite to `ink-subtle`, 200ms |
| Others | none |
| Dark | The neutral gradient and marks mirror to dark grays |

## Chat bubbles

`Dialog` (author, right, blue) and `DialogBack` (other voice, left,
gray), each with the drawn avatar (`h-12 w-12`; mirrored for the peer).
Content mode.

- **Use for** asides in the author's own voice, or a back-and-forth
  with the reader.
- **Instead:** neutral notes → Callout.

```tsx
<div className="not-prose my-3 ml-4 flex break-inside-avoid-page items-end justify-end gap-2">
  <div className="bubble bubble-me">
    <div className="absolute inset-0 bg-white/10" />
    <div className="relative">{children}</div>
  </div>
  <Avatar className="h-12 w-12" />
</div>
```

Bad *(constructed)*: other bubble colors (green "peer"). Blue is the
author, gray is everyone else.

| State | Look |
| ----- | ---- |
| Link  | Underlined, `↗` appended; hover: me `blue-100`→`on-hue`, peer `ink-subtle`→`ink-strong` |
| Others | none |
| Dark | Author bubble unchanged, its links white; peer bubble dark gray with light text |

## Image and caption

Markdown images (site `ImgComponent`). Content mode.

- **Default:** `mx-auto rounded-lg`, sized from the file; the alt text
  doubles as a caption: `pt-2 text-center font-sans text-sm opacity-80`.
  Wrapper `not-prose break-inside-avoid-page`. Local paths resolve under
  `public/`; remote URLs render as a lazy `<img>`.
- **Instead:** SVG diagrams → `Diagram` (same caption style, no
  radius) or inline Typst SVG (`typst-diagram`).

Bad *(constructed)*: `rounded-3xl shadow-lg` on content images.

| State | Look |
| ----- | ---- |
| Error | A missing local file fails the build with a message naming the expected path |
| Others | none |
| Dark | Images unchanged; caption light gray |

## Code block

Content mode. Gruvbox dark `pre` (`prism-gruvbox.css`), `rounded-lg`, optional title
bar from rehype-code-titles: `rounded-t-lg`, gruvbox `bg0_soft`, mono
bold `text-sm`, `> ` prefix and a gruvbox-red dot. Diff lines tint
green/red at 15%; highlighted lines get gruvbox `bg1` and a blue left
border. All in `code.css`.

- **Instead:** inline code → `<code>` in prose (see open question
  "Inline code chip").

Bad *(constructed)*: a light code theme or a different dark theme.

States: none. Dark: unchanged, a step lighter than the paper. Its
background and text are the `terminal` / `on-terminal` tokens.

## Terminal

`bg-terminal text-on-terminal`: a pane that stays dark in both themes,
like a code block. Both modes.

- **Use for** an embedded terminal, a console, a live log, command
  output: anything whose content is colored for a dark background
  (shell and ANSI colors).
- **Instead:** a code sample in prose → [Code block](#code-block); a
  surface that should follow the theme → `paper` or `glass-card`.
- **Default:** `bg-terminal text-on-terminal font-mono text-sm
  rounded-xl p-4`, or square and edge to edge when the pane is the whole
  workspace. ANSI colors come from the terminal's own gruvbox palette,
  like `prism-gruvbox.css`.

Good:

```html
<pre class="bg-terminal text-on-terminal overflow-x-auto rounded-xl p-4 font-mono text-sm">$ nix flake check
all checks passed!</pre>
```

Bad *(constructed)*: `<div class="bg-ink text-on-ink">` for a terminal.
`ink` is text: in dark it turns near-white, and the shell's colors
become unreadable on it.

States: none. Dark: unchanged.

## Embed card

External-resource card (site `GithubRepo`, `Bilibili`): `secondbg`
wash, `rounded-xl`, avatar/cover left, name and stats right. Content
mode.

- **Use for** a link to a repository or video that deserves more than
  inline text.
- **Default** (GithubRepo): `not-prose mx-auto max-w-xl font-sans`,
  link `secondbg block overflow-hidden rounded-xl`, body
  `flex space-x-4 p-4`, 60px round avatar, name `text-lg` with the repo
  in `font-semibold`, description `text-sm`, stats row `text-sm` with
  16px icons, language bar `h-1.5` at the bottom.

| State   | Look |
| ------- | ---- |
| Hover   | GithubRepo: `sm:hover:scale-[1.02]`, 200ms (only when data loaded). Bilibili: none |
| Loading | none (server-rendered) |
| Error / unavailable | Same card: `placeholder` disc with an `ink-faint` glyph, message in `ink-muted` ("Repository information unavailable"), stats shown as `-` in `ink-faint`, no language bar, no hover lift |

Bad *(constructed)*: a red error box when the API fails. Unavailable
data is shown in neutral tones inside the same shape.

Dark: the wash is dark gray; the language bar keeps its colors.

## Avatar

Content mode. Two kinds: the **photo** (`rounded-full object-cover shadow-sm`,
144px hero / 64px compact, `next/image` with `priority`) and the
**drawn avatar** SVG used beside bubbles and in the error card
(`h-12 w-12`, mirrored with `scale(-1, 1)` for the peer).

- Embed avatars: 60px, `rounded-full`.

States: none.

## Depth3D

Client wrapper that tilts its child toward the cursor (react-spring).
Content mode only.

- **Use for** the one identity card on a page (hero, error card).
  `hardness` 60 on the hero (subtle), 20 on the error card.
- **Instead:** never on lists, prose, or more than one element per
  screen.

```tsx
<Depth3D hardness={60}>
  <div className="glass-card …">…</div>
</Depth3D>
```

| State | Look |
| ----- | ---- |
| Hover | Rotates toward the cursor, scales to 0.96; springs back on leave |
| Reduced motion | Not handled (open question) |

## Empty state

`empty-state`: one muted, centered line where a list or table would be.
Both modes.

- **Use for** a list, table or panel with nothing in it: "No posts
  yet", "No custom prices".
- **Instead:** an empty chart → the chart's own empty frame
  ([charts.md](charts.md#states)); missing data in a card → the
  unavailable pattern ([Embed card](#embed-card)).
- **Default:** `<p class="empty-state">No custom prices.</p>` in the
  container's place; in a table, one row with a full-width cell.

Bad *(constructed)*: an illustration, a headline and a call to action
for an empty table. Say what is empty in one line.

States: none. Dark: light-gray text.

---

The components below belong to [dashboard mode](dashboard.md). A
content page does not use them unless the user asks.

## Switch

`button.switch[role=switch][aria-checked]`: on/off, from the segmented
control: a `line-strong` track with a raised thumb; on fills the track
with ink.

- **Use for** a setting that takes effect at once (show accounts, auto
  refresh).
- **Instead:** a choice between views → segmented; a setting saved with
  a form → a checkbox (`accent-ink`, base layer).
- **Default:** labeled by text before it:

```html
<span class="font-title text-ink-subtle inline-flex items-center gap-2 font-medium">
  <span id="accounts-label">Accounts</span>
  <button type="button" class="switch" role="switch" aria-checked="false" aria-labelledby="accounts-label"></button>
</span>
```

Bad *(constructed)*: a green track when on. On is ink, not status.

| State | Look |
| ----- | ---- |
| On | Ink track, thumb slides right (200ms) |
| Focus | Accent ring |
| Disabled | 50% opacity |
| Dark | Track white/10; on is a near-white track with a dark thumb |

## Field and input

`field` > `field-label` + `input` (an `<input>`, `<select>` or
`<textarea>` with class `input`), from `btn-glass`: a translucent
`rounded-xl` box that turns more opaque on hover.

- **Use for** any form: a dialog, a drawer, a paper card of settings.
- **Default:**

```html
<div class="field">
  <label class="field-label" for="email">Email</label>
  <input class="input" id="email" type="email">
</div>
```

  Inline in a control bar: `select.input w-auto` after its label. In a
  table cell: `input w-24`.
- **Instead:** a choice among 2–4 → segmented; on/off → switch.

Bad *(constructed)*: `border-2 border-blue-500` on focus. Focus is the
accent ring.

| State | Look |
| ----- | ---- |
| Hover | `white/60` → `white/85` |
| Focus | Accent ring |
| Invalid | `aria-invalid="true"`: `danger` border, and an [error text](#error-text) under the form saying what to fix |
| Disabled | 50% opacity, `cursor-not-allowed` |
| Placeholder | `ink-faint` |
| Dark | Dark translucent box, white/10 border; native pickers follow `color-scheme` |

## Badge

`badge` (+ `status-ok|warn|danger`): a short label, from the delta
chip.

- **Use for** a state of one thing ("Prices current", "Paused",
  "Failed") next to its title or in a table cell.
- **Instead:** an identifier → [Chip](#chip); a page-wide message →
  [Notice](#notice-and-toast); a change in a number → `delta-chip`.
- **Default:** neutral (`bg-fill text-ink-glass`); a status class when
  the label is a state.

Bad *(constructed)*: a `status-ok` badge saying "Claude". Identity is a
series key, never a status.

States: none. Dark: the washes stay 12–16% of the hue; text uses the
300-step `-ink`.

## Chip

`chip`: an identifier (model ID, pattern) in mono, from the inline
code chip; may hold a remove button (`chip button`, `ink-muted` →
`ink-strong`). Status classes apply.

```html
<span class="chip">claude-opus<button type="button" aria-label="Remove claude-opus">×</button></span>
```

States: remove button hover and focus. Dark: dark-gray ground.

## Notice and toast

`notice` (+ status): a page-wide message, a `rounded-2xl` card nested
in the page. `notice toast`: the same, floating at the bottom for five
seconds, with `role="status"`.

- **Use for** something true of the whole page (load failed, data
  partial) as a [Notice row](dashboard.md#notice-row); a confirmation
  of an action as a toast ("Prices saved.").
- **Instead:** a failure tied to one field → [Error text](#error-text).
- **Default:** neutral `notice`; `status-danger` for a failure,
  `status-warn` for partial data, `status-ok` for a confirmation toast.

Bad *(constructed)*: a notice that says "Welcome to your dashboard".
A notice carries state, never greeting.

| State | Look |
| ----- | ---- |
| Hidden | `hidden` when there is nothing to say |
| Dark | `white/50` turns dark glass; status washes keep their strength |

## Error text

`error-text`: a failure in `danger-ink`, under the form or control it
belongs to, with `role="alert"`; `pre-wrap`, so a server message keeps
its lines.

Bad *(constructed)*: a modal that only says "Error". Say what failed
and what to do.

States: hidden when there is no error.

## Data table

`data-table`: a table on paper. Headers in the TOC label style
(`text-xs` uppercase `ink-muted`), rows divided by `line`, numbers
`tabular-nums`; right-align numeric cells with `text-right`. Wrap in
`overflow-x-auto` so a wide table scrolls inside its card. See the
[Breakdown table](dashboard.md#breakdown-table) block.

Bad *(constructed)*: zebra stripes and a border around every cell.

| State | Look |
| ----- | ---- |
| Empty | One `empty-state` row |
| Unavailable value | `–` in `ink-faint` |
| Dark | Rules white/5; header light gray |

## Meter

`meter` > `meter-fill` with `style="--value: 62%"`: a share of a whole
or of a limit. Neutral (`series-total`) by default; a status class when
the share is a state (quota left, error rate). Width animates over
200ms.

- **Instead:** a ranked share of an entity → `rank-track` /
  `rank-fill` with its series color ([charts.md](charts.md#marks)).

Bad *(constructed)*: a meter colored by its entity's series. Identity
is ranked bars; meters are amount or state.

States: none. Dark: track white/5; the neutral fill near-white.

## Popover

`popover`: an opaque menu or suggestion list, positioned by the page,
`z-30`. Opaque because text must not show through.

States: none. Dark: dark-gray sheet, white/5 border.

## Dialog

`<dialog class="dialog">` opened with `showModal()`: a centered paper
sheet, `rounded-3xl`, `max-w-4xl`, over a dimmed, softened page
(`::backdrop` is the scrim). Holds a form: title (`chart-title`), one
line of what it does, fields or an editable `data-table`, `error-text`,
then a footer with `btn-glass` "Discard" and `btn-solid` "Save".

- **Use for** editing a small set of values without leaving the page.
- **Instead:** a long editor beside a list → [Drawer](#drawer); a
  confirmation → a toast after the action, or an undo.

States: closed; Escape closes. Dark: dark-gray sheet over a dimmed page.

## Drawer

`scrim` + `drawer` (`drawer-head`, `drawer-body`, `drawer-foot`): a
side editor, an opaque sheet from the right, `max-w-lg`.

- **Use for** editing one row of a table in place, with room for many
  fields.

States: open/closed; focus moves into it on open. Dark: as Dialog.

## Loading

`aria-busy="true"` on the page shell while data loads; `busy-fade` on
the content (dims to 55%, 200ms), `busy-spin` on the refresh icon
(900ms turn). The old content stays readable. Before the first answer,
show only the header. See [dashboard.md](dashboard.md#dynamics).

Bad *(constructed)*: grey skeleton bars replacing the cards on every
refresh, or a full-page spinner.
