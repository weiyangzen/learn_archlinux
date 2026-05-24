# Research: sources/desktop/gtk/testsuite/reftests/repeating-radial-gradient-at-beginning.ref.ui

Source group: `group-010786-6b63a4f44bf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/reftests/named-colors.css`
- **Purpose/role:** CSS oracle mapping named colors (`Blue`, `Darkorange`, etc.) to expected hex values for reftest comparison.
- **Key points:** Uses `#colorN` and `#referenceN` IDs; includes alias/synonym checks (`SlateGray/SlateGrey`, `Gray/Grey`, `Fuchsia/Magenta`).
- **Deps/risks/study:** Depends on matching widget `name` fields in paired `.ui/.ref.ui`; file defines up to `146` while UIs go to `149` (possible intentional gap or stale coverage).

### `sources/desktop/gtk/testsuite/reftests/named-colors.ref.ui`
- **Purpose/role:** Reference scene: a dense `GtkGrid` of labels named `referenceN`.
- **Key points:** 15×10-ish layout pattern, each label text `XXX`, style target is `name=referenceN`.
- **Deps/risks/study:** Must stay index-aligned with `named-colors.css` and `named-colors.ui`; extra labels beyond CSS coverage can hide mismatch bugs.

### `sources/desktop/gtk/testsuite/reftests/named-colors.ui`
- **Purpose/role:** Test scene mirroring the reference layout but using `name=colorN`.
- **Key points:** Same geometry and label IDs as `.ref.ui`; only style names differ.
- **Deps/risks/study:** Relies on CSS named-color parser correctness; structural drift vs `.ref.ui` breaks signal/noise of color-only assertions.

### `sources/desktop/gtk/testsuite/reftests/no-colors.css`
- **Purpose/role:** Forces all visuals transparent to test “no visible color output.”
- **Key points:** Universal selector sets transparent `background-color`, `color`, and `border-color`; sets border style/width explicitly.
- **Deps/risks/study:** Theme-independent null-appearance baseline; broad `*` rule can mask widget-specific rendering regressions.

### `sources/desktop/gtk/testsuite/reftests/no-colors.ref.ui`
- **Purpose/role:** Minimal reference window+label baseline.
- **Key points:** Single `GtkLabel` text: “no colors for you”.
- **Deps/risks/study:** Should match `.ui` exactly under transparent CSS; mostly guards CSS application path.

### `sources/desktop/gtk/testsuite/reftests/no-colors.ui`
- **Purpose/role:** Test counterpart for `no-colors`.
- **Key points:** Structurally identical to `.ref.ui`.
- **Deps/risks/study:** Any diff likely comes from style engine behavior, not layout content.

### `sources/desktop/gtk/testsuite/reftests/nonresizable-size.ref.ui`
- **Purpose/role:** Reference sizing behavior without non-resizable flag.
- **Key points:** Undecorated window with one “Hello World” label.
- **Deps/risks/study:** Baseline for comparing non-resizable/ellipsize interactions in test UI.

### `sources/desktop/gtk/testsuite/reftests/nonresizable-size.ui`
- **Purpose/role:** Tests whether `resizable=0` changes effective rendered size/label result.
- **Key points:** `GtkWindow.resizable=0`; label has `ellipsize=end`.
- **Deps/risks/study:** Could be sensitive to platform/windowing backends; ellipsize property might introduce subtle font/layout differences.

### `sources/desktop/gtk/testsuite/reftests/notebook-tab-position.css`
- **Purpose/role:** Verifies visual equivalence between notebook tab positions via border manipulation.
- **Key points:** Imports `reset-to-defaults.css`; class-scoped rules for `.reference` (bottom tabs) vs `.test` (top tabs).
- **Deps/risks/study:** Depends on GTK notebook node/style class naming (`.notebook.frame`, `.header.frame`); node name changes can invalidate test.

### `sources/desktop/gtk/testsuite/reftests/notebook-tab-position.ref.ui`
- **Purpose/role:** Reference notebook with `tab_pos=bottom`.
- **Key points:** Adds style class `reference`; fixed 50×50 size.
- **Deps/risks/study:** Compared against default-top notebook plus CSS compensation in test UI.

### `sources/desktop/gtk/testsuite/reftests/notebook-tab-position.ui`
- **Purpose/role:** Test notebook with default tab position.
- **Key points:** Style class `test`; same content and dimensions as reference.
- **Deps/risks/study:** Pass condition depends on CSS border logic emulating bottom-tab appearance.

### `sources/desktop/gtk/testsuite/reftests/nth-child.css`
- **Purpose/role:** Stress test for `:nth-child` and `:nth-last-child` selector arithmetic.
- **Key points:** Prime-based rules (2,3,5,7,11) map to color/weight/style/shadow; `#ref1..#ref25` encode expected composite outcomes.
- **Deps/risks/study:** Selector math/order is core risk area; useful for debugging cascade combination and reverse-index matching.

### `sources/desktop/gtk/testsuite/reftests/nth-child.ref.ui`
- **Purpose/role:** Reference rendering with explicit per-label names (`refN`) to apply expected final styles.
- **Key points:** Vertical `GtkGrid` labels 1..25, some with factorization text.
- **Deps/risks/study:** Encodes “truth table” of selector effects; verify alignment with CSS `#refN` blocks when extending test.

### `sources/desktop/gtk/testsuite/reftests/nth-child.ui`
- **Purpose/role:** Test rendering where styles come only from structural selectors.
- **Key points:** Vertical `GtkBox`, same label order/content as reference, no named expected-style IDs.
- **Deps/risks/study:** Child order is the test signal; reordering children invalidates intent.

### `sources/desktop/gtk/testsuite/reftests/opacity-initial.css`
- **Purpose/role:** Validates `opacity` default/composition by hiding labels.
- **Key points:** `label { opacity: 0; }`.
- **Deps/risks/study:** Very broad rule; confirms invisible overlay child behavior.

### `sources/desktop/gtk/testsuite/reftests/opacity-initial.ref.ui`
- **Purpose/role:** Blank-window reference for fully transparent label test.
- **Key points:** 200×100 undecorated window, no child content.
- **Deps/risks/study:** Must match `.ui` with hidden overlay label exactly.

### `sources/desktop/gtk/testsuite/reftests/opacity-initial.ui`
- **Purpose/role:** Test case with overlay label that should be fully invisible.
- **Key points:** `GtkOverlay` with overlay `GtkLabel` multiline text.
- **Deps/risks/study:** Validates that invisible overlay does not leak paint.

### `sources/desktop/gtk/testsuite/reftests/opacity.css`
- **Purpose/role:** Tests multiplicative opacity accumulation across nested containers.
- **Key points:** Imports reset CSS; button has strong border/background; `#alpha { opacity: 0.5 }`, `#ref { opacity: 0.125 }`.
- **Deps/risks/study:** Depends on premultiplied alpha compositing semantics and proper opacity propagation.

### `sources/desktop/gtk/testsuite/reftests/opacity.ref.ui`
- **Purpose/role:** Reference sets final button opacity directly via `name=ref`.
- **Key points:** Two branches with buttons named `ref`.
- **Deps/risks/study:** Baseline for comparison against nested `alpha` containers in test UI.

### `sources/desktop/gtk/testsuite/reftests/opacity.ui`
- **Purpose/role:** Test computes final opacity through nested `name=alpha` boxes.
- **Key points:** Multiple container levels each at `0.5` expected to produce `0.125`.
- **Deps/risks/study:** Sensitive to whether opacity multiplies per ancestor consistently.

### `sources/desktop/gtk/testsuite/reftests/overlay-no-main-widget.ref.ui`
- **Purpose/role:** Reference for overlay behavior when main child exists but is effectively empty.
- **Key points:** `GtkOverlay` contains an empty vertical box + overlay label `VISIBLE`.
- **Deps/risks/study:** Compares against case with placeholder main child; checks overlay rendering robustness.

### `sources/desktop/gtk/testsuite/reftests/overlay-no-main-widget.ui`
- **Purpose/role:** Test edge case: overlay without meaningful main widget content.
- **Key points:** Main child is `<placeholder/>`; overlay child label should still render.
- **Deps/risks/study:** Guards against crashes/blank output when base child is missing placeholder content.

### `sources/desktop/gtk/testsuite/reftests/paned-handle-size.css`
- **Purpose/role:** Verifies separator handle min-size behavior in `GtkPaned`.
- **Key points:** `all: unset` for `paned separator` and `picture`; sets firebrick background; orientation-specific min sizes.
- **Deps/risks/study:** Depends on node naming (`paned > separator`) and orientation classes.

### `sources/desktop/gtk/testsuite/reftests/paned-handle-size.ref.ui`
- **Purpose/role:** Reference simulates expected handles via explicit `GtkPicture` spacers.
- **Key points:** Horizontal middle spacer width 20; vertical branch spacers height 20.
- **Deps/risks/study:** Maps visual expectations from CSS min-size rules to deterministic geometry.

### `sources/desktop/gtk/testsuite/reftests/paned-handle-size.ui`
- **Purpose/role:** Real paned widgets under test.
- **Key points:** Nested `GtkPaned` (outer horizontal, inner verticals) with labels.
- **Deps/risks/study:** Compares native handle sizing against hand-built reference spacers.

### `sources/desktop/gtk/testsuite/reftests/paned-undersized.css`
- **Purpose/role:** Paint helper for size/shrink behavior visibility.
- **Key points:** `box { background-color: red; }`.
- **Deps/risks/study:** Used to make undersized/shrunk child area obvious.

### `sources/desktop/gtk/testsuite/reftests/paned-undersized.ref.ui`
- **Purpose/role:** Reference for constrained paned start-child behavior.
- **Key points:** Vertical paned, `shrink-start-child=0`, `resize-start-child=0`, `position=10`, start child height 10.
- **Deps/risks/study:** Explicitly codifies expected fallback when start content requests more space.

### `sources/desktop/gtk/testsuite/reftests/paned-undersized.ui`
- **Purpose/role:** Test with larger start-child request and implicit shrink semantics.
- **Key points:** Start child is grid containing 50×50 box; paned position still 10; no explicit `shrink-start-child`.
- **Deps/risks/study:** Ensures GTK respects non-resize and undersized allocation logic.

### `sources/desktop/gtk/testsuite/reftests/partial-rounded-border.css`
- **Purpose/role:** Validates that per-corner radius + partial borders combine to full rounded rectangle equivalent.
- **Key points:** Global `all: unset`; individual IDs set corner radius + two-side borders; `#reference` sets full border/radius.
- **Deps/risks/study:** Tests border join/clipping correctness at corner seams.

### `sources/desktop/gtk/testsuite/reftests/partial-rounded-border.ref.ui`
- **Purpose/role:** Reference with single container (`name=reference`) full rounded border around 2×2 buttons.
- **Key points:** Grid of four buttons labeled by corner.
- **Deps/risks/study:** Baseline for comparing partial per-button border composition.

### `sources/desktop/gtk/testsuite/reftests/partial-rounded-border.ui`
- **Purpose/role:** Test where each button draws only its corner/edge portion.
- **Key points:** Buttons named `topleft/topright/bottomleft/bottomright`.
- **Deps/risks/study:** Sensitive to antialiasing and border overlap behavior between adjacent widgets.

### `sources/desktop/gtk/testsuite/reftests/picture-content-fit-contain.css`
- **Purpose/role:** Reference style for `GtkPicture content-fit=contain`.
- **Key points:** Background image centered, `background-size: 200px 200px` in 200×300 window.
- **Deps/risks/study:** Depends on fixture image `green-border-red-100x100.png`.

### `sources/desktop/gtk/testsuite/reftests/picture-content-fit-contain.ref.ui`
- **Purpose/role:** Reference host window with `name=reference` for CSS background.
- **Key points:** `default-width=200`, `default-height=300`, undecorated.
- **Deps/risks/study:** Geometry defines expected contain scaling.

### `sources/desktop/gtk/testsuite/reftests/picture-content-fit-contain.ui`
- **Purpose/role:** Test native `GtkPicture` contain behavior.
- **Key points:** `paintable` points to `green-border-red-100x100.png`, `content-fit=contain`.
- **Deps/risks/study:** Compares widget content-fit implementation against CSS-computed reference.

### `sources/desktop/gtk/testsuite/reftests/picture-content-fit-cover.css`
- **Purpose/role:** Reference style for `content-fit=cover`.
- **Key points:** Background size forced to `300px 300px` for 200×300 viewport cover.
- **Deps/risks/study:** Same image fixture dependency; checks cropping/scale semantics.

### `sources/desktop/gtk/testsuite/reftests/picture-content-fit-cover.ref.ui`
- **Purpose/role:** Reference container for cover CSS.
- **Key points:** Same 200×300 undecorated window named `reference`.
- **Deps/risks/study:** Must stay dimension-identical with `.ui`.

### `sources/desktop/gtk/testsuite/reftests/picture-content-fit-cover.ui`
- **Purpose/role:** Test native `GtkPicture content-fit=cover`.
- **Key points:** Single picture child with same image fixture.
- **Deps/risks/study:** Exposes differences in cover interpolation/crop anchor behavior.

### `sources/desktop/gtk/testsuite/reftests/picture-content-fit-fill.css`
- **Purpose/role:** Reference style for `content-fit=fill`.
- **Key points:** `background-size: 100% 100%`.
- **Deps/risks/study:** Tests aspect-ratio distortion equivalence.

### `sources/desktop/gtk/testsuite/reftests/picture-content-fit-fill.ref.ui`
- **Purpose/role:** Reference window for fill.
- **Key points:** Same 200×300 geometry named `reference`.
- **Deps/risks/study:** Geometry consistency is critical.

### `sources/desktop/gtk/testsuite/reftests/picture-content-fit-fill.ui`
- **Purpose/role:** Test native `content-fit=fill`.
- **Key points:** `GtkPicture` with `paintable` image and `content-fit=fill`.
- **Deps/risks/study:** Should stretch image to container bounds exactly.

### `sources/desktop/gtk/testsuite/reftests/picture-content-fit-scale-down.css`
- **Purpose/role:** Reference style for `content-fit=scale-down`.
- **Key points:** `background-size: 100px 100px` (original size in larger viewport).
- **Deps/risks/study:** Confirms no upscaling for already-small content.

### `sources/desktop/gtk/testsuite/reftests/picture-content-fit-scale-down.ref.ui`
- **Purpose/role:** Reference window for scale-down mode.
- **Key points:** 200×300 undecorated named window.
- **Deps/risks/study:** Matches `.ui` container size exactly.

### `sources/desktop/gtk/testsuite/reftests/picture-content-fit-scale-down.ui`
- **Purpose/role:** Test native `GtkPicture content-fit=scale-down`.
- **Key points:** Same image fixture; mode `scale-down`.
- **Deps/risks/study:** Ensures algorithm chooses min(original, contain).

### `sources/desktop/gtk/testsuite/reftests/picture-load-invalid-file.ref.ui`
- **Purpose/role:** Reference for invalid-image-load fallback.
- **Key points:** Plain `GtkPicture` without file/path set.
- **Deps/risks/study:** Baseline expects failed load equals empty picture rendering.

### `sources/desktop/gtk/testsuite/reftests/picture-load-invalid-file.ui`
- **Purpose/role:** Test invalid URI/file handling in `GtkPicture`.
- **Key points:** `file="does://not.com/exist.png"`.
- **Deps/risks/study:** Guards against crashes/error-paint artifacts on load failure.

### `sources/desktop/gtk/testsuite/reftests/pixbuf-icon.ref.ui`
- **Purpose/role:** Reference image rendering from resource paintable.
- **Key points:** 10×10 window; `GtkImage.paintable=resource:///.../image-missing.png`.
- **Deps/risks/study:** Depends on bundled GTK icon resource availability.

### `sources/desktop/gtk/testsuite/reftests/pixbuf-icon.ui`
- **Purpose/role:** Test binding a pixbuf-like property from `GtkCellRendererPixbuf` into `GtkImage.gicon`.
- **Key points:** Creates offscreen `GtkCellRendererPixbuf`; binds `pixbuf-expander-open` to `GtkImage.gicon` (`sync-create`).
- **Deps/risks/study:** Exercises property binding/type conversion path; fragile if property types or binding semantics change.

### `sources/desktop/gtk/testsuite/reftests/pseudoclass-on-box.css`
- **Purpose/role:** Tests pseudo-class propagation and descendant matching.
- **Key points:** `:checked { color: blue; }`, `:checked * { color: red; }`.
- **Deps/risks/study:** Descendant rule should override text in child label when parent button is checked.

### `sources/desktop/gtk/testsuite/reftests/pseudoclass-on-box.ref.ui`
- **Purpose/role:** Reference with explicit red foreground attribute.
- **Key points:** Checked `GtkToggleButton` inside `GtkBox`; label has Pango `foreground` set to red.
- **Deps/risks/study:** Encodes expected computed style as explicit attribute.

### `sources/desktop/gtk/testsuite/reftests/pseudoclass-on-box.ui`
- **Purpose/role:** Test scene relying on CSS pseudoclass.
- **Key points:** Same structure/content as reference but no explicit label attributes.
- **Deps/risks/study:** Confirms descendant matching across container boundary.

### `sources/desktop/gtk/testsuite/reftests/pseudoclass-on-parent.css`
- **Purpose/role:** Same selector logic as box variant for direct parent scenario.
- **Key points:** `:checked` and `:checked *` rules.
- **Deps/risks/study:** Validates pseudo-class context regardless of intermediate container presence.

### `sources/desktop/gtk/testsuite/reftests/pseudoclass-on-parent.ref.ui`
- **Purpose/role:** Reference with checked toggle and explicit red label foreground.
- **Key points:** No intermediate box; label is direct child of toggle.
- **Deps/risks/study:** Baseline for direct-parent descendant selector resolution.

### `sources/desktop/gtk/testsuite/reftests/pseudoclass-on-parent.ui`
- **Purpose/role:** Test counterpart without explicit color attributes.
- **Key points:** Checked toggle with child label text “I should be red.”
- **Deps/risks/study:** Diff indicates selector or cascade regression.

### `sources/desktop/gtk/testsuite/reftests/reference-background-origin.png`
- **Purpose/role:** Binary PNG fixture used by visual reference tests.
- **Key points:** Image data only (no source metadata here).
- **Deps/risks/study:** If regenerated/compressed differently, pixel-level reftests may fail from tiny sampling changes.

### `sources/desktop/gtk/testsuite/reftests/reftest-compare.c`
- **Purpose/role:** Core pixel comparator producing diff texture between test and reference snapshots.
- **Key points:** `memory_format_is_high_depth()`, `buffer_diff_u8()`, `buffer_diff_float()`, exported `reftest_compare_textures()`.
- **Deps/risks/study:** Uses GDK texture downloader/builder APIs; notable risks include probable typo checking `texture1` twice for `high_depth`, stride handling asymmetry, and (as pasted) a stray `\` in float path that would break compilation if present in real file.

### `sources/desktop/gtk/testsuite/reftests/reftest-compare.h`
- **Purpose/role:** Public interface for texture diffing utility.
- **Key points:** Exports `reftest_compare_textures(GdkTexture*, GdkTexture*)`.
- **Deps/risks/study:** Tight ABI boundary for test harness modules.

### `sources/desktop/gtk/testsuite/reftests/reftest-module.c`
- **Purpose/role:** Lightweight module loader/cache with refcounting for reftest callback symbols.
- **Key points:** `ReftestModule` struct, global `all_modules`, constructors (`new`, `new_self`), lookup/unref lifecycle.
- **Deps/risks/study:** Depends on `GModule`; global hash/refcount is not thread-safe, and `new_self` empty-string key path can leak small key memory.

### `sources/desktop/gtk/testsuite/reftests/reftest-module.h`
- **Purpose/role:** Header for module-loading helper API.
- **Key points:** Opaque `ReftestModule` plus `new/ref/unref/lookup` exports.
- **Deps/risks/study:** Used by snapshot builder scope for dynamic signal handlers.

### `sources/desktop/gtk/testsuite/reftests/reftest-snapshot.c`
- **Purpose/role:** Loads UI files, resolves builder callbacks (including module-qualified names), presents window, snapshots final render to `GdkTexture`.
- **Key points:** Custom `ReftestScope` (subclass of `GtkBuilderCScope`), exported `reftest_snapshot_ui_file`, snapshot inhibit API (`reftest_inhibit_snapshot`/`uninhibit`).
- **Deps/risks/study:** Integrates GTK builder, GModule, GSK renderer; global `loop`/`inhibit_count` state and wait-for-invalidate flow can hang or race if no paint invalidation occurs.

### `sources/desktop/gtk/testsuite/reftests/reftest-snapshot.h`
- **Purpose/role:** Snapshot API declaration for harness.
- **Key points:** Exports `reftest_snapshot_ui_file(const char *ui_file)`.
- **Deps/risks/study:** Central entry point for rendering test/ref scenes.

### `sources/desktop/gtk/testsuite/reftests/reftest.gresource.xml`
- **Purpose/role:** Registers test-time resource(s) under GTK icon prefix.
- **Key points:** Includes `gtk-test-foreground-symbolic.svg` with `xml-stripblanks`.
- **Deps/risks/study:** Required for resource-backed icon tests; wrong prefix/path breaks lookups.

### `sources/desktop/gtk/testsuite/reftests/repeating-radial-gradient-at-beginning.css`
- **Purpose/role:** Verifies `repeating-radial-gradient()` behavior when first stop is explicit (`red 50%`).
- **Key points:** Test uses repeating radial background; reference overlays non-repeating radial center patch plus repeating layer.
- **Deps/risks/study:** Sensitive to gradient stop interpolation/tiling edge rules.

### `sources/desktop/gtk/testsuite/reftests/repeating-radial-gradient-at-beginning.ref.ui`
- **Purpose/role:** Reference window for gradient composition.
- **Key points:** 64×32 undecorated window named `reference`.
- **Deps/risks/study:** CSS-driven visual equivalence baseline.

### `sources/desktop/gtk/testsuite/reftests/repeating-radial-gradient-at-beginning.ui`
- **Purpose/role:** Test window for native repeating radial gradient draw.
- **Key points:** Same dimensions as reference, no name/class.
- **Deps/risks/study:** Any diff should isolate gradient shader/parser behavior.

### `sources/desktop/gtk/testsuite/reftests/reset-to-defaults.css`
- **Purpose/role:** Theme-neutralizer imported by many CSS tests.
- **Key points:** Universal `all: unset`.
- **Deps/risks/study:** Essential to reduce theme variance; broad reset can make tests brittle if default inheritance assumptions shift.

### `sources/desktop/gtk/testsuite/reftests/revealer-extra-size.ref.ui`
- **Purpose/role:** Reference layout without revealer wrapper.
- **Key points:** 400×300 window with plain “Hello World” label.
- **Deps/risks/study:** Baseline for “revealer should not add extra size.”

### `sources/desktop/gtk/testsuite/reftests/revealer-extra-size.ui`
- **Purpose/role:** Test size contribution of `GtkRevealer`.
- **Key points:** Revealer `transition_type=none`, `reveal_child=1` wrapping same label.
- **Deps/risks/study:** Ensures wrapper does not alter preferred/min size unexpectedly.

### `sources/desktop/gtk/testsuite/reftests/revealer-wrappable-contents.ref.ui`
- **Purpose/role:** Reference for wrappable label sizing/alignment.
- **Key points:** Label `wrap=1`, `valign=start`; window default 300×200.
- **Deps/risks/study:** Baseline for comparing revealer-wrapped wrapped text behavior.

### `sources/desktop/gtk/testsuite/reftests/revealer-wrappable-contents.ui`
- **Purpose/role:** Test same content inside revealer.
- **Key points:** Revealer has `valign=start`, transition none, child wrap label.
- **Deps/risks/study:** Guards against wrap measurement differences through revealer.

### `sources/desktop/gtk/testsuite/reftests/rotated-layout.ref.ui`
- **Purpose/role:** Reference grid placement for two labels.
- **Key points:** Labels at `(0,1)` and `(1,0)`.
- **Deps/risks/study:** Essentially layout-order invariance check vs test scene.

### `sources/desktop/gtk/testsuite/reftests/rotated-layout.ui`
- **Purpose/role:** Test same final grid layout with opposite child declaration order.
- **Key points:** Layout properties match reference coordinates.
- **Deps/risks/study:** Validates layout determined by attach properties, not XML child order.

### `sources/desktop/gtk/testsuite/reftests/separator-size.css`
- **Purpose/role:** Removes notebook background interference for separator sizing test.
- **Key points:** `notebook, notebook stack { background: none; }`.
- **Deps/risks/study:** Prevents style noise when comparing separators and images.

### `sources/desktop/gtk/testsuite/reftests/separator-size.ref.ui`
- **Purpose/role:** Reference with explicitly placed `GtkSeparator` widgets around images.
- **Key points:** Grid placing four images + four separators directly.
- **Deps/risks/study:** Serves as manual expected geometry for more complex test composition.

### `sources/desktop/gtk/testsuite/reftests/separator-size.ui`
- **Purpose/role:** Test separator thickness/allocation inside boxes and notebook internals.
- **Key points:** Mixed horizontal/vertical boxes, separators, hidden-tab notebook with extra separator children.
- **Deps/risks/study:** Relies on container sizing rules; can detect regressions in separator natural/min sizes or notebook child handling.

### `sources/desktop/gtk/testsuite/reftests/set-default-direction.c`
- **Purpose/role:** Helper callbacks for directionality/stateful reftests.
- **Key points:** Exports functions to set/switch global default text direction, toggle widget direction, and swap window child.
- **Deps/risks/study:** Mutates global GTK direction state; if cleanup callback fails, later tests can be contaminated.

### `sources/desktop/gtk/testsuite/reftests/set-default-direction.ref.ui`
- **Purpose/role:** Reference sequence controlling direction switch timing and child swap.
- **Key points:** Signals on `realize`, `map`, `destroy` call `reftest:*` handlers with `after=yes` where needed.
- **Deps/risks/study:** Exercises builder module callback resolution plus lifecycle ordering.

### `sources/desktop/gtk/testsuite/reftests/set-default-direction.ui`
- **Purpose/role:** Test variant with simpler signal hookup.
- **Key points:** Switches default direction on `map` and `destroy`; initial child is `go-next` image.
- **Deps/risks/study:** Compares timing effects versus reference that also swaps child after map.

### `sources/desktop/gtk/testsuite/reftests/shadow-clip-rounding.css`
- **Purpose/role:** Precision/rounding regression test for box-shadow clipping.
- **Key points:** Imports reset; `.test` uses `0.99999px` offset vs `.reference` `1px`.
- **Deps/risks/study:** Catches float rounding differences in render pipeline.

### `sources/desktop/gtk/testsuite/reftests/shadow-clip-rounding.ref.ui`
- **Purpose/role:** Reference widget with class `reference`.
- **Key points:** Centered label “X” in 100×100 window.
- **Deps/risks/study:** Paired with `.ui` class `test` for near-equal rendering assertion.

### `sources/desktop/gtk/testsuite/reftests/shadow-clip-rounding.ui`
- **Purpose/role:** Test widget with class `test`.
- **Key points:** Same geometry/content as reference.
- **Deps/risks/study:** Differences isolate subpixel shadow rounding behavior.

### `sources/desktop/gtk/testsuite/reftests/shorthand-entry-border.css`
- **Purpose/role:** Validates CSS shorthand expansion/override semantics for border widths.
- **Key points:** Starts with `widget` right border 5; `entry border-width: 10px 20px`; then explicit left/right 10; `#reference border-width:10`.
- **Deps/risks/study:** Ensures longhand overrides shorthand correctly and inheritance/specificity resolve as expected.

### `sources/desktop/gtk/testsuite/reftests/shorthand-entry-border.ref.ui`
- **Purpose/role:** Reference entry with explicit `name=reference`.
- **Key points:** Single `GtkEntry` in undecorated window.
- **Deps/risks/study:** Represents expected final border after shorthand/longhand resolution.

### `sources/desktop/gtk/testsuite/reftests/shorthand-entry-border.ui`
- **Purpose/role:** Test entry without ID-specific fallback.
- **Key points:** Plain `GtkEntry`.
- **Deps/risks/study:** Compared against reference to detect parser/cascade regressions.

### `sources/desktop/gtk/testsuite/reftests/sibling-pseudoclasses.css`
- **Purpose/role:** Tests adjacent sibling combinator with pseudo-class state.
- **Key points:** `:checked + * { color: tomato; }`.
- **Deps/risks/study:** Requires a UI where a checked widget immediately precedes target sibling; high value for selector engine correctness around stateful adjacency.

