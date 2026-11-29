# Set up Frost in a project

Install Frost's tokens, classes, fonts and rules into a new or existing
web project. Paths below are inside this skill's directory unless they
name the project.

## 1. Check the stack

Frost needs **Tailwind CSS v4** (CSS-first `@theme`). Check
`package.json`:

- Tailwind v4 present, or no CSS framework yet → continue.
- Tailwind v3, another CSS framework, or a non-web project → stop and
  ask the user; porting the tokens is a separate decision.

`fonts.ts` uses `next/font`. On another framework, load the same
families and weights (Lato 400/700, Fira Sans 400–700, Noto Sans SC
400/700, JetBrains Mono 400/700) and expose them as the CSS variables
`--font-lato`, `--font-fira`, `--font-notosans`, `--font-jetbrains` on
`<html>`.

Ask which modes the project needs: [content](content.md) (posts, docs,
profile), [dashboard](dashboard.md) (data, admin, tools), or both. It
decides steps 2 and 3.

## 2. Install packages

Always: `tailwindcss` (v4), `@tailwindcss/postcss`.
Add only what the project uses:

| Package | Needed for |
| ------- | ---------- |
| `@tailwindcss/typography` | `Prose` (content mode) |
| `@react-spring/web` | `Depth3D` tilt (content mode) |
| `@heroicons/react` | Icons (the site's icon set) |
| `rehype-prism-plus`, `rehype-code-titles` | Code blocks in Markdown/MDX |

Use the project's package manager and lockfile.

## 3. Copy the files

From `assets/` into the project:

| File | Destination | When |
| ---- | ----------- | ---- |
| `tokens.css`, `components.css` | `styles/frost/` | Always |
| `code.css`, `prism-gruvbox.css` | `styles/frost/` | The project renders Markdown/MDX |
| `charts.css` | `styles/frost/` | The project draws charts |
| `charts.ts` | `lib/frost-charts.ts` | The project draws charts |
| `fonts.ts` | `lib/fonts.ts` | Next.js |

Copy them unchanged. They are the shared source; a project-specific
tweak is an open question, not an edit.

## 4. Wire the stylesheet

In the global stylesheet, in this order:

```css
@import "tailwindcss";
@plugin "@tailwindcss/typography"; /* if using Prose */
@import "./frost/tokens.css";
@import "./frost/components.css";
@import "./frost/code.css"; /* if Markdown/MDX */
@import "./frost/charts.css"; /* if charts */
```

Write `@import "./frost/tokens.css" theme(static);` instead when the
project writes plain CSS that reads tokens as variables
(`var(--color-series-1)`, for chart marks): it keeps every token as a
CSS variable, used or not.

Import `prism-gruvbox.css` from the root layout next to the global
stylesheet. Put the font variables on `<html>`:

```tsx
<html lang={lang} className={fontVariables}>
```

## 5. Dark mode

Nothing to install: `tokens.css` carries the dark theme, and every page
follows the system's `prefers-color-scheme` once step 4 is done. Ask
the user whether the product offers a theme switch. If it does, store
the reader's choice and set it on `<html>` before first paint, so the
other theme never flashes:

```html
<script>
  try {
    const theme = localStorage.getItem("frost-theme");
    if (theme === "light" || theme === "dark") document.documentElement.dataset.theme = theme;
  } catch (_) {}
</script>
```

The switch itself is a `segmented` control (Light · System · Dark)
that sets `document.documentElement.dataset.theme`, deletes it for
System, and stores the choice under the same key. When Frost runs
inside a host page that has its own theme (an embedded tool), mirror
the host's theme into `data-theme` instead and offer no switch.

## 6. Add the rules

Append `assets/AGENTS.frost.md` to the project's `AGENTS.md` (create it
if missing; if the project has `CLAUDE.md` instead, use that). Fix the
`tokens.css` path in its first paragraph if you placed the files
elsewhere.

## 7. Build the shell

- Content mode: start from the **Page shell** and **Site header** in
  [content.md](content.md#blocks). Ask the user for the wordmark text
  and the nav entries; do not copy whexy.com's ("whexy",
  Blogs/Notion/About) unless this is that site.
- Dashboard mode: start from the **Dashboard shell** and **App header**
  in [dashboard.md](dashboard.md#blocks), with `canvas-glow` on
  `<body>`. Ask for the tool's name and logo.

## 8. Verify

1. Run the project's build. It must pass.
2. In the compiled CSS, `--color-white-readable` is present and a test
   class such as `text-gray-500` generates no rule (the palette is
   closed on purpose).
3. Render one `glass-card` on the canvas and look at it: light-gray
   page, translucent white card, hairline border, faint shadow. Set
   `data-theme="dark"` on `<html>`: near-black page, dark-gray card,
   white hairline.

Report what you installed, where the files went, the modes, whether
there is a theme switch, and anything you had to ask about.
