# Add or change a component

Read first: [components.md](components.md),
[foundations.md](foundations.md), [open-questions.md](open-questions.md),
and [`../assets/components.css`](../assets/components.css).

## 1. Look for it first

Search components.md, components.css and charts.md for the job, not
the name (a "pill toggle" is the segmented control; a "status pill" is
a badge; a "tag link card" may be an embed card or a list row).

- It exists → use it at its default variant, if it belongs to the
  page's mode. Stop here unless the task is to change it.
- It exists in the other mode only (a `badge` on a blog post, a List
  row in a dashboard) → ask; the modes keep apart on purpose
  ([content.md](content.md), [dashboard.md](dashboard.md)).
- It exists but needs a variant or state that is not documented → that
  is a change (step 3), and probably an open question.
- Nothing does the job → step 2.

## 2. New component

1. Say which mode it is for, find the closest existing component in
   that mode, and say which one you derive from. Reuse its surface,
   radius, padding, type and hover language.
2. If there is no close analogue (a new kind of control, a chart form,
   a navigation pattern), **ask the user before building**. Show what
   it is for and which existing component you would derive it from.
3. Build it from tokens and Frost classes only:
   - Surface: `glass-card` (raised), `panel` (content list container),
     `paper` (reading, data, forms), `popover`/`dialog`/`drawer`
     (floating; opaque), `secondbg` (hover wash).
   - Radius one step below its container (3xl > 2xl > xl > lg > md).
   - Text `text-sm` in `font-title` for controls, `font-article` for
     reading text; colors from the `ink-*` tokens; status (dashboard
     only) from the `status-*` classes and `-ink` tokens.
   - Hover: lift ≤ `scale-[1.02]`, more translucency, or the wash;
     never a color change alone. `duration-150` for color,
     `duration-200` otherwise.
   - Focus: the accent ring (base layer, or
     `focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent`).
4. Check it in dark (`data-theme="dark"` on `<html>`). If it needs a
   different value there, it needs a token: ask. Never write `dark:` in
   the project.
5. Make it a class in `styles/frost/components.css` only when it is
   pure styling used three or more times; otherwise a React component
   with utilities.

## 3. Change an existing component

1. Find every usage (`rg -n "<ComponentName|class-name"`) and list
   them. A change applies to all of them.
2. Keep every documented state working, in both themes. Remove a state
   only if the user asked.
3. Add a state only if it is needed now and the vocabulary below has
   it. Pressed does not exist anywhere yet (open question 10): ask
   before adding one.
4. If the change touches a value on the off-scale list or an open
   question, ask.

## 4. States

For each state the component has, use the existing vocabulary:

| State | Frost vocabulary |
| ----- | ---------------- |
| Hover | Lift, translucency or wash (see above) |
| Current / selected | Raised (`bg-raised` or `bg-white/40`, `shadow-sm`), stronger text; `aria-current` or `aria-pressed` |
| Focus | Accent outline ring |
| Disabled | `disabled` attribute: 50% opacity, no lift, `cursor-not-allowed` |
| Loading (dashboard) | The page's `aria-busy`: content dims (`busy-fade`), the control's icon spins (`busy-spin`); no per-component spinner |
| Invalid (dashboard) | `aria-invalid="true"`: `danger` border, plus `error-text` saying what to fix |
| Status (dashboard) | `status-ok`, `status-warn`, `status-danger` on a badge, chip, notice or meter |
| Unavailable | Same shape; `placeholder` disc, `ink-muted` message, `ink-faint` values; no hover |
| Empty | `empty-state`: one muted line in the component's place |

Make the state truthful: what the component shows (current item,
label, count, status) must come from the same data that decides it.

## 5. Document it

Write an entry for it in the components.md format: mode, when to use,
use instead, default, good example, bad example, states table with a
Dark row. Put it in your summary for the user to approve. Do not edit
the shared `frost` skill folder yourself; it serves every project.

## 6. Review

Follow [review.md](review.md) on the changed files and fix every
**fail**.
