# Open questions: check with the user first

Decisions the site has not made, or has made in two ways. When a task
touches one of these, **ask the user before choosing**. Do not fill the
gap with a reasonable-looking guess; guesses become the product.

If you cannot ask (for example, you are running unattended), follow the
"Until answered" line and say in your summary which question you hit.

Frost's maintainer removes a question once it is decided and moves the
answer into tokens.css, components.md or the rules. Do not edit this
file from a project.

## Color

1. **Accent strong.** The active TOC entry uses an untokenized darker
   rose (`#dd9999` border, `#bb6666` text). Is there an `accent-strong`
   token, and where may it appear? *Until answered:* use it only in
   the TOC, as is.
2. **Pure black vs ink.** The wordmark, the active nav link and the
   post-list rows use `#000` (white in dark); everything else uses ink
   `#1d1d1f`. *Until answered:* reproduce those three as they are; use
   `ink` for anything new.
3. **Text tiers.** `ink` (#1d1d1f), `ink-strong` (neutral-900) and
   `ink-glass` (neutral-800) are within a few percent of each other,
   and some text is muted with opacity (`opacity-60`, `/80`) instead.
   Should these collapse? *Until answered:* use the token that names
   the job (see foundations.md).
4. **Idle control text.** Nav links rest at `ink-soft` (neutral-700),
   segments at `ink-subtle` (neutral-600). *Until answered:* keep each
   as built; a new control copies the nearest existing one.
5. **Selected chart range in dark.** The range a reader drags across
   is `accent/40`, which reads brownish over dark paper. Should it be
   stronger, or a different fill, in dark? *Until answered:* keep
   `accent/40` in both themes.
6. **Info status.** There are `ok`, `warn` and `danger`, and no info
   color. *Until answered:* information is a neutral `notice` or
   `badge`.

## Spacing and motion

7. **10px spacing** (`2.5`) appears in the hero margin, the post-list
   row and the 404 button. On scale it would be 8 or 12. *Until
   answered:* keep it where it is; never introduce it elsewhere.
8. **Off-scale durations:** the post-list wash uses 300ms and prose
   links 250ms; the scale is 150/200. *Until answered:* keep those two;
   use 150/200 for anything new.
9. **Reduced motion for Depth3D.** The base layer zeroes CSS motion
   under `prefers-reduced-motion`, but Depth3D's tilt is a JavaScript
   spring and ignores it. *Until answered:* leave Depth3D as is; any
   new JavaScript motion must check the media query.

## Components and states

10. **Pressed state and solid hover.** No component has a pressed
    (`active:`) state, and `btn-solid` has no hover. *Until answered:*
    do not invent them.
11. **Inline code chip.** `code.css` styles `.prose:not(pre) > code`,
    which only matches a `<code>` directly under `.prose`. On the live
    site inline code in paragraphs has no chip (transparent, semibold).
    Is the chip the intent? *Until answered:* ship `code.css` as is.
12. **Callout title font.** It uses `font-sans`; every other heading
    uses `font-title`. *Until answered:* keep `font-sans` for callouts.
13. **Embed hover.** GithubRepo lifts on hover, Bilibili does not.
    *Until answered:* keep each as built; ask before adding a third
    embed.
14. **Glow intensity.** Hero blobs sit at `/15`–`/20`, error-card
    blobs at `/25`–`/30`. *Until answered:* new identity cards use the
    hero values.

## Layout

15. **Notion column.** Notion pages use 700px (`max-w-175`); everything
    else is 720px. *Until answered:* use `max-w-content` for anything
    new.
