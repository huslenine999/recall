# Recall (CubeTrainer): handoff (as of 2026-11-09)

A local, offline alg trainer for **Megaminx** and **Square-1** (PLL, EP, CSP and PBL so far), built because SpeedCubeDB's trainer is broken.
One self-contained HTML file, works on laptop and phone. Owner: hu$lenine (Megaminx sub-50, learning full PLL from
Raul Low Beattie's sheet; trains Square-1 EP).

Name: the site is called **Recall** (title, footer, export file `recall-progress.json`). The folder and repo keep the old name.
**Edit `src/`, never `dist/`:** `dist/index.html` is rebuilt from `src/` on every build, so changes made there are lost.

## Hosting

Deployed on Vercel from the GitHub repo. `vercel.json` tells Vercel to run `node build.js` and serve `dist/`.
Progress is stored in each browser's localStorage, so laptop and phone do not sync (use Settings > export/import).

## Run / build

- Open `dist/index.html` in a browser. It is fully offline (data, engines, app and fonts are inlined).
- Rebuild after editing anything in `src/` or `data/`: `node build.js` (plain Node, no dependencies).
- `build.js` fills four placeholders in `src/index.template.html`: `/*__FONTS__*/`, `/*__DATA__*/`,
  `/*__ENGINES__*/` (megaminx.js, square1.js, diagram.js, scramble.js), `/*__APP__*/` (app.js).

## Layout

| Path | What it is |
|---|---|
| `src/index.template.html` | Markup + all CSS (design tokens, light/dark, responsive) |
| `src/app.js` | UI, state, training logic, Cases screen, drawer editor, settings |
| `src/diagram.js` | SVG case diagrams generated from simulator state (Megaminx + Square-1) |
| `src/megaminx.js`, `src/square1.js` | Puzzle simulators / analysis (`M.run`, `M.analyze`, `S.caseState`, ...) |
| `src/scramble.js` | Builds the setup scramble from an alg (`mmSetup`, `sqSetup`) |
| `src/fonts/` | Bricolage Grotesque + Martian Mono (woff2, licences included) |
| `data/megaminx.json` | 151 PLL cases: `{id, set, alg, fixes}` |
| `data/square1_pbl.json` | 967 PBL cases: `{id, top, bot, layers, slices, alg, ct, cb}`; `top`/`bot` are the sheet's PLL-style names of the two layers, `ct`/`cb` the verified class of each layer's piece permutation |
| `data/square1_csp.json` | 179 CSP cases (90 cube shapes x even/odd): `{n, name, section, parity, alg, key}`; `key` is the shape (corner/edge pattern of both layers) the alg starts from |
| `data/square1_ep.json` | 99 EP rows: `{u, d, parity, algsNoFlip, algsFlip, prob, count, note}` (becomes 146 cases: no-flip + flip) |
| `data/verification_report.md`, `tools/` | Scripts used to parse the PDFs and verify every alg against the simulators |
| `Alg Trainer Build Plan ... .md` | The original build plan |

## Current state

**Sections** (top tabs "Megaminx" / "Square-1", plus a row of sets under them, defined by `SETS` in `app.js`):

- Megaminx: **PLL** (ready, 151 cases), **OLL** (empty, "soon")
- Square-1: **EP** (ready, 146 cases), **PBL** (ready, 967 cases), **CSP** (ready, 179 cases), **OBL** (empty, "soon")

Empty sets show a "No <puzzle> <set> algs yet" screen; keyboard shortcuts are disabled there. Settings works on every set.
The last chosen set per puzzle is remembered.

**Screens per set:** Train (scramble, hold-Space timer, reveal, Forgot / Again soon / Delete last, weighted random or
recap mode, session list), Cases (filter chips, "Select cases" menu, sort, whole card toggles the case, Edit drawer with
live diagram preview), Settings (theme, show diagram, Megaminx sticker colours, export/import, reset).

**Diagrams (generated, never hand-drawn):**

- Megaminx: U face as on Macdiarmid's sheet: rounded pentagon centre, 5 edge pieces (narrow at the rim, wide at the
  centre), 5 kite corners on a black body, a seamless mitred ring of side stickers (edge sticker wide on the outside),
  optional thin yellow arrows (double-headed = swap, curved = 3-cycle); **arrows are off by default** (Settings > "Show arrows on Megaminx cases", `settings.mmArrows`) because the user found them confusing. The coloured "petals" outside the ring were removed on
  request (the sheet's E3 picture has them, so they may be wanted back). Default sticker colours are sampled from the
  sheet (soft/pastel); the user can change them in Settings, and saved colours override defaults.
- Square-1: two square layers **side by side**, U on the left (dark pieces), D on the right drawn as seen from below
  (mirrored, white pieces), each with a red slice line, headings "U top layer" / "D bottom layer", and a
  "middle square / middle flipped" badge. Saturated colours: top layer clockwise from the right side is green, red,
  blue, orange. A dark wedge in D (or white in U) means a piece of the other layer is sitting there. Yellow arrows
  (with a dark outline) mark misplaced edges. Square-1 colours are fixed (not in Settings).
- Case images have a **transparent background** (they sit on the card), text uses the theme colour.

- Square-1 slice marker: a thin, semi-transparent red line drawn *behind* the pieces, so it only shows as a tick above and below each layer
  (it used to be a thick line over the cube and the user found it too loud).
- Square-1 CSP: the same two-layer frame and the same piece/sticker-ring drawing as EP (`sqLayer`, which now draws any layer shape: edges are
  30 degree wedges, corners 60 degree kites), but colourless (`CSP_LOOK` in `diagram.js`): dark U pieces, white D pieces, grey stickers.
  The badge shows whether the middle layer is flipped.
- Square-1 PBL (`pblDiagram`): cube shape with every piece coloured, no arrows, no middle-layer badge. Each layer is turned to whichever of its
  four positions leaves the most pieces at home (the case is the same up to turning a layer).
  Even and odd of one shape look the same apart from that badge; the case title says which one it is.

**Storage (localStorage keys):** `at.mm.v1`, `at.sq.v1`, `at.csp.v1`, `at.pbl.v1` (selection, status, times, alg edits), `at.settings.v1`,
`at.colors`, `at.sets.v1` (last set per puzzle). Export/import in Settings covers mm, sq, csp, pbl and settings (older exports without csp/pbl still import).

## Internals worth knowing

- Internally there are four data keys: `'mm'` (Megaminx PLL), `'sq'` (Square-1 EP), `'csp'` and `'pbl'` (Square-1 CSP and PBL). `ui.puzzle` is the tab
  (`'mm'` or `'sq'`); `dk()` in `app.js` gives the data key for what is on screen (`'csp'` / `'pbl'` when Square-1 is on that set). Everything that
  touches cases, stats, diagrams or scrambles goes through `dk()`. `ready()` is true for PLL, EP, CSP and PBL.
- **Adding OLL / OBL is more than adding data.** It needs per-set case lists, db keys and stats (follow what CSP did: a new data
  key in `KEYS`, `DATA_*` in `build.js`, a branch in `verifyAlg`, `diagSvg`, `viewCases`, `previewOne`, and a setup function in
  `scramble.js`). `sqLayer` draws any layer shape (OBL can use it, with its own sticker colours), and
  OLL needs a Megaminx orientation diagram (PLL diagrams show permutation arrows).
- **CSP specifics.** The sheet's algs go from a shape to a cube shape, so the case is read off the *reversed* alg: `S.cspState(alg, key)` runs
  `invert(alg)` from a solved cube with a layer pre-turn that keeps every slice legal (turns of 3 slots, or offset by 1 for odd cases), and
  `S.shapeKey` gives the corner/edge pattern of both layers. Some algs fit two shapes from different pre-turns, so the stored `key` picks the
  labelled one. `X.cspSetup` builds the scramble (random whole-cube spin, then the reversed alg; no wrapper after it, since a turn there would
  change the start position the alg expects). In the sheet's names the bottom layer is seen from below, so left/right of pawns and fists are
  swapped for the second word. Star odd algs are `0,2` + the even alg; "square square" has only an odd alg; "kite kite" odd is a single slice.
  Run `node tools/verify_csp.js` after any change to the data or the simulator (checks all 179 cases and 20 scrambles each).
- Per-set data should follow the existing pattern: parse the sheet, verify every alg against the simulator
  (`tools/verify_*.js`), then build the cases.
- A tile click is handled in `wireCases()` (delegated on `.tiles`); the visually hidden checkbox keeps it keyboard
  accessible. The Edit and status buttons stop it from toggling.

## Decisions and history

- Redesigned the whole UI (dark/light, mobile bottom nav, measured sticky header, container-query timer sizing).
- Diagram style was iterated against the user's pictures: the sheet (E1/E3) for Megaminx and a hand-drawn reference for
  Square-1. A photo of the real puzzles (round Megaminx centre) was tried and rejected in favour of the sheet's look.
- Megaminx colours stay on the sheet's soft palette; only Square-1 was made saturated. Ask before changing Megaminx.
- Square-1 "D" is deliberately mirrored (seen from below) to match the reference.

## Known gaps / next steps

1. User will send the **OLL** (Megaminx) and **OBL** (Square-1) algorithms. Build each set (see above).
   The CSP data came from the user's "Squanmate cube shape + parity" PDF (text pulled with `pdftotext -bbox-layout`, algs assigned to case and
   even/odd by their column position; the sheet's tips and notes are not included).
2. (Fixed) On phones the revealed answer now sits right under a compact timer, with Next pinned above the nav bar.
3. Square-1 colours are not customisable yet.
4. No automated tests for the UI; verification is by the scripts in `tools/` and Playwright screenshots.

## Working notes for the next session

- Edit in a scratch copy, `node build.js`, test with Playwright, then copy to the project folder and rebuild there.
- When copying files to the user's machine via the file-staging tool, wait a few seconds after the copy and compare
  checksums (`md5sum`) of the source and the destination, because an early commit once wrote stale content.
- Git: local repo on `main`, remote `origin` = https://github.com/huslenine999/algtrainer.git. The first push has NOT happened yet:
  the cloud session had no GitHub credentials. Push from a terminal in this folder: `git push -u origin main`.

## PBL notes (Daniel's public PBL doc, .xlsx)

- Source: the "Raw Algs" sheet has one alg per (top layer, bottom layer) pair in plain `a,b/` notation (the Karnaukh-notation letter sheets are
  not needed). 22 PLL-style names per layer x 22 x 2 (both layers "even" or both "odd") = 968 rows; minus the solved cube = 967 cases.
  One row, **M / Db, was blank** in the sheet; its alg is the Db / M alg with the two layers swapped (`a,b` -> `b,a`), verified like the others.
- A PBL alg starts from a cube shape, so the case state is `S.cspState(alg)` (inverse alg run from a solved cube); `S.pblClass(state)` gives each
  layer's piece-permutation class up to turning that layer. `node tools/verify_pbl.js` checks all 967: legal, cube shape, pieces stay in their
  layer, class matches the stored `ct`/`cb`, 44 names <-> 44 classes per layer one to one, and scramble + alg solves the cube.
- The Cases screen shows PBL 90 tiles at a time ("Show more") because drawing 967 diagrams at once is slow; filters are slice-count chips plus
  Top / Bottom name selects. Scrambles use `X.cspSetup` (random whole-cube spin, then the reversed alg), so the user has to AUF/DUF into the alg.

## Train flow (continuous, cstimer-style)

- Hold Space (or the timer on a phone), let go to start, any key / tap stops. Stopping records the solve and the **next case is shown at once**;
  the previous case, its algs and stats are hidden. The timer keeps the last time until the next solve starts (`run.time`).
- The rail shows only the case picture of what is being solved (`settings.showCase`, default on; replaces the old `settings.preview` study mode).
- "I forgot it: show answer" (F) records a fail and opens the answer panel; Space / Next goes on. "Undo forgot" lets you try that case again.
- Under the buttons a "last solve" row shows the previous case's name and time with Show alg (`ui.peek` toggles a panel for it), Again soon and Delete.
- Shortcuts, matched by `e.code` (Option+Z types a symbol on a Mac): Alt/Option+Z delete last solve (`doUndo`; also Backspace), Alt/Option+D reset the
  session (`resetSession`; clears only this visit's list, each case's saved stats stay), Alt/Option+3 mark the last solve as forgot (cstimer's DNF key).
  The label is the Option sign on Apple platforms and `Alt+` elsewhere (`MOD`). They are listed in Settings and under the Train buttons (hidden on touch).
- `sess[dk()]` is the single source for the last solve and for undo: each entry is `{id, time|null}`; deleting pops the entry and reverses the case stat.
- A tap that stops the timer must not start the next hold: `ptrStopped` guards the `#timer` pointerdown.
- Phone (<= 860px): `.train` is a flex column (`display:contents` on `.stage`/`.rail`), ordered stage bar -> scramble -> timer -> case picture ->
  buttons -> last-solve row -> peeked case -> session. After "show answer" it becomes time -> answer -> Next (sticky above the nav bar) -> session.
- Session panel: Solved, Forgot, Mean, Best, Ao5, Ao12 (`aoText` in `app.js`: drop best and worst, a forgotten case counts as the worst, two or more forgotten = DNF).
- Square-1 scrambles use a smaller font (`.scramble.sq`) so they fit in fewer lines.

## Performance notes

- Startup checks only the set on screen (`ensure(dk())` in `render`/`nextCase`); the other sets are checked a few cases at a time in idle time
  (`warm`, `requestIdleCallback`). `checked[p]` counts how far each set is; import resets it to 0.
- Cases cards use `content-visibility:auto` so off-screen cards are not laid out or painted. Card clicks (select, status, Edit) go through one
  delegated listener on `.tiles`; a status change replaces only that card's HTML.
- `--top-h` / `--nav-h` come from ResizeObservers (no forced layout on render). Avoid reading layout (getBoundingClientRect, scrollLeft) in render.
- Fonts are subset to ASCII plus a few symbols (copyright sign, middle dot, dashes, curly quotes) with
  `pyftsubset <font> --unicodes="U+0020-007E,U+00A9,U+00B7,U+2013,U+2014,U+2019,U+201C,U+201D" --layout-features='*' --flavor=woff2`.
  If new UI text uses another non-ASCII character, add it there and re-subset from the original Google Fonts files.
- build.js drops unused data fields and embeds each set as `JSON.parse('...')`.

## Offline app, Square-1 colours, preferred algs

- **PWA.** `build.js` writes `dist/manifest.webmanifest`, copies `src/icons/*` and writes `dist/sw.js` from `src/sw.js` (cache name `recall-<hash of the built html>`,
  so every build replaces the old cache). Navigations are served from the cache and refreshed in the background, so a new version shows up on the
  next open (a toast says so). `app.js` registers `sw.js` only on http(s). Settings has an Offline group (status text, Install button on Chrome/Android).
  Icons are generated by `node tools/make_icons.js` (needs Playwright); the PNGs are committed in `src/icons/`. `vercel.json` sends `sw.js` with no-cache.
  Test: serve `dist/` over http, load once, go offline, reload.
- **Square-1 colours.** `sqColors` ({face, faceD, sides[4]}, `at.sqcolors`) feed `square1Diagram` and `pblDiagram`; CSP stays neutral. Included in export/import.
- **Preferred alg.** `db[p].pref[caseId] = alg text`. `prefAlg(p, c)` returns it while it is still one of the case's checked algs. It is used for the scramble
  (`newRound`), the diagram, and the order of the alg lists (`algsHtml`: starred first, others dimmed). The star only shows when a case has two or more checked algs;
  clicking it again clears the choice. Stored with each puzzle's data, so it is exported too.

## Megaminx OLL
- Data: `data/megaminx_oll.json` (257 cases, 649 algs, from SpeedcubeQuest's PDF). `cls` is the case's sticker pattern (up to AUF), computed by `Megaminx.ollPattern`.
- Data key `oll`. An alg passes when F2L is solved by it and its case class equals the case's `cls`.
- Diagram: `Diagram.megaminxOllDiagram` (yellow = U colour, dark = not).
- Left out because the PDF text was garbled: 2B third alg, 10B- second alg (lowercase f).
- Alg AUFs were re-aligned (68 algs) so every alg of a case starts from the same picture.

## Trigger marks
- Settings: Trigger marks (Boxes / Brackets / Off, default Boxes) and Show trigger names. `chunks()` and `algText()` in app.js.
- Megaminx: dictionary TRIGS (sune, antisune, sexy, sledge, hedgeslammer), longest match first, other moves left plain. Square-1: each turn between slashes.
- Not done: typing your own brackets in the Edit drawer; per-move fingertrick notes; the PDF's own trigger groups (its box layout is too garbled to read reliably).

## Recap fix
- Recap mode ("each case once") showed "No cases selected" after the first solve: `run.queue.shift()` sat inside `pool.find`'s callback, so it emptied the queue. Now one id is taken per round, and ids unselected mid-round are dropped.

## Sync code (no accounts)
- `api/sync.js` (Vercel function, no dependencies): GET ?code= loads, POST {data} makes a code, POST {code,data} saves. Storage is Upstash Redis via REST; env vars KV_REST_API_URL/KV_REST_API_TOKEN (or UPSTASH_REDIS_REST_URL/TOKEN). Without them it answers 503 "not set up".
- Codes: 8 chars from 23456789ABCDEFGHJKMNPQRSTVWXYZ, shown ABCD-EFGH. Kept 400 days after the last use. 120 requests/min per IP, 900 KB cap.
- App: Settings > Sync. Every change to progress/settings/colours marks it dirty and saves 2.5 s later; pulls on open, on returning to the tab (15 s throttle) and when back online. Merge: practice stats per case keep the more recently used side; selections, own algs, stars and settings come from the side that changed.
- The service worker skips /api/.

## 2026-11-12: usability, accessibility and tooling pass

- **Tooling.** `package.json` (no dependencies): `npm run dev` (`tools/dev.js`: serves dist on :5173, rebuilds on save, live reload, real `/api/sync` handler, no service worker),
  `npm test` (`tools/test.js`: build, built-page sanity, data ids, CSP/PBL verify, scramble test, sync API answers 503 when not set up), `npm run test:ui` (`tools/smoke.js`, Playwright).
  `README.md` is the entry point for people; this file stays the detailed notes.
- **Address bar.** `#puzzle/set/screen` (`routeHash`, `readRoute`, `writeRoute` in app.js; the old `#sq` still works). Changing screen adds a Back step; opening the alg editor adds one too
  (`history.state.edit`), so Back closes it on a phone. `closeEditor()` is the one way to close the editor: it takes that Back step and returns focus to the card's Edit button.
- **Search on Cases** (`ui.q`, `filterCases`, `tilesHtml`, `setQuery`): matches case name, group, status, alg text (spaces optional) and, on Megaminx, trigger names ("sune").
  Typing redraws only `#tilesWrap`, so the box keeps focus. `/` focuses it, Escape clears it. Card clicks are delegated on `#tilesWrap` (was `.tiles`). "Select all shown" follows the search.
- **First visit.** `introHtml()` shows a three-step card above Train until `settings.seenIntro`; people who already have stats never see it. Settings > Training > "How Recall works" shows it again.
- **Hints follow the input in use** (`touchMode`): a touch switches the wording to "tap", Space switches it back. It starts from `(pointer: coarse)`.
- **Toast**: `toast(msg, { ms, action, fn })`. Longer text stays longer; the new-version toast has a Reload button.
- **Fixes.** Phone: the timer hint overlapped the digits. The sync code box had no focus ring (`--ink` did not exist). Trigger names used an undefined font variable.
  Import asks before replacing, accepts the same file twice, and redraws. Saved data with missing or damaged parts no longer breaks startup (`fixDb`, `stat`).
  A failed save (storage full or blocked) now says so once instead of failing silently. Tabs move with the arrow keys; Tab stays inside the open editor.
- **Known data problem.** Square-1 EP "H / W" (no flip): the sheet alg `/ -3,0 / 3,3 / 3,0 / 1,0 / -2,4 / 2,-4 / 0,4 / -1,-1 / -1,-1 / 1,-4 / -3,-3 /` hits an illegal slice in the simulator,
  so EP trains 145 of 146 cases and that card shows "check". Needs comparing with the source sheet. `tools/smoke.js` expects 145 until it is fixed.
- **CI.** `.github/workflows/ci.yml` runs `npm test` on every push to main and on pull requests (the browser test is not in CI; run `npm run test:ui` locally).

## Square-1 OBL
- Data: `data/square1_obl.json` (185 cases from HCubist's OBL sheet by Hitesh Kumar Bhuwalka, hcubist.com). Fields: id (the sheet's name, top / bottom), slashes, alg, cls.
- `Square1.oblClass(st)`: per layer, which of its 8 pieces belong on top (corner, edge, ... in ring order), smallest over 90-degree turns; "top/bottom". An alg passes when it starts from a cube shape and its class equals the case's `cls`.
- `Diagram.oblDiagram`: cube shape, pieces in the U or D colour only (Square-1 colours from Settings).
- Data key `obl`; filters by number of slashes. Scrambles use `cspSetup(alg, CUBE_SHAPE)` like PBL.
- `tools/verify_obl.js` (in `npm test`): class matches, no duplicates, scramble + alg orients both layers.
- Names cut off in the PDF's text were restored (Pinwheel, Snoopy).

## 2026-11-12: visual refresh

Colours, fonts and the icon are unchanged on purpose; the refresh is structure and shape.

- **Header is one row**: a "Recall" wordmark (`#brand`, goes to Train), puzzle switch, alg sets, then the screens on the right. `#sets` now lives inside `.top-in`; `.sets-row` is gone.
  On a phone the wordmark hides and puzzle and sets each take a full row, as before.
- **The mat**: scramble and timer are one framed surface (`.scramble` + `.pad`, joined by a negative margin equal to the stage gap: 12px, 14px on a phone).
  It sits on `--well`, a new token darker than the page in dark themes and white in light ones; palettes set it in `applyTheme` (`PAL_VARS` includes it).
  Hold and armed still flood the timer red and green. Digits are lighter and wider (weight 500, stretch 84%).
- **Rail**: the case picture stands on the page with no card or heading. The session is a scorecard: ruled stat cells and numbered solves (`.ix`).
- **Cases**: a case you train is a solid card with a strip of its group colour on top; a case you skip is an empty dashed outline, dimmed. The full coloured outlines are gone.
- **Radii by role**: framed surfaces 16 to 20px, buttons and selects 10px, small buttons 8px, chips stay pills.
- After "I forgot it" the page scrolls to the top so the answer is in view on a phone.

## 2026-11-13: renovation ("black plastic and stickers")

Reference for the look: the puzzles themselves, black plastic with bright stickers. Fonts are unchanged (Bricolage, Martian Mono) but used at their extremes.

- **Colour tokens** (top of `src/index.template.html`): near-black `--bg`/`--panel`/`--raise`/`--line`, sticker yellow `--pri-bg` (#FFD60A), red `--hold`, green `--go`.
  New tokens: `--pri-edge` (the darker edge under yellow keys), `--glow2`, `--glow3`, `--glow-a` (background lights), `--ease`. Palettes set the glow tokens in `applyTheme`.
  `theme-color` metas and the manifest colours in `build.js` follow the new background. The app icons still have the old indigo background (`tools/make_icons.js` would redo them).
- **Background**: `body::before` is a fixed layer with three soft coloured lights and a grain texture.
- **Header and Cases toolbar are frosted** (see-through with blur). The header's blur lives on `.top::before`, not on `.top`: a backdrop-filter or transform on `.top`
  itself makes it the containing block for the phone's fixed bottom nav and drags the nav up into the header. The opening animation of `.top` is opacity-only on phones for the same reason.
  `tools/smoke.js` checks the nav sits at the bottom.
- **Type**: headings 800 with tight tracking; timer digits thin (200) and wide, heavier (500) while the pad is red or green; stats numbers 300.
- **Yellow key**: `.btn.primary` and the selected alg set have a hard darker edge and press down when clicked.
- **Timer**: holding and armed add a glow ring; while running, the frame disappears and only the digits remain.
- **Motion**: one entrance when the app opens (`body.boot`, removed after 1.4 s in app.js), a 220 ms fade between screens (`main.animate` in `render`), a pop on the tick when a case is switched on (`.tile.pop`).
  All of it is off under prefers-reduced-motion.
- **Lost and restored on 2026-11-13**: the 2026-11-12 visual refresh was written over `src/app.js` and `src/index.template.html` from a copy that predated the OBL commit (64c4040),
  so OBL showed "soon" in the working tree until this session merged the two again. HEAD always had OBL.

## 2026-11-13: polish pass (same look, pushed further)


- **Fixed.** Below 861px the "Select cases" menu opened behind the cards (`.cases-top` now has its own layer: `position:relative;z-index:10`).
  On 320px phones the Cases screen was wider than the screen (single-column grids now use `minmax(0,1fr)`, not `1fr`, so a long alg cannot widen a card).
  `tools/smoke.js` now checks seven screens at 320px.
- **Times read like cstimer**: `12.34`, then `1:02.34` from a minute (`fmt` in app.js). The idle timer shows `0.00`.
- **Timer feedback.** A solve that beats that case's best (and is not its first time) turns the digits yellow (`--best`) with a "New best on <case>" badge on the pad, and a "Best" tag in the last-solve row (`lastBest()`).
  After "I forgot it" the pad says "Forgot" in red instead of a dash. The session list colours the session's fastest solve.
  Hold and armed draw a solid outline ring, not a glow.
- **Cases progress.** A bar over the set: learned (green), learning (yellow), new, with counts (`progHtml`); it updates when a card's status changes.
- **Light theme** uses the sticker yellow for the primary key, the selected set and switches, like dark. `--best` is dark amber there for contrast.
- **Browser surfaces** are themed: text selection, caret, scrollbars, accent colour.
- **Layout.** Tablets (761 to 1100px): brand, puzzle and screens on one row, alg sets on the next. Wide screens: Settings in two columns, Appearance on the right.
  The scramble shows a copy mark on hover and focus.
- **Icons** regenerated in black and sticker yellow (`node tools/make_icons.js`).

Old design copies (`backup-before-redesign/` and the dated backup folders) were removed on 2026-11-13; only the current design is kept. The original build is still in git history before that commit.

## 2026-11-13: Skewb and Pyraminx (HCubist sheets)

New tabs: **Skewb** (sets NS and Sarah's Advanced, 137 cases each) and **Pyraminx** (L4E, 37 cases). Source: HCubist by Hitesh Kumar Bhuwalka.
- Engines: `src/skewb.js` (30 stickers; corners F R B L = top UFR UBR UBL UFL, lowercase f r b l = bottom; x y z turn the puzzle; Sarah's notation swaps y and z and adds the macros S and H) and `src/pyraminx.js` (36 stickers; capitals turn a vertex with its layers, lowercase the tip).
- Verified against the sheets' own pictures: every Skewb case (main and alt alg, both sheets) and every Pyraminx L4E main alg starts from exactly the state drawn in the PDF (sticker for sticker, up to one colour renaming per picture). The PDFs are not in the repo, so `tools/verify_hcubist.js` (in `npm test`) checks what can be checked without them: all algs of a case start from the same position, scrambles reach it, NS and SA agree by case name.
- Data: `tools/hcubist_extract.py <pdf folder>` -> `data/src/hcubist_rows.json`; `node tools/make_hcubist.js` -> `data/skewb_ns.json`, `skewb_sa.json`, `pyraminx_l4e.json` (id, group, algs[main, alt], cls). `cls` is the position the alg starts from, however the puzzle is held; an alg is accepted when it starts from its case's class.
- App: sets built on a simulator are one entry in `GEN` (top of `app.js`): data rows, engine, `start(alg)`, `scr(alg)`, `draw(state)`. Adding another is one `GEN` entry + a data file + `DATA_*` in `build.js` + a `PUZZLES` tab. Groups show as chips (<= 9 groups) or a select. Lists over 150 cases show 90 at a time.
- Scrambles keep the sheet's x y z turns (written the NS way), so you finish holding the puzzle like the picture. Diagrams: Skewb = two isometric views (corner U F R and the opposite corner), Pyraminx = the three faces round the top tip + the face opposite. Colours are fixed for now (not in Settings); the Skewb picture is always drawn with the solved first layer white (the bottom face of every case, colours read through the whole-puzzle rotation that makes it white).
- Tabs are made in JS (`PUZZLES`); on a phone only the selected tab shows its name.

## 2026-11-13: 2x2 (Best 2x2 Algs workbook)

New tab **2x2** with nine sets: PBL (9), CLL (40), EG-1 (40), EG-2 (40), LEG-1 (40), TCLL+ (43), TCLL- (43), LS (486: LS-1 to LS-9, filter by the group chips) and TEG2+ (43); 2,913 algs. Source: the "Best 2x2 Algs" spreadsheet (best2x2algs.com), credits in the footer (Chris Olson for many first LEG-1 and TCLL algs, Vilius Ribinskas created TEG2+).
- Engine `src/cube2.js` (24 stickers, R L U D F B turn the face clockwise, x y z). Reads `(...)2`, `R3`, curly and acute primes, `X/Y` alternatives (first one that reads).
- Data: `python3 tools/best2x2_extract.py Best_2x2_Algs.xlsx` -> `data/src/best2x2_cells.json`; `node tools/make_best2x2.js` -> `data/cube2_*.json` and `data/src/best2x2_report.txt`. In the workbook a section label in column A, then one case per column B to G and the algs of that case below it. Case names are "<section> <column number>" (the sheet only has pictures), e.g. "Sune 3", "LS-4 Pi-B 2"; PBL is "Base Bar / Top Diag". Diagrams are drawn from the alg (top layer from above with its side stickers, bottom layer from below).
- Checks: every alg reads and solves its own setup (`tools/verify_best2x2.js`, in `npm test`). For **PBL, CLL and EG-2** every alg of a case also starts from the same position (up to the hold and a turn of either layer), and a user alg is accepted only if it does too (`Cube2.fits`, hashes in `cls`). For **EG-1, LEG-1, TCLL+, TCLL-, TEG2+ and LS** the sheet shows one picture per case but lists algs for different first-layer positions, so the algs of one case do start from different positions; there only the notation is checked (no `cls`), and any readable alg is accepted.
- Left out: PBL Diag column B row 34 (`... F2/D R2`, starts from a different position than its column) and CLL T column B row 58 (`(U) R' F' R' U F U F'`, same reason); a stray alg typed into the label column of LS-6 (A181, "Spaceship 5").
- Page is ~735 KB; sets of over 150 cases (LS) draw 90 at a time.

## 2026-11-24: 3x3 (SpeedCubeDB export) and trigger marks everywhere

New tab **3x3** with eight sets: F2L (41 cases), Advanced F2L (54), OLL (57), PLL (21), COLL (40), WV (27), VLS (189) and ZBLL (472); 4,271 algs. Source: the user's selection from SpeedCubeDB, kept as
`data/src/speedcubedb_3x3_selected_algs.csv` (columns: set, subset_page, case, group, setup, standard_alg, orientation_or_slot, alg_rank, algorithm). Credit is in the footer.
- Engine `src/cube3.js` (54 stickers; U D R L F B, wide `r l u d f b` and `Rw`-style, M E S, x y z, `(...)3`, `R3`). Colours: U yellow, D white, F green, B blue, R red, L orange.
- **Rotations inside algs.** An alg that starts "y' x L2 ..." names other layers after the turn, so `flat(alg)` rewrites it without whole-cube turns. `start(alg)` = the position the alg solves (the cube held as at the start of the alg;
  when an alg shifts a slice or wide layer without turning it back, the end hold is the solved cube turned to match the centres, `heldLike`). `scramble(alg)` = the moves that make that position from a solved cube
  (with a turn of the whole cube first only in that rare case). No whole-cube turns appear in scrambles.
- **Position classes (`keyOf`, `classOf(set, state)`).** The CSV's `setup` makes the case's picture; `cls` is its class and every alg must start from the same class. What counts as the same case depends on the set:
  OLL = orientation of the last layer up to a top-layer turn; COLL = the four corners exactly (edges only oriented) up to top-layer turns before and after the alg; PLL and ZBLL = the whole last layer up to those turns;
  F2L = first two layers exactly except last-layer pieces (those are hidden), up to which slot it is; WV and VLS = the same, but last-layer pieces still show whether they are turned the right way.
  Last-layer pieces are found by colour (a piece with yellow on it), so no case list is needed. Different cases always get different classes (checked).
- **Advanced F2L has no `cls`.** Only about 1 in 4 of its algs starts from the same arrangement as the case's setup (the sheet lists algs for neighbouring arrangements of the pair under one name, like the 2x2 LS sets),
  so there only the notation and an intact cross (`crossSolved`) are checked, and its picture is drawn from the alg shown.
- Every alg in the other seven sets starts from its case's class. Data: `node tools/make_cube3.js` -> `data/cube3_*.json` (id, group, algs, setup, cls); `data/src/cube3_report.txt` lists anything left out (nothing at present).
  `node tools/verify_cube3.js` (in `npm test`): classes, distinct cases, cross, and scramble + alg = solved for all 4,271 algs.
- Groups on Cases: F2L, Advanced F2L, OLL, PLL, COLL use the sheet's groups; ZBLL uses the subset page (L, T, U, S, Pi, AS, H), VLS its seven edge subsets, WV one group.
  F2L algs are listed main orientation first, then the other three slots; Train picks one of a case's algs at random, so every slot comes up.
- Diagrams: `Diagram.cube3Diagram(view, {kind})` with `Cube3.view(set, state)` (grey = not part of the case). `top` = top layer from above with its ring of side stickers (OLL, PLL, COLL, ZBLL; OLL shows yellow or grey only, COLL hides where edges are);
  `iso` = U, F and R faces from the front right (F2L, Advanced F2L, WV, VLS). PLL has no arrows: the ring colours show the permutation.
- App: `c3(...)` helper and eight `GEN` entries in `app.js`, `DATA_C3*` in `build.js`, a `3x3` entry in `PUZZLES`. The tab row got tighter spacing under 380px so six tabs fit at 320px.

**Trigger marks now work on every puzzle that has them in its vocabulary** (before, `algText` skipped everything built on a simulator). Lists are `TRIGS` (Megaminx), `TRIGS_CUBE` (2x2 and 3x3: sune, antisune, sexy, reverse sexy, half sune,
sledge, hedgeslammer and their left-hand versions), `TRIGS_SK` (Skewb: sledgehammer R' L R L' and hedgeslammer L R' L' R, also Sarah's S and H) and `TRIGS_PX` (Pyraminx: sexy, reverse sexy). Parentheses in sheet algs are dropped when marks are on
(the marks replace them); an alg with a repeat count like `(R U)2` is shown as written. Searching for a trigger name works on all of them. Square-1 still marks each turn between slashes.

## 2026-11-24 (later): one colour scheme, 3x3 picture size
- `CUBE_SCHEME` in `src/diagram.js` is the colour scheme for 2x2, Skewb and Pyraminx (white bottom, yellow top, green front, blue back, red right, orange left). `CUBE2_COLORS`, `SKEWB_COLORS` and `PYRA_COLORS` are built from it, so changing a colour there changes every puzzle. Megaminx and Square-1 keep their own settings.
- 3x3 pictures in the case grid are 124 px high (`.tile .mat svg.cube3` in `index.template.html`), about the height of the 2x2 and Skewb pictures. The train screen and the answer card keep the larger size.

## 2026-11-24 (later still): PLL cut to 2 algs, pictures follow the setup's last turn
- (Superseded by the next entry: the PLL cut was undone, all 84 PLL algs are back in the data.)
- `Cube3.view` (`asHeld`) now draws a setup that ends with a turn of the whole cube (y, y') the way the sheet does: positions as they end up, colours read from the centres. Before, that turn was undone, so Ja came out a quarter turn off (the bar was in front instead of on the right). 378 of the 779 last-layer pictures (OLL, PLL, COLL, VLS, ZBLL) changed because of this. Classes and verification are unchanged: they never looked at it.

## 2026-11-24 (evening): "Show extra algs" switch, 3x3 colours
- All 4 algs per PLL case are back in `data/cube3_pll.json` (4271 3x3 algs). The case cards of 3x3 PLL show the top 2 unless the switch "Show extra algs" (cases screen, next to Sort) is on; the choice is `settings.extraAlgs`. `TOP_ONLY` / `TOP_N` in `app.js` say which sets are capped (only `c3pll`). Your own star alg is always among the shown ones, a list you edited yourself is shown whole, and Train's answer panel always shows every alg.
- 3x3 has its own colours, `CUBE3_SCHEME` in `src/diagram.js`: white #F4F5F7, yellow #FDE910, red #DD1E2A, orange #FF7A1A, blue #0E7AE5, green #1EC93B. 2x2, Skewb and Pyraminx keep `CUBE_SCHEME`.

## 2026-11-24 (evening, later): top 2 algs on every 2x2 and 3x3 set, one colour scheme
- "Show extra algs" now covers every 2x2 and 3x3 set, not only 3x3 PLL: `topOnly(p)` in `app.js` (puzzle `c2` or `c3`). Cards show the top 2 algs per case while it is off; one global setting, `settings.extraAlgs`. The switch only appears on sets where some case has more than 2 algs (`hasExtra`). Skewb, Pyraminx, Megaminx and Square-1 are not capped.
- `CUBE_SCHEME` (`src/diagram.js`) is again the one scheme for 2x2, 3x3, Skewb and Pyraminx, now with the colours the 3x3 got: white #F4F5F7, yellow #FDE910, red #DD1E2A, orange #FF7A1A, blue #0E7AE5, green #1EC93B. (`CUBE3_SCHEME` is gone.)

## 2026-11-26: one size for the train picture
- The case picture beside the scramble (`.casecard .mat svg` in `index.template.html`) is capped at 220 px high on desktop and 170 px on phones, for every puzzle. Megaminx, 3x3 and Square-1 were up to 340 px; 2x2, Skewb and Pyraminx were already about that size. The answer panel (`.reveal .mat`), the case grid and the editor preview keep their own sizes.

## 2026-11-26: Train and Cases polish (from a design review)
- Train: the last-solve strip (case, time, Show alg / Again soon / Delete) is joined to the bottom of the timer card (`.pad:has(+.last)`); "I forgot it" sits below it as a lighter outline button when using a mouse. The F hint is no longer repeated in the shortcut row. "N cases" in the bar is a link to Cases.
- Case picture has three modes, `settings.caseMode`: show (the case to solve), after (labelled "Last case": the case you just solved), hide. Switchable on Train (segmented control above the picture) and in Settings. The old `showCase: false` becomes `hide`.
- This session: shows the stats grid (0 / –) before the first solve; labels are brighter; each solve row is a button that opens that case's alg (`ui.peek` is now a case id, not true/false).
- Cases: card footers sit at the bottom of the card; the selection checkbox is one neutral style (group colour only on the top edge); Edit is a visible button with a pencil; the learned / learning / new legend filters the cards (`ui.stF`, with "Show every case" when nothing matches); capped 2x2/3x3 cards have a "+N more algs" pill that opens just that card (`ui.openAlgs`).
- Footer: one line (name, email, sources) and pinned to the bottom of short pages (body is a flex column, `#main` grows).
- Left out on purpose: moving set pills out of the top bar, a separate scramble header band, changing the Alt/Option shortcuts, and the accent colour.

## 2026-11-26: Settings is one page for the whole app
- Address `#settings` (old `#mm/pll/settings`-style links still open it). `body[data-screen="settings"]` hides the puzzle and set tabs; leaving Settings returns to the puzzle and set you were on.
- Every option shows regardless of the puzzle you came from: Megaminx arrows, Megaminx face colours and Square-1 colours are always listed.
- "Show the diagram in the answer" is one switch, `settings.answerDiagram` (taken from the old per-set `settings.showDiagram`: off if any set had it off). `showDiagram` is no longer read.
- Reset stats: pick one set (in tab order, `SETS_ORDER()`) or "Every set", then Reset. Own algs are kept.

## 2026-11-26: Cases – show the selected cases
- "N selected" sits at the right of the learned / learning / new legend and filters the grid to the cases selected for training (`ui.stF === 'Sel'`). Its count updates as you tick cards.
- Sort has "Selected first" (`ui.sort === 'sel'`): selected cases first, sheet order inside each half.

## 2026-11-26: 55 themes with one token schema
- Source: `data/src/themes.js` (id, name, group, page, card, accent, text, note; `mode`/`mono`/`hc` for specials). `node tools/make_themes.js` derives every token in OKLab/OKLCH, checks contrast and moves lightness until each rule passes, then writes `data/themes.json` and `data/src/theme_report.txt`. `tools/test.js` runs it and fails if any theme fails. 55 themes: 30 dark, 18 light, 7 special; 55/55 pass.
- Rules: text 7:1 on page and cards (floor 4.5); secondary and muted text 4.5; text on accent 4.5; idle / ready / best timer colours 4.5 on cards (ready 3 in the one-colour themes, which show timer states by brightness); text on the holding and ready fills 4.5; learned / learning / error words 4.5; strong border and focus ring 3; all six sticker colours 3 against the puzzle outline; the accent at least 0.1 (OKLab) away from the holding and ready colours (the timer colour turns, not the accent); no two themes alike.
- Tokens: --bg-base/-surface/-elevated/-hover/-inset, --border-subtle/-strong, --text-primary/-secondary/-muted, --accent/-soft/-fg, --focus-ring, --danger, --timer-idle/-holding(+-fg)/-ready(+-fg)/-running/-best, --status-learned/-learning/-new, --trigger-bg/-text, --puzzle-body/-outline/-ignored, plus --glow2/--glow3/--glow-a/--scrim. `applyTheme` also sets the older names the stylesheet uses (`LEGACY` in app.js: --bg, --panel, --pri-bg, --go ...), so the CSS did not need rewriting.
- Puzzles: the diagrams' outline and Megaminx body use `var(--puzzle-outline)` / `var(--puzzle-body)` and the 3x3 grey `var(--puzzle-ignored)`, via `style=` (SVG colour attributes do not take CSS variables). Outline and body are near-black in every theme; sticker colours are never themed.
- `settings.themeId` ('auto' = Recall Dark / Recall Light by device), `settings.favThemes`. Old `settings.palette` names map to the closest new theme (`OLD_PAL`). A script at the top of the page paints the cached theme (`at.theme.v2`) before anything shows. `src/palettes.js` is gone.
- Picker (Settings > Appearance): search, All / Dark / Light / Special / Favorites, cards in each theme's own colours with 4 swatches (page, card, accent, text), preview on hover with a mouse, star for favorites.
- Also: the last puzzle is saved (`at.puzzle.v1`) and sets opened from a link too, so leaving Settings after a reload goes back to where you were.

## 2026-12-08: cube colours were a mirror image
- 2x2, 3x3 and Skewb drew yellow top, green front, red right, which no real cube shows (yellow up and green in front puts orange on the right). Now yellow top, blue front, red right, orange left, green back, white bottom: a real cube, and the orientation SpeedCubeDB (VisualCube) pictures use. Change: F and B swapped in `CUBE2_COLORS` and `SKEWB_COLORS` (`src/diagram.js`). Colours only; algs, cases and checks are unchanged. Pyraminx untouched.
