# Research: sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-200x100-overlay.ref.ui

Source group: `group-010784-7f90f7d66de3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/reftests/box-shadow-spec-inset.ui`
Purpose: lays out a 2x3 matrix of fixed-size buttons with row/column style classes to exercise inset box-shadow rendering permutations; Key config: `GtkGrid` spacing and per-button classes (`column1/2`, `row1/2/3`); Dependencies/integration: relies on companion CSS selecting those classes; Risks/study: no visual oracle here, so correctness depends on external CSS and consistent class-to-case mapping.

### `sources/desktop/gtk/testsuite/reftests/box-shadow-spread.css`
Purpose: defines test vs reference styling for spread-only shadows; Key symbols: `.test { box-shadow: 0 0 0 10px red; }` and `.reference { border: solid 10px red; }`; Dependencies/integration: paired with `box-shadow-spread.ui` and `.ref.ui`; Risks/study: validates spread geometry equivalence to border thickness.

### `sources/desktop/gtk/testsuite/reftests/box-shadow-spread.ref.ui`
Purpose: reference scene using class `reference` on a centered button; Key config: undecorated 100x100 window, centered `GtkButton`; Dependencies/integration: consumes `box-shadow-spread.css`; Risks/study: assumes border and spread shadow produce identical pixels under reset defaults.

### `sources/desktop/gtk/testsuite/reftests/box-shadow-spread.ui`
Purpose: test scene for spread shadow behavior; Key config: same geometry as ref but class `test`; Dependencies/integration: compared against `.ref.ui` under same CSS; Risks/study: any theme leakage could mask spread-vs-border mismatch.

### `sources/desktop/gtk/testsuite/reftests/box-shadow-with-blend-mode.css`
Purpose: tests interaction of `box-shadow` with layered backgrounds and `background-blend-mode`; Key config: generic `button` uses two background layers (`chartreuse`,`tomato`) with `lighten, normal`; `#reference` reduces to single-layer equivalent; Dependencies/integration: used by `.ui`/`.ref.ui`; Risks/study: blend-mode implementation/order bugs are likely target.

### `sources/desktop/gtk/testsuite/reftests/box-shadow-with-blend-mode.ref.ui`
Purpose: reference button named `reference` to trigger simplified CSS path; Key config: undecorated window, single button with label; Dependencies/integration: uses `button#reference` selector; Risks/study: reference assumes simplification is mathematically equivalent.

### `sources/desktop/gtk/testsuite/reftests/box-shadow-with-blend-mode.ui`
Purpose: test button without `name`, so generic multi-layer blend path executes; Key config: same structure/label as ref; Dependencies/integration: visual diff against ref; Risks/study: catches compositor/paint-order regressions around shadows and blend modes.

### `sources/desktop/gtk/testsuite/reftests/boxlayout-invisible-child.ref.ui`
Purpose: reference for box layout ignoring invisible children; Key config: `GtkBox` with only “Hello” and “World”; Dependencies/integration: compared to test containing hidden middle child; Risks/study: spacing/size must match exactly if hidden child is excluded from measure/allocation.

### `sources/desktop/gtk/testsuite/reftests/boxlayout-invisible-child.ui`
Purpose: test that hidden child does not affect layout; Key config: middle label `visible=0`; Dependencies/integration: reftest pair with `.ref.ui`; Risks/study: regression would show extra gap or altered allocation.

### `sources/desktop/gtk/testsuite/reftests/button-wrapping.ref.ui`
Purpose: reference expected result of wrapped label text in multiple button-like widgets; Key config: labels contain explicit newline `Hello\nWorld` inside `GtkCheckButton`, active checkbutton, `GtkToggleButton`, `GtkButton`; Dependencies/integration: compared to `.ui` that uses `wrap=1`; Risks/study: validates wrap layout parity with explicit line breaks.

### `sources/desktop/gtk/testsuite/reftests/button-wrapping.ui`
Purpose: test automatic wrapping in button child labels; Key config: same containers, labels are `"Hello World"` plus `wrap=1`; Dependencies/integration: diffed against manual newline ref; Risks/study: catches wrap width negotiation issues in button internals.

### `sources/desktop/gtk/testsuite/reftests/center-center-100x100-picture-in-100x200-overlay.css`
Purpose: defines reference painting for centered 100x100 image in 100x200 area; Key config: reset/all unset, mintcream background, red `picture` bg, `#reference` draws centered lime 100x100; Dependencies/integration: used by overlay test/ref pair; Risks/study: checks centering and sizing semantics.

### `sources/desktop/gtk/testsuite/reftests/center-center-100x100-picture-in-100x200-overlay.ref.ui`
Purpose: reference window named `reference` for CSS-based expected output; Key config: 100x200 undecorated; Dependencies/integration: relies entirely on CSS background-image; Risks/study: pure CSS oracle for overlay path.

### `sources/desktop/gtk/testsuite/reftests/center-center-100x100-picture-in-100x200-overlay.ui`
Purpose: test `GtkOverlay` with centered `GtkPicture`; Key config: overlay child uses `paintable=green-100x100.png`, `content-fit=fill`, `can-shrink=1`, centered align, `measure=0`; Dependencies/integration: compared to CSS oracle; Risks/study: `measure=0` ensures overlay child doesn’t affect base sizing.

### `sources/desktop/gtk/testsuite/reftests/center-center-100x100-picture-in-100x200.css`
Purpose: same oracle styling for non-overlay variant; Key config identical to overlay CSS; Dependencies/integration: used with direct-picture test/ref; Risks/study: enables parity comparison between widget render and CSS simulation.

### `sources/desktop/gtk/testsuite/reftests/center-center-100x100-picture-in-100x200.ref.ui`
Purpose: reference window for direct-picture test; Key config: named `reference`, 100x200; Dependencies/integration: driven by CSS `#reference`; Risks/study: isolates expected final pixels independent of picture widget code.

### `sources/desktop/gtk/testsuite/reftests/center-center-100x100-picture-in-100x200.ui`
Purpose: test direct `GtkPicture` centering in 100x200 window; Key config: default window size, centered picture, `can-shrink=1`; Dependencies/integration: compared to CSS reference; Risks/study: catches allocation/centering differences vs overlay path.

### `sources/desktop/gtk/testsuite/reftests/center-center-100x100-picture-in-200x100-overlay.css`
Purpose: oracle CSS for 100x100 centered in 200x100 (wide) viewport; Key config: background-size `100px 100px`; Dependencies/integration: overlay wide-case pair; Risks/study: verifies horizontal centering under letterboxing-like conditions.

### `sources/desktop/gtk/testsuite/reftests/center-center-100x100-picture-in-200x100-overlay.ref.ui`
Purpose: wide-window CSS oracle host; Key config: 200x100 named `reference`; Dependencies/integration: paired with overlay UI; Risks/study: expected image fully visible with side margins.

### `sources/desktop/gtk/testsuite/reftests/center-center-100x100-picture-in-200x100-overlay.ui`
Purpose: overlay test for wide container; Key config: centered `green-100x100.png`, `measure=0`; Dependencies/integration: compared to ref; Risks/study: validates overlay alignment in non-square allocation.

### `sources/desktop/gtk/testsuite/reftests/center-center-100x100-picture-in-200x100.css`
Purpose: oracle CSS for direct-picture wide case; Key config unchanged from overlay CSS; Dependencies/integration: direct variant pair; Risks/study: confirms direct and overlay code paths agree.

### `sources/desktop/gtk/testsuite/reftests/center-center-100x100-picture-in-200x100.ref.ui`
Purpose: direct variant reference host; Key config: 200x100 named `reference`; Dependencies/integration: CSS-driven expected image; Risks/study: baseline for direct `GtkPicture`.

### `sources/desktop/gtk/testsuite/reftests/center-center-100x100-picture-in-200x100.ui`
Purpose: direct picture test in wide window; Key config: centered 100x100 paintable; Dependencies/integration: compared with ref; Risks/study: detects wrong intrinsic size or alignment handling.

### `sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-100x200-overlay.css`
Purpose: oracle for 150x150 image centered in 100x200, but reference uses `background-size:100x100`; Key config indicates expected clipped/contained result chosen by test author; Dependencies/integration: overlay portrait case; Risks/study: this mismatch highlights intended behavior around `content-fit=fill` + shrink.

### `sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-100x200-overlay.ref.ui`
Purpose: portrait reference host; Key config: 100x200, name `reference`; Dependencies/integration: CSS oracle-driven; Risks/study: result semantics depend on how `GtkPicture` scales source vs requested area.

### `sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-100x200-overlay.ui`
Purpose: overlay test with `green-150x150.png`; Key config: centered, `can-shrink=1`, `measure=0`; Dependencies/integration: compared to portrait ref; Risks/study: scaling/clipping path is key regression surface.

### `sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-100x200.css`
Purpose: direct variant oracle, same style as overlay; Key config includes 100x100 reference size; Dependencies/integration: paired with direct UI/ref; Risks/study: ensures consistency between overlay and direct picture behavior.

### `sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-100x200.ref.ui`
Purpose: direct portrait reference host; Key config: 100x200 named `reference`; Dependencies/integration: CSS-only expected render; Risks/study: oracle intentionally decoupled from widget logic.

### `sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-100x200.ui`
Purpose: direct `GtkPicture` portrait test using 150x150 image; Key config: centered, shrink allowed; Dependencies/integration: compared with ref; Risks/study: catches fit-mode interpretation issues.

### `sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-200x100-overlay.css`
Purpose: wide overlay oracle with explicit `background-size:150x150`; Key config tests oversized square centered in short viewport; Dependencies/integration: overlay wide case; Risks/study: expects vertical clipping with centered anchor.

### `sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-200x100-overlay.ref.ui`
Purpose: wide reference host for 150x150 case; Key config: 200x100 named `reference`; Dependencies/integration: CSS oracle; Risks/study: verifies clipping symmetry.

### `sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-200x100-overlay.ui`
Purpose: overlay test with 150x150 image in 200x100 window; Key config: centered overlay child, `measure=0`; Dependencies/integration: compared to ref; Risks/study: checks overlay + fit behavior under overflow.

### `sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-200x100.css`
Purpose: direct variant oracle for same geometry; Key config: 150x150 centered; Dependencies/integration: direct picture pair; Risks/study: parity target for non-overlay code path.

### `sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-200x100.ref.ui`
Purpose: direct wide reference host; Key config: 200x100 `reference`; Dependencies/integration: CSS expected; Risks/study: stable baseline.

### `sources/desktop/gtk/testsuite/reftests/center-center-150x150-picture-in-200x100.ui`
Purpose: direct picture wide test with 150x150 asset; Key config: centered `GtkPicture`; Dependencies/integration: diff against ref; Risks/study: catches inconsistent scaling between widget and CSS oracle assumptions.

### `sources/desktop/gtk/testsuite/reftests/center-center-200x200-picture-in-100x200-overlay.css`
Purpose: overlay portrait oracle for 200x200 asset, reference size 100x100; Key config implies expected downscaled centered result; Dependencies/integration: overlay pair; Risks/study: validates max-shrink pipeline.

### `sources/desktop/gtk/testsuite/reftests/center-center-200x200-picture-in-100x200-overlay.ref.ui`
Purpose: portrait reference container; Key config: 100x200 named `reference`; Dependencies/integration: CSS expected; Risks/study: image should remain centered under heavy downscaling.

### `sources/desktop/gtk/testsuite/reftests/center-center-200x200-picture-in-100x200-overlay.ui`
Purpose: overlay test with 200x200 source; Key config: `content-fit=fill`, `can-shrink=1`, centered, `measure=0`; Dependencies/integration: compared with ref; Risks/study: detects oversize handling bugs.

### `sources/desktop/gtk/testsuite/reftests/center-center-200x200-picture-in-100x200.css`
Purpose: direct variant oracle for previous case; Key config unchanged; Dependencies/integration: direct pair; Risks/study: ensures overlay/direct equivalence.

### `sources/desktop/gtk/testsuite/reftests/center-center-200x200-picture-in-100x200.ref.ui`
Purpose: direct reference host; Key config: named 100x200 window; Dependencies/integration: CSS-driven; Risks/study: baseline for direct rendering.

### `sources/desktop/gtk/testsuite/reftests/center-center-200x200-picture-in-100x200.ui`
Purpose: direct test with 200x200 paintable in portrait window; Key config centered picture; Dependencies/integration: compared to ref; Risks/study: checks intrinsic-size negotiation and shrink behavior.

### `sources/desktop/gtk/testsuite/reftests/center-center-200x200-picture-in-200x100-overlay.css`
Purpose: overlay wide oracle for 200x200 centered/clipped case; Key config `background-size:200x200`; Dependencies/integration: overlay wide pair; Risks/study: verifies clipping and centering.

### `sources/desktop/gtk/testsuite/reftests/center-center-200x200-picture-in-200x100-overlay.ref.ui`
Purpose: wide reference host; Key config: 200x100 `reference`; Dependencies/integration: CSS expected output; Risks/study: should show central band of larger square.

### `sources/desktop/gtk/testsuite/reftests/center-center-200x200-picture-in-200x100-overlay.ui`
Purpose: overlay test with 200x200 asset; Key config centered child with no measurement participation; Dependencies/integration: reftest pair; Risks/study: overlay constraints vs content-fit are exercised.

### `sources/desktop/gtk/testsuite/reftests/center-center-200x200-picture-in-200x100.css`
Purpose: direct variant oracle for same geometry; Key config: 200x200 centered lime background; Dependencies/integration: direct pair; Risks/study: parity check.

### `sources/desktop/gtk/testsuite/reftests/center-center-200x200-picture-in-200x100.ref.ui`
Purpose: direct reference host for 200x100 case; Key config: named window; Dependencies/integration: CSS-driven expectation; Risks/study: stable color/placement oracle.

### `sources/desktop/gtk/testsuite/reftests/center-center-200x200-picture-in-200x100.ui`
Purpose: direct `GtkPicture` test for oversized square source; Key config: centered, shrink enabled; Dependencies/integration: compared to ref; Risks/study: clipping origin bugs become visible.

### `sources/desktop/gtk/testsuite/reftests/center-center-20x20-picture-in-100x200-overlay.css`
Purpose: overlay portrait oracle for small source 20x20; Key config `background-size:20x20`; Dependencies/integration: overlay pair; Risks/study: verifies no unintended scaling up.

### `sources/desktop/gtk/testsuite/reftests/center-center-20x20-picture-in-100x200-overlay.ref.ui`
Purpose: reference host for small-source portrait case; Key config 100x200 named `reference`; Dependencies/integration: CSS expected output; Risks/study: tiny centered square should be exact.

### `sources/desktop/gtk/testsuite/reftests/center-center-20x20-picture-in-100x200-overlay.ui`
Purpose: overlay test with `green-20x20.png`; Key config centered overlay picture; Dependencies/integration: compared to ref; Risks/study: catches pixel-snapping/scale-factor anomalies.

### `sources/desktop/gtk/testsuite/reftests/center-center-20x20-picture-in-100x200.css`
Purpose: direct variant oracle for small-source portrait case; Key config same as overlay CSS; Dependencies/integration: direct pair; Risks/study: ensures consistent centering across containers.

### `sources/desktop/gtk/testsuite/reftests/center-center-20x20-picture-in-100x200.ref.ui`
Purpose: direct reference host; Key config 100x200 `reference`; Dependencies/integration: CSS-only rendering; Risks/study: baseline for direct `GtkPicture`.

### `sources/desktop/gtk/testsuite/reftests/center-center-20x20-picture-in-100x200.ui`
Purpose: direct small-image portrait test; Key config centered `GtkPicture`; Dependencies/integration: compared to ref; Risks/study: upscaling should not occur with `content-fit=fill` + intrinsic size constraints in this setup.

### `sources/desktop/gtk/testsuite/reftests/center-center-20x20-picture-in-200x100-overlay.css`
Purpose: overlay wide oracle for 20x20 source; Key config centered 20x20 lime patch; Dependencies/integration: overlay wide pair; Risks/study: tests centering in wide layout.

### `sources/desktop/gtk/testsuite/reftests/center-center-20x20-picture-in-200x100-overlay.ref.ui`
Purpose: wide reference host; Key config 200x100 named `reference`; Dependencies/integration: CSS expected scene; Risks/study: tiny object placement precision.

### `sources/desktop/gtk/testsuite/reftests/center-center-20x20-picture-in-200x100-overlay.ui`
Purpose: overlay test using 20x20 paintable in wide window; Key config centered + `measure=0`; Dependencies/integration: compared to ref; Risks/study: rounding and alignment across scale factors.

### `sources/desktop/gtk/testsuite/reftests/center-center-20x20-picture-in-200x100.css`
Purpose: direct variant oracle; Key config identical expected patch; Dependencies/integration: direct pair; Risks/study: parity across code paths.

### `sources/desktop/gtk/testsuite/reftests/center-center-20x20-picture-in-200x100.ref.ui`
Purpose: direct reference host wide case; Key config 200x100 named window; Dependencies/integration: CSS-driven; Risks/study: stable comparator.

### `sources/desktop/gtk/testsuite/reftests/center-center-20x20-picture-in-200x100.ui`
Purpose: direct small-image wide test; Key config centered `GtkPicture`; Dependencies/integration: compared to ref; Risks/study: verifies no unintended expansion.

### `sources/desktop/gtk/testsuite/reftests/center-center-300x300-picture-in-100x200-overlay.css`
Purpose: overlay portrait oracle for very large source, reference size 100x100; Key config indicates expected strong downscale/clip behavior; Dependencies/integration: overlay pair; Risks/study: stress-test large-to-small sampling path.

### `sources/desktop/gtk/testsuite/reftests/center-center-300x300-picture-in-100x200-overlay.ref.ui`
Purpose: portrait reference host (300 source case); Key config 100x200 named `reference`; Dependencies/integration: CSS expected output; Risks/study: sampling quality differences can produce fuzz.

### `sources/desktop/gtk/testsuite/reftests/center-center-300x300-picture-in-100x200-overlay.ui`
Purpose: overlay test with `green-300x300.png`; Key config centered, shrink allowed, non-measuring overlay child; Dependencies/integration: compared to ref; Risks/study: catches scaling pipeline regressions.

### `sources/desktop/gtk/testsuite/reftests/center-center-300x300-picture-in-100x200.css`
Purpose: direct variant oracle for previous case; Key config same reference dimensions; Dependencies/integration: direct pair; Risks/study: ensures widget/canvas behavior match oracle.

### `sources/desktop/gtk/testsuite/reftests/center-center-300x300-picture-in-100x200.ref.ui`
Purpose: direct reference host portrait case; Key config named 100x200 window; Dependencies/integration: CSS expected rendering; Risks/study: baseline for direct picture path.

### `sources/desktop/gtk/testsuite/reftests/center-center-300x300-picture-in-100x200.ui`
Purpose: direct test with 300x300 paintable in 100x200 window; Key config centered `GtkPicture`; Dependencies/integration: compared with ref; Risks/study: downscale quality/clip origin.

### `sources/desktop/gtk/testsuite/reftests/center-center-300x300-picture-in-200x100-overlay.css`
Purpose: overlay wide oracle for huge source; Key config `background-size:300x300`; Dependencies/integration: overlay wide pair; Risks/study: validates centered crop in wide short viewport.

### `sources/desktop/gtk/testsuite/reftests/center-center-300x300-picture-in-200x100-overlay.ref.ui`
Purpose: wide reference host for 300x300 case; Key config: 200x100 named `reference`; Dependencies/integration: CSS expected; Risks/study: crop symmetry baseline.

### `sources/desktop/gtk/testsuite/reftests/center-center-300x300-picture-in-200x100-overlay.ui`
Purpose: overlay test for large image in wide window; Key config: centered overlay child, `measure=0`; Dependencies/integration: diff against ref; Risks/study: catches transform/scissor issues.

### `sources/desktop/gtk/testsuite/reftests/center-center-300x300-picture-in-200x100.css`
Purpose: direct variant oracle with same expected crop; Key config 300x300 centered; Dependencies/integration: direct pair; Risks/study: parity with overlay.

### `sources/desktop/gtk/testsuite/reftests/center-center-300x300-picture-in-200x100.ref.ui`
Purpose: direct reference host wide case; Key config 200x100 named window; Dependencies/integration: CSS-defined oracle; Risks/study: static comparator.

### `sources/desktop/gtk/testsuite/reftests/center-center-300x300-picture-in-200x100.ui`
Purpose: direct `GtkPicture` wide test with very large source; Key config centered/shrink; Dependencies/integration: compared with ref; Risks/study: potential interpolation differences.

### `sources/desktop/gtk/testsuite/reftests/centerlayout-invisible-child.css`
Purpose: adds `border-spacing:10px` to `box` nodes to make layout differences visible; Key config: single rule; Dependencies/integration: affects centerbox invisible-child tests; Risks/study: selector `box` may hit multiple widget types named “box”.

### `sources/desktop/gtk/testsuite/reftests/centerlayout-invisible-child.ref.ui`
Purpose: reference for `GtkCenterBox` excluding hidden center child; Key config has start/end labels only; Dependencies/integration: compared to test with invisible center child; Risks/study: ensures invisible center slot doesn’t reserve space.

### `sources/desktop/gtk/testsuite/reftests/centerlayout-invisible-child.ui`
Purpose: test `GtkCenterBox` with hidden `type=center` child; Key config `visible=0` on middle label; Dependencies/integration: reftest against ref; Risks/study: center slot handling bug would shift start/end positions.

### `sources/desktop/gtk/testsuite/reftests/centerlayout-minsize.css`
Purpose: same spacing helper for minsize center layout case; Key config: `box { border-spacing: 10px; }`; Dependencies/integration: works with `centerlayout-minsize*`; Risks/study: visual spacing amplifies min-size differences.

### `sources/desktop/gtk/testsuite/reftests/centerlayout-minsize.ref.ui`
Purpose: reference uses plain `GtkBox` with three labels; Key config no constrained default width; Dependencies/integration: compared to `GtkCenterBox` test at tiny window width; Risks/study: checks minimum-size fallback behavior.

### `sources/desktop/gtk/testsuite/reftests/centerlayout-minsize.ui`
Purpose: tests `GtkCenterBox` behavior when toplevel default width is too small (`20`); Key config start/center/end children all visible; Dependencies/integration: compared to box reference; Risks/study: catches incorrect collapse/overlap policies under constrained width.

### `sources/desktop/gtk/testsuite/reftests/color-transition.css`
Purpose: tests animation/color compositing edge case; Key config `@keyframes foo`, window bg `#7F0080`, outer box red, inner box transparent + `animation: foo 100s steps(2)`; Dependencies/integration: test UI nested boxes vs empty window ref; Risks/study: intended to land on exact purple equivalent if transition sampling is correct.

### `sources/desktop/gtk/testsuite/reftests/color-transition.ref.ui`
Purpose: reference plain undecorated window; Key config no children; Dependencies/integration: relies on CSS window background only; Risks/study: if test anim path computes wrong frame, color mismatch appears.

### `sources/desktop/gtk/testsuite/reftests/color-transition.ui`
Purpose: nested boxes scene to trigger animated background transition behavior; Key config inner `GtkBox` expands fully; Dependencies/integration: compared to plain window ref; Risks/study: timing-sensitive; reftest harness frame inhibition likely required elsewhere.

### `sources/desktop/gtk/testsuite/reftests/cross-fade-syntax.css`
Purpose: broad parser/renderer conformance suite for `cross-fade(...)` syntax variants and weight normalization; Key config IDs `test1..test13` vs `ref1..ref13` expected solid colors; Dependencies/integration: applied to large 10x10 grid pair UIs; Risks/study: detects both parse acceptance and numeric blending correctness.

### `sources/desktop/gtk/testsuite/reftests/cross-fade-syntax.ref.ui`
Purpose: reference grid with boxes `ref1..ref100` (only first subset styled explicitly); Key config 10x10 10px cells; Dependencies/integration: CSS applies expected colors to referenced IDs; Risks/study: many unused refs ensure parser stability with extra nodes.

### `sources/desktop/gtk/testsuite/reftests/cross-fade-syntax.ui`
Purpose: test grid mirroring reference shape but IDs `test1..test100`; Key config same geometry for pixel-aligned comparison; Dependencies/integration: same CSS file drives both test and reference branches; Risks/study: unmatched IDs beyond `test13` default similarly in both files.

### `sources/desktop/gtk/testsuite/reftests/css-currentcolor-alpha.css`
Purpose: verifies `color(from currentColor ... / 0)` alpha extraction to transparent; Key config `window { color: ... /0; border:1px solid rebeccapurple }`, `#reference { color: transparent; }`; Dependencies/integration: paired UIs differ by window name; Risks/study: tests modern CSS color function support.

### `sources/desktop/gtk/testsuite/reftests/css-currentcolor-alpha.ref.ui`
Purpose: reference window named `reference`; Key config undecorated, placeholder child; Dependencies/integration: triggers `#reference` rule; Risks/study: ensures computed color matches explicit transparent.

### `sources/desktop/gtk/testsuite/reftests/css-currentcolor-alpha.ui`
Purpose: test window without `name`; Key config same structure as ref; Dependencies/integration: uses `currentColor` conversion rule; Risks/study: parser or color-space math regressions surface as border/text differences.

### `sources/desktop/gtk/testsuite/reftests/css-em-label-size.css`
Purpose: validates unit conversion and `em/ex` sizing against controlled DPI; Key config `-gtk-dpi:96`, base `font-size:12px`, class rules for `px/pt/in/cm/mm/em/ex`, red second label in each test row at `1em`; Dependencies/integration: with `.ui` and hand-crafted pango-fontdesc `.ref.ui`; Risks/study: sensitive to DPI and font metrics for `ex`.

### `sources/desktop/gtk/testsuite/reftests/css-em-label-size.ref.ui`
Purpose: explicit-reference fonts via Pango `font-desc` attributes and red foreground on second labels; Key config expected pixel sizes: 12,16,24,24,24,18,15; Dependencies/integration: compared against CSS-unit-based test UI; Risks/study: malformed `width-request`/`height-request` values include `>` text (likely intentional parser tolerance test).

### `sources/desktop/gtk/testsuite/reftests/css-em-label-size.ui`
Purpose: test UI assigns class-based font sizes to row boxes (`px`, `pt`, ...); Key config window class `test` activates `.test label:last-child` red 1em logic; Dependencies/integration: compared to explicit reference; Risks/study: checks both absolute unit conversion and inheritance to child labels.

### `sources/desktop/gtk/testsuite/reftests/css-image-aspect-ratio.css`
Purpose: tests icon-theme image aspect handling when used as background; Key config window background image `-gtk-icontheme("edit-delete")`, no-repeat, reference sets `background-size:24px 24px`; Dependencies/integration: test vs named ref window; Risks/study: icon intrinsic size/aspect behavior is backend/theme-dependent.

### `sources/desktop/gtk/testsuite/reftests/css-image-aspect-ratio.ref.ui`
Purpose: reference host with name `reference`; Key config window 48x24; Dependencies/integration: receives forced 24x24 background-size rule; Risks/study: expected output likely one unscaled icon occupying square region.

### `sources/desktop/gtk/testsuite/reftests/css-image-aspect-ratio.ui`
Purpose: test host without name, relying on natural background-image sizing; Key config same 48x24 window; Dependencies/integration: compared to forced-size reference; Risks/study: ensures default sizing matches explicit expected dimensions.

### `sources/desktop/gtk/testsuite/reftests/css-image-broken-url.css`
Purpose: parser robustness test for invalid data URL; Key config `background-image: url('data::::');`; Dependencies/integration: applied to named test window; Risks/study: should fail gracefully with no paint/crash.

### `sources/desktop/gtk/testsuite/reftests/css-image-broken-url.ref.ui`
Purpose: blank reference when invalid URL should produce no background; Key config 10x10 undecorated window; Dependencies/integration: compared to named test window; Risks/study: crash/garbage paint indicates parse error handling bug.

### `sources/desktop/gtk/testsuite/reftests/css-image-broken-url.ui`
Purpose: test window named `test` to activate broken URL rule; Key config identical geometry to ref; Dependencies/integration: only style difference is attempted invalid image load; Risks/study: early parse failure path is explicitly targeted.

### `sources/desktop/gtk/testsuite/reftests/css-image-color-aspect-ratio.css`
Purpose: ensures color image layer with no-repeat fills expected region and can match plain color; Key config window has blue bg + red image layer `image(red)` no-repeat, `#reference { background:red; }`; Dependencies/integration: test vs ref windows; Risks/study: detects aspect/size defaults for color-image paint source.

### `sources/desktop/gtk/testsuite/reftests/css-image-color-aspect-ratio.ref.ui`
Purpose: reference window named `reference` using pure red background rule; Key config 20x10; Dependencies/integration: compared against layered-image test; Risks/study: confirms color-image default coverage equals full fill in this case.

### `sources/desktop/gtk/testsuite/reftests/css-image-color-aspect-ratio.ui`
Purpose: test window without name applying layered background rule; Key config same 20x10; Dependencies/integration: diffed vs ref; Risks/study: fallback to blue would indicate wrong image sizing/compositing.

### `sources/desktop/gtk/testsuite/reftests/css-match-class.css`
Purpose: selector matching test for classes and conjunction specificity; Key config `.window` lime baseline, `.notwindow` red, `.window.notwindow` blue; Dependencies/integration: UI gives class `window`; Risks/study: expected lime verifies only matching class participates.

### `sources/desktop/gtk/testsuite/reftests/css-match-class.ref.ui`
Purpose: visual reference via embedded green image; Key config undecorated window with `green-20x20.png`; Dependencies/integration: compared with styled test window; Risks/study: avoids theme leakage by using concrete pixel asset.

### `sources/desktop/gtk/testsuite/reftests/css-match-class.ui`
Purpose: test window with class `window` and name `window`; Key config 20x20 undecorated; Dependencies/integration: should render lime like reference picture; Risks/study: class-vs-name ambiguity intentionally present.

### `sources/desktop/gtk/testsuite/reftests/css-match-descendant-later.css`
Purpose: tests cascading order with descendant selectors of varying specificity; Key config `box` blue, `grid box` red, `window > grid box` blue; Dependencies/integration: nested grid scene exercises final selector; Risks/study: verifies later more-specific rule wins.

### `sources/desktop/gtk/testsuite/reftests/css-match-descendant-later.ref.ui`
Purpose: reference simple blue `GtkBox`; Key config 10x10 box directly in window; Dependencies/integration: compared to nested-grid test; Risks/study: any red result indicates wrong selector resolution.

### `sources/desktop/gtk/testsuite/reftests/css-match-descendant-later.ui`
Purpose: test deep hierarchy (`window > grid > grid > box`) for selector precedence; Key config 10x10 box buried under two grids; Dependencies/integration: CSS should resolve to blue via last rule; Risks/study: descendant combinator handling bugs targeted.

### `sources/desktop/gtk/testsuite/reftests/css-match-exact.css`
Purpose: type selector exactness test under global default; Key config `*` lime then `grid` red; Dependencies/integration: UI has window->grid->box, ref has window only; Risks/study: expected equivalence implies grid not visible/covered or exact matching behavior around drawing nodes.

### `sources/desktop/gtk/testsuite/reftests/css-match-exact.ref.ui`
Purpose: minimal lime reference (window only); Key config 10x10 undecorated; Dependencies/integration: compared against grid-containing test; Risks/study: ensures extra containers don’t alter final output unexpectedly.

### `sources/desktop/gtk/testsuite/reftests/css-match-exact.ui`
Purpose: test with explicit `GtkGrid` and child `GtkBox`; Key config 10x10 nested structure; Dependencies/integration: styled by match-exact CSS; Risks/study: checks whether grid rule affects paint in this arrangement.

### `sources/desktop/gtk/testsuite/reftests/css-match-import-import.css`
Purpose: second-level imported stylesheet; Key config `label { color: blue; }` and `#reference { color: purple; }`; Dependencies/integration: imported by `css-match-import.css`; Risks/study: validates import chain ordering and ID override.

### `sources/desktop/gtk/testsuite/reftests/css-match-import.css`
Purpose: first-level stylesheet importing second-level and overriding label color to purple; Key config `@import`, `label { color: purple; }`; Dependencies/integration: drives import precedence test UI/ref; Risks/study: ensures later local rules override imported ones.

### `sources/desktop/gtk/testsuite/reftests/css-match-import.ref.ui`
Purpose: reference label explicitly named `purple`; Key config window+label text “Purple”; Dependencies/integration: `#reference`/`label` rules should both end purple; Risks/study: confirms import stack consistency.

### `sources/desktop/gtk/testsuite/reftests/css-match-import.ui`
Purpose: test label without name; Key config same text/layout as ref; Dependencies/integration: color should still be purple via overriding `label` rule; Risks/study: if blue appears, import precedence broke.

### `sources/desktop/gtk/testsuite/reftests/css-match-inherit-different-state.css`
Purpose: tests `inherit` across differing widget states (`:disabled` child vs enabled parent); Key config universal + `#reference` lime, `:disabled` red, `label:disabled { color: inherit; }`; Dependencies/integration: disabled label inside button; Risks/study: ensures inherit pulls from parent computed value, not disabled fallback.

### `sources/desktop/gtk/testsuite/reftests/css-match-inherit-different-state.ref.ui`
Purpose: reference with disabled label named `reference` forcing lime; Key config label text “I should be green”; Dependencies/integration: compared to unnamed test label using inherit; Risks/study: verifies state-aware inheritance algorithm.

### `sources/desktop/gtk/testsuite/reftests/css-match-inherit-different-state.ui`
Purpose: test disabled label inherits color while no explicit name selector; Key config same structure as ref minus name; Dependencies/integration: should still render green like ref; Risks/study: disabled pseudo-class precedence can regress easily.

### `sources/desktop/gtk/testsuite/reftests/css-match-inherit.css`
Purpose: baseline inheritance test with universal `color: inherit`; Key config button red, `.testinherit *` red; Dependencies/integration: ref adds class, test relies on natural inheritance; Risks/study: checks inherit default behavior in GTK CSS engine.

### `sources/desktop/gtk/testsuite/reftests/css-match-inherit.ref.ui`
Purpose: reference button with class `testinherit`; Key config named `reference`, text button; Dependencies/integration: class rule forces child color red; Risks/study: expected equals test via implicit inheritance from button red.

### `sources/desktop/gtk/testsuite/reftests/css-match-inherit.ui`
Purpose: test button without class but same name/text; Key config `#reference` still selects button identity; Dependencies/integration: compared to class-forced ref; Risks/study: confirms `* { color: inherit }` does not break default inheritance chain.

### `sources/desktop/gtk/testsuite/reftests/css-match-name.css`
Purpose: ID selector matching and conjunction behavior; Key config `#window` lime, `#nowindow` red, `#window#nowindow` blue; Dependencies/integration: UI name is `window`; Risks/study: ensures strict ID matching.

### `sources/desktop/gtk/testsuite/reftests/css-match-name.ref.ui`
Purpose: green-picture oracle for expected lime window; Key config undecorated window + `green-20x20.png`; Dependencies/integration: compared to CSS-styled name test; Risks/study: image avoids font/theme side effects.

### `sources/desktop/gtk/testsuite/reftests/css-match-name.ui`
Purpose: test window with `name=window` and class `window`; Key config 20x20 undecorated; Dependencies/integration: should match `#window`; Risks/study: ID-vs-class selector separation validated.

### `sources/desktop/gtk/testsuite/reftests/css-match-siblings.css`
Purpose: exercises complex sibling combinators (`+`, `~`) and specificity fallback IDs; Key config multiple combinator rules plus IDs `red/lime/blue/purple`; Dependencies/integration: vertical label list UI/ref; Risks/study: parser/matcher edge cases in generalized sibling logic.

### `sources/desktop/gtk/testsuite/reftests/css-match-siblings.ref.ui`
Purpose: reference explicitly names target labels (`red`, `green`, `blue`, `purple`); Key config same text list as test; Dependencies/integration: ID fallback rules force expected colors; Risks/study: serves as oracle independent of combinator matching.

### `sources/desktop/gtk/testsuite/reftests/css-match-siblings.ui`
Purpose: test list without names, relying only on sibling combinator selectors; Key config 5 sequential labels; Dependencies/integration: should match ref-colored outcome; Risks/study: ordering-sensitive regression detector.

### `sources/desktop/gtk/testsuite/reftests/css-match-type.css`
Purpose: type selector matching sanity check; Key config `window` lime and non-existent `Notwindow` red; Dependencies/integration: window test/ref pair; Risks/study: confirms unknown type selectors don’t match.

### `sources/desktop/gtk/testsuite/reftests/css-match-type.ref.ui`
Purpose: green-picture reference for lime window result; Key config undecorated window with green asset; Dependencies/integration: compared to styled test window; Risks/study: strict type matching baseline.

### `sources/desktop/gtk/testsuite/reftests/css-match-type.ui`
Purpose: test window with both name/class `window`; Key config 20x20 undecorated; Dependencies/integration: only `window` type selector should matter; Risks/study: catches accidental case-insensitive or class/id confusion.

### `sources/desktop/gtk/testsuite/reftests/css-multi-state.css`
Purpose: multi-state selector precedence test (`:checked` and `:disabled`); Key config `button.toggle:checked, #reference:disabled { lime }` then later `button.toggle:checked, #reference:checked { blue }`; Dependencies/integration: disabled+checked toggle in UI/ref; Risks/study: later rule should win for checked path (blue).

### `sources/desktop/gtk/testsuite/reftests/css-multi-state.ref.ui`
Purpose: reference button named `reference`, active and insensitive; Key config label child text “insensitive”; Dependencies/integration: ID-based rules determine final color; Risks/study: establishes expected precedence outcome.

### `sources/desktop/gtk/testsuite/reftests/css-multi-state.ui`
Purpose: test same state but without name selector; Key config active insensitive `GtkToggleButton`; Dependencies/integration: relies on `button.toggle:checked` branch; Risks/study: ensures class/state selector resolves same as ID-based reference.

### `sources/desktop/gtk/testsuite/reftests/css-radial-gradient-colorstop-crash.css`
Purpose: crash regression test for pathological radial-gradient stop ordering; Key config `radial-gradient(circle, red 100%, blue 0%, red 100%)`; Dependencies/integration: test window named `test`; Risks/study: expected to avoid crash and likely fallback/resolve deterministically.

### `sources/desktop/gtk/testsuite/reftests/css-radial-gradient-colorstop-crash.ref.ui`
Purpose: plain red reference (via global window style) with same geometry; Key config 10x10 undecorated; Dependencies/integration: compared to gradient test output; Risks/study: if gradient path fails, red fallback still matches.

### `sources/desktop/gtk/testsuite/reftests/css-radial-gradient-colorstop-crash.ui`
Purpose: test window activates problematic gradient by `name=test`; Key config 10x10 undecorated; Dependencies/integration: reftest against plain red; Risks/study: primary goal is stability, secondary is output equivalence.

### `sources/desktop/gtk/testsuite/reftests/css-rem-label-size.css`
Purpose: validates `rem` resolution against root font size; Key config `.ref { font-size:2em; }`, `.test label { font-size:2rem; }`, global color tomato; Dependencies/integration: ref uses window class `ref`, test uses class `test`; Risks/study: catches incorrect rem anchoring to parent instead of root.

### `sources/desktop/gtk/testsuite/reftests/css-rem-label-size.ref.ui`
Purpose: reference label inherits 2em via window class `ref`; Key config one “███” label; Dependencies/integration: compared to test with 2rem on label; Risks/study: expected equal if root and parent font size defaults align as intended.

### `sources/desktop/gtk/testsuite/reftests/css-rem-label-size.ui`
Purpose: test label explicitly sized `2rem` under window class `test`; Key config mirrors ref structure; Dependencies/integration: diff against ref; Risks/study: rem computation regressions appear as glyph size mismatch.

### `sources/desktop/gtk/testsuite/reftests/data-url.css`
Purpose: validates SVG-in-data-URL decoding in CSS `background`; Key config `.background { background: red url('data:,<svg>...lime rect...</svg>'); }`; Dependencies/integration: applied to test window class/name externally; Risks/study: URI parsing/escaping and SVG loader integration coverage.

### `sources/desktop/gtk/testsuite/reftests/data-url.ref.ui`
Purpose: reference with concrete `green-20x20.png`; Key config picture can’t shrink; Dependencies/integration: compared to data-url rendered window; Risks/study: lime rect should fully cover red fallback if decoding works.

### `sources/desktop/gtk/testsuite/reftests/data-url.ui`
Purpose: test host window 20x20; Key config undecorated, id `window1`; Dependencies/integration: stylesheet must target it via class in harness or generic selector not shown; Risks/study: if selector mismatch exists, test may become inconclusive.

### `sources/desktop/gtk/testsuite/reftests/default-size-too-small.ref.ui`
Purpose: reference for wrap behavior when default width constraint is too small; Key config label uses explicit newline “Hello\nWorld”; Dependencies/integration: compared to wrapped single-line test; Risks/study: ensures minimum natural size wins over absurd default width.

### `sources/desktop/gtk/testsuite/reftests/default-size-too-small.ui`
Purpose: test default-width `4` with wrapped label “Hello World”; Key config `wrap=True`; Dependencies/integration: should visually match explicit newline ref; Risks/study: guards against over-aggressive width forcing and broken wrap negotiation.

### `sources/desktop/gtk/testsuite/reftests/default-size-undecorated.ref.ui`
Purpose: reference for stable `default-width/default-height` values in undecorated window; Key config labels fixed to “600”/“400”; Dependencies/integration: compared to bound-label test; Risks/study: ensures defaults don’t mutate unexpectedly during realize/layout.

### `sources/desktop/gtk/testsuite/reftests/default-size-undecorated.ui`
Purpose: binds label text to `window.default-width/height` but initialized with same literal values; Key config `bind-source="window"` on labels; Dependencies/integration: should remain identical to ref; Risks/study: catches unintended property churn or binding side effects.

### `sources/desktop/gtk/testsuite/reftests/default-size-with-titlebar.ref.ui`
Purpose: reference for default size stability with explicit `GtkHeaderBar`; Key config titlebar present, labels fixed 600/400; Dependencies/integration: compared to bound variant; Risks/study: titlebar should not alter reported defaults unexpectedly.

### `sources/desktop/gtk/testsuite/reftests/default-size-with-titlebar.ui`
Purpose: bound-label test for default size in titlebar window; Key config bindings to `default-width/height`; Dependencies/integration: diff against fixed-value ref; Risks/study: checks interaction between headerbar setup and window size properties.

### `sources/desktop/gtk/testsuite/reftests/default-size-without-titlebar.ref.ui`
Purpose: reference for decorated titled window without custom titlebar; Key config fixed labels 600/400; Dependencies/integration: compared to binding test; Risks/study: baseline for standard CSD path.

### `sources/desktop/gtk/testsuite/reftests/default-size-without-titlebar.ui`
Purpose: same scene with property bindings instead of fixed number labels; Key config bindings should be no-op because initial values already equal; Dependencies/integration: diff against ref; Risks/study: detects late default-size recalculation.

### `sources/desktop/gtk/testsuite/reftests/expand-expander.c`
Purpose: helper module to animate expander then snapshot stable expanded state; Key symbols: `expand_expander`, `unblock`, `reftest_inhibit_snapshot`, `reftest_uninhibit_snapshot`, `g_timeout_add_once(500,...)`; Dependencies/integration: signal handler `reftest:expand_expander` in `expander.ui`; Risks/study: fixed 500ms delay can be timing-sensitive on slow CI.

### `sources/desktop/gtk/testsuite/reftests/expander.ref.ui`
Purpose: reference expanded expander with child visible; Key config `expanded=1`; Dependencies/integration: compared to dynamic test that expands on map; Risks/study: expected end-state equivalence after animation/timing helper runs.

### `sources/desktop/gtk/testsuite/reftests/expander.ui`
Purpose: test starts collapsed and expands during `map` signal via C helper; Key config `resize_toplevel=1`, signal `reftest:expand_expander`; Dependencies/integration: needs `expand-expander.c` module loaded by harness; Risks/study: if callback missing, snapshot captures wrong collapsed state.

### `sources/desktop/gtk/testsuite/reftests/filter-before-opacity.css`
Purpose: tests compositing order: filter application before opacity flattening; Key config `.shadow { filter: drop-shadow(...) }`, `.opacity { opacity:0.8 }`; Dependencies/integration: `.ui` puts both classes on one node, `.ref.ui` splits across parent/child; Risks/study: mismatch reveals incorrect effect-order semantics.

### `sources/desktop/gtk/testsuite/reftests/filter-before-opacity.ref.ui`
Purpose: reference explicitly stages opacity on parent and drop-shadow on child; Key config `GtkBox.opacity > GtkLabel.shadow`; Dependencies/integration: compared to single-node combined-effects test; Risks/study: models expected pipeline order.

### `sources/desktop/gtk/testsuite/reftests/filter-before-opacity.ui`
Purpose: test applies `.shadow` and `.opacity` to same label; Key config single glyph “█”; Dependencies/integration: should equal staged reference; Risks/study: catches ordering bugs in render node chain.

### `sources/desktop/gtk/testsuite/reftests/fixed-widget-stacking.ref.ui`
Purpose: reference for stacking/order behavior in `GtkFixed`; Key config two `GtkTextView` children, second translated `(50,50)` directly; Dependencies/integration: compared with test where second view is wrapped in `GtkBox`; Risks/study: ensures intermediate container doesn’t change z-order/compositing.

### `sources/desktop/gtk/testsuite/reftests/fixed-widget-stacking.ui`
Purpose: test stacking when transformed child is wrapper box containing textview; Key config wrapper `GtkBox` translated `(50,50)`; Dependencies/integration: reftest against direct-child reference; Risks/study: hierarchy flattening/paint order bugs targeted.

### `sources/desktop/gtk/testsuite/reftests/flipping-icons.ref.ui`
Purpose: reference icon list in already-flipped order (`go-last`, `go-first`, `pan-end-symbolic`, `pan-start-symbolic`); Key config vertical `GtkBox`; Dependencies/integration: compared to test that toggles default direction; Risks/study: validates RTL icon auto-flip logic.

### `sources/desktop/gtk/testsuite/reftests/flipping-icons.ui`
Purpose: test icon names in opposite order plus map/destroy handlers `reftest:switch_default_direction`; Key config direction switched for snapshot then restored; Dependencies/integration: depends on harness-provided handler; Risks/study: missing handler leaves LTR and fails comparison.

### `sources/desktop/gtk/testsuite/reftests/flowbox-basics.ref.ui`
Purpose: reference explicit grid/labels approximating expected `GtkFlowBox` packing; Key config top label spanning 3 columns, child labels with margins; Dependencies/integration: compared to flowbox test scene; Risks/study: verifies flow line breaking and default child margins.

### `sources/desktop/gtk/testsuite/reftests/flowbox-basics.ui`
Purpose: test `GtkFlowBox` basics (`max-children-per-line=3`, no selection); Key config five label children under horizontally expandable flowbox; Dependencies/integration: compared to manual grid reference; Risks/study: checks line wrap and spacing behavior.

### `sources/desktop/gtk/testsuite/reftests/font-sizes-names.css`
Purpose: validates named font-size keywords and relative sizes (`smaller/larger`) against expected percentages; Key config base `medium`, per-ID keyword rules, `#reference` overrides with numeric percentages; Dependencies/integration: test/ref differ by window name and nested `smaller/larger` names; Risks/study: complex inheritance chain for nested relative sizes.

### `sources/desktop/gtk/testsuite/reftests/font-sizes-names.ref.ui`
Purpose: reference window named `reference` so percentage rules apply directly; Key config labels named `xx-small`..`larger-larger`; Dependencies/integration: compared to keyword-based test; Risks/study: tests mapping constants and cumulative relative scaling.

### `sources/desktop/gtk/testsuite/reftests/font-sizes-names.ui`
Purpose: test uses keyword names and nested containers named `smaller`/`larger` to compose relative scaling; Key config same labels, no window name override; Dependencies/integration: should match explicit-percentage reference; Risks/study: verifies repeated relative-size application.

### `sources/desktop/gtk/testsuite/reftests/frame-inhibitor.c`
Purpose: reusable snapshot inhibition helpers for 1/2/3 frame delays and animation-disabled class injection; Key symbols: `inhibit_for_1_frame/2_frames/3_frames`, tick callbacks, `add_reference_class_if_no_animation`; Dependencies/integration: called by reftest signal handlers; Risks/study: frame-clock timing can differ across backends, so helpers must be deterministic.

### `sources/desktop/gtk/testsuite/reftests/glarea-gl-only.c`
Purpose: GL-only rendering helper distinguishing desktop GL from GLES capability via unsupported texture format+mipmap path; Key symbols: `render_orange_glonly`, embedded PNG `image_data`, `GdkTextureDownloader`, GL texture/FBO calls; Dependencies/integration: bound to `GtkGLArea::render`; Risks/study: backend/driver differences may alter failure mode (green fallback vs orange blit).

### `sources/desktop/gtk/testsuite/reftests/glarea-gl-only.css`
Purpose: styles expected output color and hides error label text; Key config `.orange { background-color:#ff7000; color:transparent; }`; Dependencies/integration: applied to ref window and GLArea; Risks/study: if GL render fails unexpectedly on GL path, background fallback may obscure issues.

### `sources/desktop/gtk/testsuite/reftests/glarea-gl-only.ref.ui`
Purpose: reference plain orange 32x32 window; Key config class `orange`; Dependencies/integration: compared against GLArea-rendered test; Risks/study: assumes GL path should produce orange mipmap result.

### `sources/desktop/gtk/testsuite/reftests/glarea-gl-only.ui`
Purpose: test GLArea restricted to `allowed-apis=gl`, render handler `reftest:render_orange_glonly`; Key config class `orange` on area; Dependencies/integration: requires helper C module and OpenGL context; Risks/study: context/API negotiation issues can make test flaky on limited environments.

### `sources/desktop/gtk/testsuite/reftests/gradient-flip.css`
Purpose: tests transform interaction with linear gradients; Key config reference window gradient red->yellow, test box uses `scaleY(-1)` with reversed gradient yellow->red; Dependencies/integration: `.ui` child box vs `.ref.ui` named window; Risks/study: verifies transform is applied after gradient rasterization as expected.

### `sources/desktop/gtk/testsuite/reftests/gradient-flip.ref.ui`
Purpose: reference host named `reference` with 200x200 default size; Key config no child needed; Dependencies/integration: CSS paints window gradient directly; Risks/study: baseline for flipped-box equivalence.

### `sources/desktop/gtk/testsuite/reftests/gradient-flip.ui`
Purpose: test with child `GtkBox name=box1` receiving transformed reversed gradient; Key config same window size as ref; Dependencies/integration: compared against reference window gradient; Risks/study: catches coordinate-system inversion bugs.

### `sources/desktop/gtk/testsuite/reftests/gradient-hard-stop.css`
Purpose: validates hard-stop gradient syntax (`red 50%, yellow 50%`) against split-box reference; Key config window black fallback, `#reference` gradient, ref child IDs `red`/`yellow`; Dependencies/integration: test is gradient window, ref is two stacked boxes; Risks/study: ensures no antialias band at hard stop.

### `sources/desktop/gtk/testsuite/reftests/gradient-hard-stop.ref.ui`
Purpose: reference explicit vertical split with equal expanding red/yellow boxes; Key config 200x200 window; Dependencies/integration: styled by ID rules; Risks/study: exact 50/50 division is comparator.

### `sources/desktop/gtk/testsuite/reftests/gradient-hard-stop.ui`
Purpose: test window named `reference` to apply hard-stop gradient; Key config same size as ref; Dependencies/integration: compared to explicit split boxes; Risks/study: gradient interpolation precision and stop handling.

### `sources/desktop/gtk/testsuite/reftests/green-100x100.png`
Purpose: static lime/green square asset used as `GtkPicture` paintable; Dependencies/integration: referenced by multiple centering/image tests; Risks/study: binary fixture integrity is critical for deterministic pixels.

### `sources/desktop/gtk/testsuite/reftests/green-150x150.png`
Purpose: 150x150 green fixture for scaling/cropping tests; Dependencies/integration: used by corresponding center-center 150 variants; Risks/study: ensures intrinsic dimensions are encoded correctly.

### `sources/desktop/gtk/testsuite/reftests/green-200x200.png`
Purpose: 200x200 green fixture for oversize/fit tests; Dependencies/integration: used by 200x200 picture cases; Risks/study: large uniform color helps isolate geometry effects only.

### `sources/desktop/gtk/testsuite/reftests/green-20x20.png`
Purpose: small 20x20 green fixture for no-upscale centering tests; Dependencies/integration: used in 20x20 picture and CSS match references; Risks/study: tiny dimensions expose rounding issues.

### `sources/desktop/gtk/testsuite/reftests/green-300x300.png`
Purpose: very large green fixture for heavy downscale/clipping tests; Dependencies/integration: used by 300x300 center cases; Risks/study: stresses texture sampling paths.

### `sources/desktop/gtk/testsuite/reftests/green-border-red-100x100.png`
Purpose: fixture with green fill and red border for edge-detection tests (not shown here but common in reftests); Dependencies/integration: likely used by border/clip scenarios in same suite; Risks/study: border helps detect off-by-one sampling and clipping.

### `sources/desktop/gtk/testsuite/reftests/grid-empty-with-spacing.ref.ui`
Purpose: reference empty grid with spacing properties; Key config row/column spacing set but no children; Dependencies/integration: compared to test containing invisible child; Risks/study: spacing should not affect requisition without visible content.

### `sources/desktop/gtk/testsuite/reftests/grid-empty-with-spacing.ui`
Purpose: test grid containing only invisible child; Key config hidden label at (0,0); Dependencies/integration: reftest against empty grid ref; Risks/study: invisible child must not create implied rows/columns or spacing extents.

### `sources/desktop/gtk/testsuite/reftests/grid-expand.css`
Purpose: simple lime background styling for `box` widgets to visualize allocations; Dependencies/integration: used in grid expand geometry test; Risks/study: makes expansion distribution easy to see.

### `sources/desktop/gtk/testsuite/reftests/grid-expand.ref.ui`
Purpose: reference allocation result for expanded grid children in 100x100 window; Key config final expected sizes: boxes roughly 45/45/10 splits; Dependencies/integration: compared to tiny-request + expand flags test; Risks/study: encodes expected expansion algorithm.

### `sources/desktop/gtk/testsuite/reftests/grid-expand.ui`
Purpose: test grid with three 10x10 boxes and selective `hexpand`/`vexpand`; Key config nested `grid0` wrapper, expand-set flags true; Dependencies/integration: compared against fixed-size reference allocations; Risks/study: checks expand propagation and per-axis distribution.

### `sources/desktop/gtk/testsuite/reftests/grid-homogeneous.css`
Purpose: color map for IDs `red` and `lime`; Dependencies/integration: used in grid homogeneous sizing visual tests; Risks/study: note test uses name `green` for non-red boxes (so they stay default unless mapped elsewhere).

### `sources/desktop/gtk/testsuite/reftests/grid-homogeneous.ref.ui`
Purpose: reference expected layout of four 2-cell grids under different homogeneity settings; Key config explicit box sizes for red/green cells; Dependencies/integration: compared with nested-grid test; Risks/study: validates `row_homogeneous` and `column_homogeneous` effects separately and combined.

### `sources/desktop/gtk/testsuite/reftests/grid-homogeneous.ui`
Purpose: test uses four child grids (`grid2..grid5`) with none/row/column/both homogeneous flags; Key config same child requested sizes as ref; Dependencies/integration: compared to hand-sized reference; Risks/study: catches homogeneous dimension equalization regressions.

### `sources/desktop/gtk/testsuite/reftests/grid-spacing1.ref.ui`
Purpose: reference for horizontal grid semantics expressed as `GtkBox` equivalents; Key config spacing, homogeneous and expand behavior modeled with boxes; Dependencies/integration: compared to `GtkGrid` version; Risks/study: tests grid-to-box behavioral parity in horizontal axis.

### `sources/desktop/gtk/testsuite/reftests/grid-spacing1.ui`
Purpose: test three nested grids with column spacing/homogeneous/hexpand setups; Key config `grid0` spacing 20, `grid1` homogeneous, `grid2` middle child `hexpand=1`; Dependencies/integration: compared to box-based reference; Risks/study: ensures column spacing and expansion match box layout expectations.

### `sources/desktop/gtk/testsuite/reftests/grid-spacing2.ref.ui`
Purpose: reference for vertical analog of spacing/homogeneous/expand behavior using vertical boxes; Key config spacing 20, homogeneous, `vexpand` on middle label; Dependencies/integration: compared to grid version; Risks/study: vertical behavior parity check.

### `sources/desktop/gtk/testsuite/reftests/grid-spacing2.ui`
Purpose: test vertical grid behaviors (`row-spacing`, `row-homogeneous`, `vexpand`); Key config three grids arranged horizontally; Dependencies/integration: compared against box reference; Risks/study: catches row allocation differences.

### `sources/desktop/gtk/testsuite/reftests/grid-spacing3.css`
Purpose: assigns red/lime backgrounds by name for checker pattern; Dependencies/integration: used by non-contiguous grid index test; Risks/study: visualizes spacing with sparse row/column indices.

### `sources/desktop/gtk/testsuite/reftests/grid-spacing3.ref.ui`
Purpose: reference contiguous 2x2 grid with spacing 10/5 and red-diagonal pattern; Key config children at columns/rows 0 and 1; Dependencies/integration: compared to sparse-index test; Risks/study: expects empty intermediate tracks not to add extra spacing beyond effective neighbors.

### `sources/desktop/gtk/testsuite/reftests/grid-spacing3.ui`
Purpose: test same visual pattern but children placed at indices 0 and 10; Key config large index gaps with same spacing settings; Dependencies/integration: reftest against contiguous reference; Risks/study: verifies GTK grid ignores numeric index distance for spacing accumulation.

### `sources/desktop/gtk/testsuite/reftests/grid-wfh.ref.ui`
Purpose: reference for wrapping/height-for-width behavior in grid labels; Key config two identical non-wrapping labels in rows 0 and 1; Dependencies/integration: compared to test where first label has `wrap=1`; Risks/study: for this text width, wrapped and unwrapped should coincide.

### `sources/desktop/gtk/testsuite/reftests/grid-wfh.ui`
Purpose: test grid height-for-width with first label `wrap=1`; Key config second label unchanged; Dependencies/integration: compared with non-wrap reference; Risks/study: catches unexpected wrap-triggered size differences under given width constraints.

