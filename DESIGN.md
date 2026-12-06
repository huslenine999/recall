# Recall Design System

<!-- design-md:section experience -->
## 1. Experience

<!-- design-md:claim scope kind=product-surface lang=en -->
### Scope

Recall is an offline algorithm trainer for twisty puzzles: Megaminx, Square-1, Skewb, Pyraminx, 2x2 and 3x3. It is one self-contained HTML page that installs as an app. This contract covers all three screens (Train, Cases, Settings) on desktop and phone.
<!-- design-md:claim-end -->

<!-- design-md:claim primary-tasks kind=user-outcomes count=3 lang=en -->
### Primary tasks

- Train: read a scramble, set up the case, hold to arm the timer, solve, and say "I forgot it" when the alg is gone.
- Cases: choose which cases to drill, mark them learned or learning, search, and swap in your own algs.
- Settings: theme, case pictures, trigger marks, sticker colours, export and sync.
<!-- design-md:claim-end -->

**Direction.** It should feel like a black plastic puzzle on a Stackmat: exact, quick and a little toy-like. The surfaces stay quiet graphite. Colour belongs to the stickers, the timer lights and the one yellow key.

**Principles**

- **Colour is data.** Sticker colours, group colours and the timer's red and green each mean something. Nothing else gets a hue. (From the LEGO reference: the brand palette is a set of named tokens, not decoration.)
- **One yellow key.** Sticker yellow `#FFD60A` marks the primary action and the selected alg set, and nothing else in the chrome. It plays the part LEGO's yellow bar plays: the frame you find first.
- **Every state is designed.** Each action has enabled, hover, pressed, selected and focus-visible values. This comes from LEGO's complete action states.
- **The case picture and the digits are the moments.** They get the size, the detail and the care. The chrome around them stays quiet.

**Avoid:** background colour washes, glows, frosted glass, gradient text, emoji, weight 700–900, uppercase tracked labels, and motion that loops.

<!-- design-md:section foundations -->
## 2. Foundations

**Colour roles.** The values below are Recall Dark and Recall Light. The other 53 themes come from `data/src/themes.js` through `tools/make_themes.js` with the same roles, and each one is contrast-checked.

| Role | Token | Dark | Light | Use |
|---|---|---|---|---|
| Page | `--bg` | `#100F14` | `#F1F0F4` | Background |
| Surface | `--panel` | `#1B1A21` | `#FFFFFF` | Panels, cards |
| Raised | `--raise` | `#27252F` | `#E6E4EC` | Neutral buttons, selects, selected segment track |
| Well | `--well` | `#08080B` | `#FFFFFF` | The mat: scramble, timer, case picture |
| Hairline | `--line` | `#37343F` | `#CFCCD9` | Borders, rules |
| Text | `--text` | `#F6F4EF` | `#141318` | Primary text, selected controls |
| Muted | `--mute` | `#A9A5B4` | `#5B5868` | Secondary text, idle icons |
| Key | `--pri-bg` / `--pri-fg` | `#FFD60A` / `#171302` | same | Primary button, selected alg set, new best |
| Key edge | `--pri-edge` | yellow mixed 58% with black | same | The 3px edge under the yellow key |
| Hold | `--hold` | `#FF4D5E` | `#E5303F` | Timer held, not yet ready |
| Ready | `--go` | `#2EE59D` | `#19CC82` | Timer armed |
| Best | `--best` | `#FFD60A` | `#8A5D00` | A time that beats the case's best |
| Learned / learning | `--ok` / `--warn` | `#4FE0A0` / `#FFD60A` | `#0F7A45` / `#8A5D00` | Case status |
| Danger | `--bad` | `#FF8089` | `#B8262F` | Forgot, a failed alg check |
| Focus | `--focus` | `#FFD60A` | `#2F55D4` | 3px focus ring, 2px offset |

Group colours (`SET_COLORS` in `src/app.js`) and sticker colours (`CUBE_SCHEME` in `src/diagram.js`) are fixed and never themed.

<!-- design-md:claim foundations kind=rules-or-constraints lang=en -->
**Rules**

- Switches, segmented controls and filter chips use `--text` on `--panel` (or inverted) when selected, never yellow.
- Borders are 1px `--line` hairlines. Dashed outlines mean "not in training".
- Depth comes from surface steps (`--bg` → `--panel` → `--raise`), not from shadows. The only shadows are the yellow key's edge and the menu popover.
- The page background is a flat `--bg`. No radial lights, grain or blur.
<!-- design-md:claim-end -->

**Spacing.** Use a 4px grid. Use 8–12 inside groups and 24 between groups. Page gutters are `clamp(16px, 3vw, 32px)`. The train columns sit 24 apart.

**Shape.** Framed surfaces (the mat, panels) are 16–20px. Cards are 14px. Buttons and selects are 10px, small buttons 8px. Chips are pills. An inner radius is the outer radius minus the padding.

**Motion.** Use one easing curve, `--ease: cubic-bezier(.16,1,.3,1)`. The page has one entrance: the main content rises 14px over 0.7s. Screens cross-fade in 220ms. Hovers change colour in 150ms. The yellow key presses down 2px. A case's tick pops when you switch it on. Timer colour changes take under 100ms. Nothing loops. With `prefers-reduced-motion`, every entrance and pop is off.

<!-- design-md:section typography-assets -->
## 3. Typography & Assets

**Families** (subset woff2, licences in `src/fonts/`):

- **Bricolage Grotesque**: interface text. Weights 400, 500 and 600 only.
- **Martian Mono**: scrambles, algs, times, counts and keycaps.

| Role | Size / weight | Notes |
|---|---|---|
| Timer digits | `clamp(64px, 19cqw, 172px)` / 200, 500 while held or armed | Width 96%, tabular figures, tracking −.05em (display only) |
| Scramble | `clamp(21px, 5.2cqw, 33px)` / 600 mono | Width 88%, line height 1.6 |
| Page heading | 28px / 600 | Tracking −.02em |
| Section heading | 19–20px / 600 | Tracking −.01em |
| Body | 16px / 400, line height 1.5 | |
| Labels, buttons | 14–15px / 500, selected 600 | Tracking 0 |
| Alg | 15.5–18px / 500 mono | |
| Stats | 21–24px / 300 mono | Tabular |

Sentence case everywhere. No italics for emphasis. Text under 16px never gets negative tracking.

**Assets.** The Recall symbol (`brand/recall-symbol*.svg`) and the app icons (`src/icons/`) are owned by the project. Interface icons are inline 24-unit line icons with stroke 2, drawn at 20px, in the colour of their text. Case pictures are SVG drawn from the simulator state. They are the product's main imagery, so no other illustration is added.

<!-- design-md:section components-states -->
## 4. Components & States

- **Yellow key** (`.btn.primary`): `--pri-bg` fill, `--pri-fg` text 600, 10px radius, 3px `--pri-edge` under it. Hover brightens 8%. Pressed drops 2px onto a 1px edge. Disabled is `--raise` with no edge. Used once per view.
- **Neutral button** (`.btn`): `--raise` fill. Hover goes to `--line`, pressed moves down 1px, disabled is 40% opacity. `.quiet` has no fill until hover.
- **Alg set chip** (`.set`): 1.5px hairline pill. The selected chip is the yellow key in pill form.
- **Puzzle tab / screen tab** (`.tab`, `.sub`): muted text. Hover turns to `--text`. Selected sits on `--bg` (tab) or `--raise` (screen) at 600.
- **Segmented control** (`.seg`): a `--raise` track. The selected segment is `--panel` with a hairline ring.
- **Switch**: off is `--line`, on is `--text` with a `--bg` knob.
- **The mat**: scramble and timer pad joined into one `--well` surface with one hairline. The pad's states are idle, hold (red fill plus a 5px ring), armed (green fill plus a ring), running (frame hidden, digits only), best (yellow digits plus a badge) and forgot (red word).
- **Case picture panel** (Train): the same `--well` surface and radius as the mat, top-aligned with the scramble. The Show / Last case / Hide control sits on the row above it, level with the mode select.
- **Case card** (`.tile`): `--panel`, 14px radius, the group colour as a 4px top edge. Off means dashed and 60% opacity. A failed check gets a `--bad` border. The status word shows only for Learning and Learned. New shows just its glyph. Times show only once there are some.
- **Focus-visible**: a 3px `--focus` outline with a 2px offset on every control. Hidden checkboxes pass the ring to their card.

<!-- design-md:section layout-platforms -->
## 5. Layout & Platforms

- **Desktop (≥ 861px)**: header in one row (wordmark, puzzles, sets, screens). Train is a 1.4fr / 1fr grid: the mat on the left, the case picture and session on the right, both columns starting on the same line. Cases uses an auto-fill grid with a minimum width of 236px and a sticky toolbar on a flat `--bg`.
- **Tablet (761–1100px)**: the alg sets wrap to a second header row.
- **Phone (≤ 860px)**: one column in solving order: scramble, timer, case picture, buttons, session. The screen tabs become a fixed bottom bar, 68px plus the safe area. Touch targets are 44px or more.
- **Minimum width** is 320px. Long algs wrap and never widen a card (`minmax(0, 1fr)`).
- **While the timer runs**, everything except the digits fades out.

<!-- design-md:section content-locales -->
## 6. Content & Locales

- English only (`lang="en"`). The fonts are subset to ASCII plus © · – — ’ “ ”. Any new symbol must be added to the subset.
- Write plainly and briefly, like a cuber talking to a cuber: "Hold Space until it turns green", "I forgot it: show answer", "Again soon".
- Use the community's own terms (PLL, OLL, EP, PBL, CSP, sune, sexy, sledge) and never explain them in the interface.
- Times are written like cstimer: `12.34`, then `1:02.34`. An empty value is an en dash.
- No exclamation marks, no greetings, no hype, and no period at the end of short labels.

<!-- design-md:section governance -->
## 7. Governance

<!-- design-md:claim authority kind=project-system lang=en -->
### Authority

This document is the project design contract for the declared scope.
<!-- design-md:claim-end -->

<!-- design-md:claim application-priority order=prompt-fact,repository-fact,system-contract,reference-inspiration lang=en -->
### Application priority

1. Direct user instructions for the requested scope.
2. Repository facts.
3. This system contract.
4. Reference inspiration.
<!-- design-md:claim-end -->

<!-- design-md:claim unknowns policy=absent-at-smallest-unresolved-boundary lang=en -->
### Unknowns

Omit only the smallest unresolved value or group. Do not replace it with a plausible default.
<!-- design-md:claim-end -->

<!-- design-md:claim changes policy=review-record-validate-before-adoption lang=en -->
### Changes

Record, review, and validate changes before adoption.
<!-- design-md:claim-end -->

### Notes

- Derived from the shipped code on 2026-12-07. The LEGO reference (oh-my-design archive, `verified_v2`) supplied the principles: named colour roles, one frame colour, complete action states. No LEGO value, font or asset is used.
- Theme colours change in `data/src/themes.js`, then `node tools/make_themes.js`. `npm test` fails if any theme fails contrast.
- A new component adds its states to section 4 in the same commit.
