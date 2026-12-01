# Content mode

The blog style of www.whexy.com: clean, tidy, restrained and calm. A
reader came to read, so the page gets out of the way: one centered
column, opaque paper under the words, a little glass for identity and
nothing that moves unless the pointer asks.

**Use it for** posts, articles, docs, about and profile pages, lists
of entries, and error pages: anything whose job is to be read. A data,
admin, tool or monitoring screen is [dashboard mode](dashboard.md). A
page that needs both (a post with a live chart in it, a docs page
with a settings form) is the user's call: ask which mode it is.

## Character

- **One reading column.** Everything sits in `max-w-content` (720px),
  centered, edge to edge and square on phones.
- **Paper for words.** Long-form text is on `paper`; glass carries only
  identity (Profile hero, Profile strip, Series card, Error card).
- **Decoration in one place.** Pastel tint and blobs behind the one
  identity card at the top; the canvas itself stays flat (no
  `canvas-glow`).
- **Quiet motion.** Hover lifts and washes at 150/200ms, one Depth3D
  tilt per page, smooth TOC scrolling. Nothing animates on its own.
- **Neutral everything.** Ink text, the rose highlighter on links, no
  status color.
- **Both themes.** Light and a calm dark ([Dark](#dark)).

## What it uses

| Kind | Use |
| ---- | --- |
| Blocks | The blocks below |
| Components ([components.md](components.md)) | Glass card, Panel, Paper and Prose, Buttons (`btn-glass`, `btn-solid`), Segmented control (language), Nav link, Icon tile, List row, Numbered row, Table of contents, Callout, Quote, Chat bubbles, Image and caption, Code block, Embed card, Avatar, Depth3D |
| Charts | Only a figure inside an article, as a Chart card on paper in the column ([charts.md](charts.md)) |

## Do not borrow from dashboard mode

- No `canvas-glow`, App header or Dashboard shell; the page keeps the
  Site header and the 720px column.
- No status color: no `badge`, `notice` tints, red error text or green
  "done". Unavailable data is neutral, inside the usual shape
  ([Embed card](components.md#embed-card)).
- No loading spinner or `aria-busy` dimming; content is server
  rendered and appears whole.
- No forms, tables, dialogs or drawers unless the user asks for one;
  content pages have none today.

## Dark

Content pages have a dark theme too, and it stays as calm as light: the
lights go down, nothing gains color. Open
[`../assets/content-specimen.html`](../assets/content-specimen.html)
and switch the theme to see it.

| Part | Dark appearance |
| ---- | --------------- |
| Canvas and paper | Near-black canvas, paper one step lighter (`oklch(20.5% 0 0)`), no border added |
| Prose | Body light gray (92.2%), headings and bold near-white; bullets, rules and quote borders mid-gray. `components.css` maps every prose color to the mirrored ramp |
| Links | The highlighter band at 35% rose (`accent-band`), so the light text stays legible over it; on hover the full rose fills it and the text turns dark (`on-accent`) |
| Code | Gruvbox as in light, a step lighter than the paper; the inline chip turns dark gray |
| Identity cards | The pastel tint and glows turn into a deep colored glow (tokens do it; the markup is unchanged); glass buttons lighten |
| Callout, Quote, bubbles | Neutral glass turns dark gray; the author bubble stays blue with white text and links |
| Notion page | The renderer gets `darkMode` when the resolved theme is dark |
| 404 terminal | Unchanged: it is a dark window in both themes |

## Blocks

Every content page is a stack of these, and nothing else. The site
has no footer, no publication list and no feature cards; do not assume
them. When a page needs a section none of these provide, ask the user
whether it belongs before designing one.

### Page shell

Wraps every page except 404 and the global error.

```tsx
<body>
  <Header />
  <main className="bg-canvas text-ink min-h-[80vh]">
    <div className="max-w-content mx-auto box-border flex w-full flex-col px-0 py-4 sm:px-4 sm:py-10">
      {children}
    </div>
  </main>
</body>
```

Zero side gutter on mobile, so page-level cards touch the screen edges.

### Site header

`header-bar` (sticky, blurred white, `print:hidden`). One row on `sm+`:
wordmark, nav, then the language segmented control pushed right. On
mobile the nav wraps to its own row under the wordmark.

```tsx
<header className="header-bar print:hidden">
  <div className="max-w-content mx-auto flex flex-wrap items-center justify-between gap-x-8 gap-y-1 px-4 py-2">
    <Link href={home}><div className="font-title text-2xl font-semibold text-black">whexy</div></Link>
    <nav className="order-last flex w-full gap-6 pb-1 sm:order-none sm:mr-auto sm:w-auto sm:pb-0">
      {/* nav-link × 3: Blogs, Notion, About (external, rel="me") */}
    </nav>
    {lang && <LanguageSwitcher lang={lang} />}
  </div>
</header>
```

States: current section uses `nav-link-active`; the language switcher
is omitted on pages that exist in one language only.

### Profile hero

The identity card at the top of the home page (site `WelcomeCard`).
`Depth3D hardness={60}` around a page-level `glass-card p-6 lg:p-8`
with the blue/purple/pink tint, three blobs and the shine.

- Text column: name as the page `h1`
  (`font-title text-3xl sm:text-4xl font-bold tracking-tight leading-tight`),
  one line of role (`font-article text-base sm:text-lg leading-relaxed text-ink/80`,
  the organization in full `text-ink`), then a row of `btn-glass` links
  with 20px icons (`flex flex-col gap-3 sm:flex-row sm:gap-4`).
- Photo: 128px (144px from `sm`), `rounded-full shadow-sm`; above the
  text on mobile, right of it from `md`.

### Profile strip

The compact hero, on top of every article (`showButtons={false}`):
`glass-card p-4`, 64px photo left, name as a `<p>` in `text-lg`
(the article title owns the `h1`), role in `text-sm`. No buttons.

### Entry list

A `panel` of [list rows](components.md#list-row), newest first,
filtered to the page language.

### Article

```tsx
<article className="font-article pb-5 sm:pt-10">
  <Prose>
    {/* 1. Fallback note, only when the post is not in the page language:
           <p className="font-sans text-sm opacity-60"><Link …>This post is only available in Chinese.</Link></p> */}
    <h1>{title}</h1>
    <div className="-mt-5 flex items-center justify-between pb-5 font-sans text-sm lg:text-base">
      <div className="inline-flex items-center space-x-1">
        <div>{author} / </div>
        <time dateTime={date}>{format(date, "MMMM dd, yyyy")}</time>
      </div>
    </div>
    {series}   {/* Series card, if the post is in a series */}
    {body}
    {series}   {/* repeated after the body */}
    <License />
  </Prose>
</article>
```

The License line is `font-sans text-sm tracking-wider`:
"© LICENSED UNDER CC BY-NC-SA 4.0". It is the last thing in the paper;
there is no footer.

### Series card

Inside the article (`not-prose relative m-4`): nested
`glass-card rounded-2xl p-6`, red/orange tint and two blobs, header
`mb-6 flex items-center gap-3` with an [icon tile](components.md#icon-tile)
(`BookOpenIcon`, `text-red-700`) and the series name
(`font-title text-lg font-semibold text-ink-glass`), then
[numbered rows](components.md#numbered-row) in `space-y-2`.

### TOC rail

[Table of contents](components.md#table-of-contents), fixed in the
right gutter, `xl` and up, only with 2+ headings.

### Comments

Giscus thread under the article: `<div className="pb-10">` →
`<div className="mx-auto max-w-full px-2">`, loaded lazily, reactions
off. No placeholder while it loads.

### Error card

`mt-[25vh]`, `Depth3D hardness={20}`, page-level `glass-card p-4` with
the hero's tint at higher blob opacity (`/25`–`/30`). Content: the
status code as `font-mono text-9xl` digits with the drawn avatar
(`h-32 w-32`) standing in for the middle "0", then a centered row:
`btn-glass` "Try again" and `btn-solid` "Return to Homepage".

### 404 terminal

A deliberate one-off: a macOS terminal window (dark, its own hex
palette and shadow) playing an animation, then a centered "404",
"Page Not Found", a one-line explanation and a solid "Return to
Homepage" link. It renders without the header and is the only page
that does. Do not reuse its colors elsewhere.

### Notion page

Header (no language switcher) above an opaque `bg-white` `<main>` with a
700px column, rendered by react-notion-x (`darkMode` when the resolved
theme is dark). Overrides:
Lato for titles and headings, `rounded-lg` covers, images and callouts,
hairline `border-black/10` gallery cards. When Notion is unreachable:
one centered line, `font-title px-4 py-16 text-center text-ink-subtle`:
"This page is temporarily unavailable. Please try again later."

## Pages as stacks

| Page | Stack (top to bottom) |
| ---- | --------------------- |
| Home (`/en`, `/zh`) | Page shell › Site header › `space-y-8` [Profile hero, Entry list] |
| Article (`/en/posts/x`) | Page shell › Site header › TOC rail (fixed, `xl+`) › Profile strip › Article [fallback note?, title, byline, Series card?, body, Series card?, License] › Comments |
| Error (500 in a page) | Page shell › Site header › Error card |
| Not found (404) | 404 terminal (no shell) |
| Notion (`/dyn`, `/dyn/[id]`) | Site header › Notion page |
| Global error | Unstyled HTML: "Something went wrong." plus "Try again" and a home link; it replaces the document, so it cannot load the site CSS |
