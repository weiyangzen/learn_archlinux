# Research: sources/desktop/gtk/testsuite/reftests/label-max-width-chars-and-halign-and-infinite-width.ref.ui

Source group: `group-010785-e4d4efe4df8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/reftests/gridlayout-invisible-child.ref.ui`
- **Purpose:** Reference render for grid layout when only visible labels are present.
- **Key config/symbols:** `GtkGrid` with `label1` at column 0 and `label3` at column 2.
- **Dependencies/integration:** Used as `.ref.ui` baseline for `gridlayout-invisible-child.ui` in `gtk-reftest`.
- **Risks/study notes:** Baseline assumes invisible children should not reserve layout space.

### `sources/desktop/gtk/testsuite/reftests/gridlayout-invisible-child.ui`
- **Purpose:** Test that an invisible grid child does not affect spacing/placement.
- **Key config/symbols:** Adds `label2` (`visible=0`) in column 1 between “Hello” and “World”.
- **Dependencies/integration:** Compared to `.ref.ui`; validates `GtkGrid` size allocation behavior.
- **Risks/study notes:** Regression risk in layout code that still accounts for hidden children.

### `sources/desktop/gtk/testsuite/reftests/gtk-icontheme-sizing.css`
- **Purpose:** Applies icon-theme image via CSS background.
- **Key config/symbols:** `background-image: -gtk-icontheme("pan-down-symbolic")`.
- **Dependencies/integration:** Applied to `gtk-icontheme-sizing.ui` by test harness auto-loading `.css`.
- **Risks/study notes:** Sensitive to icon theme lookup/render size behavior.

### `sources/desktop/gtk/testsuite/reftests/gtk-icontheme-sizing.ref.ui`
- **Purpose:** Reference for icon rendering size.
- **Key config/symbols:** `GtkImage` with `icon_name=pan-down-symbolic`, `pixel_size=100`.
- **Dependencies/integration:** Baseline equivalent to CSS-themed icon background case.
- **Risks/study notes:** Verifies CSS icon source resolves to same effective sizing as `GtkImage`.

### `sources/desktop/gtk/testsuite/reftests/gtk-icontheme-sizing.ui`
- **Purpose:** Test UI that relies on CSS icon background sizing.
- **Key config/symbols:** `GtkWindow` fixed `100x100`, child `GtkBox` placeholder.
- **Dependencies/integration:** Visual content comes entirely from companion CSS.
- **Risks/study notes:** Empty widget trees depend on style engine painting paths.

### `sources/desktop/gtk/testsuite/reftests/gtk-image-effect-inherit.css`
- **Purpose:** Tests inherited/per-child icon filters.
- **Key config/symbols:** `-gtk-icon-filter: none / brightness(1.2) / opacity(0.5)` via `:nth-child`.
- **Dependencies/integration:** Targets box children in `gtk-image-effect-inherit.ui`.
- **Risks/study notes:** Selector matching and filter inheritance order are critical.

### `sources/desktop/gtk/testsuite/reftests/gtk-image-effect-inherit.ref.ui`
- **Purpose:** Reference for icon filter inheritance test.
- **Key config/symbols:** Flat `GtkBox` with three `GtkImage` children (`dialog-error`).
- **Dependencies/integration:** Baseline for nested-grid version in test UI.
- **Risks/study notes:** Expects nested containers not to alter final filtered output.

### `sources/desktop/gtk/testsuite/reftests/gtk-image-effect-inherit.ui`
- **Purpose:** Exercises icon filter behavior through nested container hierarchy.
- **Key config/symbols:** `GtkBox` -> three `GtkGrid`s -> one `GtkImage` each.
- **Dependencies/integration:** CSS applies at box-child level; compared to flat ref.
- **Risks/study notes:** Regressions likely in CSS node hierarchy/filter propagation.

### `sources/desktop/gtk/testsuite/reftests/gtk-reftest.c`
- **Purpose:** Main reftest runner: discovers tests, snapshots UIs, compares against references.
- **Key config/symbols:**
  - CLI: `--output`, `--directory`, `--direction`, `--compare-with`, TAP detection.
  - Core flow: load extra `.css`, snapshot `.ui`, load `.ref.ui` or external `.out.png`, compare textures, write `.out/.ref/.diff` artifacts.
  - Test enumeration excludes `.ref.ui`, sorts filenames, registers with `g_test_add_vtable`.
  - Logging: custom writer optionally appends backtraces on critical logs.
- **Dependencies/integration:** Uses internal helpers (`reftest-compare`, `reftest-snapshot`, `reftest-module`) + GTK/GDK/GLib test framework.
- **Risks/study notes:**  
  - Snapshot determinism relies on controlled settings (`gtk-cursor-blink`, cwd, env).  
  - CSS provider priority forced to `G_MAXUINT` can mask normal cascade behavior (intentional for tests).  
  - Null reference path handled by creating 1x1 transparent texture, then failing test.

### `sources/desktop/gtk/testsuite/reftests/gtk-reftest.h`
- **Purpose:** Exposes reftest helper symbols to UI signal handlers.
- **Key config/symbols:** `reftest_inhibit_snapshot()`, `reftest_uninhibit_snapshot()`, `G_MODULE_EXPORT`.
- **Dependencies/integration:** Consumed by module-loaded helper code and builder signal callbacks.
- **Risks/study notes:** ABI/name stability matters because handlers are string-resolved at runtime.

### `sources/desktop/gtk/testsuite/reftests/gtk-test-foreground-symbolic.svg`
- **Purpose:** Symbolic SVG fixture using CSS class-driven fill.
- **Key config/symbols:** `rect` with `class='foreground-fill'`.
- **Dependencies/integration:** Used by icon/symbolic-color tests (not shown here directly).
- **Risks/study notes:** Symbolic rendering depends on style-class color mapping.

### `sources/desktop/gtk/testsuite/reftests/hbox-with-ellipsizing-label.ref.ui`
- **Purpose:** Baseline: plain label in box.
- **Key config/symbols:** `GtkLabel` text `Hello World` without ellipsize.
- **Dependencies/integration:** Compared against ellipsize-enabled variant.
- **Risks/study notes:** Ensures ellipsize doesn’t alter rendering when no clipping needed.

### `sources/desktop/gtk/testsuite/reftests/hbox-with-ellipsizing-label.ui`
- **Purpose:** Tests no-op ellipsize behavior.
- **Key config/symbols:** `ellipsize=end` on label.
- **Dependencies/integration:** Should match reference visually.
- **Risks/study notes:** False positives if font metrics/size negotiation changes unexpectedly.

### `sources/desktop/gtk/testsuite/reftests/hbox-with-ellipsizing-wrapping-label.ref.ui`
- **Purpose:** Baseline for wrapping label test.
- **Key config/symbols:** `wrap=True`, `wrap-mode=char`.
- **Dependencies/integration:** Reference for wrapping+ellipsize combo case.
- **Risks/study notes:** Captures expected behavior when wrap is active.

### `sources/desktop/gtk/testsuite/reftests/hbox-with-ellipsizing-wrapping-label.ui`
- **Purpose:** Tests interaction of `ellipsize=end` with wrapping.
- **Key config/symbols:** Same as ref plus ellipsize.
- **Dependencies/integration:** Should render like reference in this scenario.
- **Risks/study notes:** Regression target: wrap/ellipsize precedence logic.

### `sources/desktop/gtk/testsuite/reftests/icon-effect-missing.css`
- **Purpose:** Applies icon filters across children to missing-icon fallback.
- **Key config/symbols:** global `-gtk-icon-filter:none`, then child 2 opacity, child 3 brightness.
- **Dependencies/integration:** Works with `icon-effect-missing.ui`.
- **Risks/study notes:** Confirms fallback icon goes through same filter pipeline.

### `sources/desktop/gtk/testsuite/reftests/icon-effect-missing.ref.ui`
- **Purpose:** Reference with explicit `image-missing` icon.
- **Key config/symbols:** Three `GtkImage` nodes using `image-missing`.
- **Dependencies/integration:** Baseline for invalid-icon-name UI.
- **Risks/study notes:** Assumes invalid names resolve to same missing-image glyph.

### `sources/desktop/gtk/testsuite/reftests/icon-effect-missing.ui`
- **Purpose:** Tests missing icon fallback + CSS effects.
- **Key config/symbols:** Invalid icon name `deine-mudda-gibs-hier-nich` on three images.
- **Dependencies/integration:** Compared against explicit missing-icon ref.
- **Risks/study notes:** Locale/theme-specific missing-icon differences can destabilize tests.

### `sources/desktop/gtk/testsuite/reftests/icon-shadow-no-transform.css`
- **Purpose:** Tests icon shadow semantics when transforms are applied.
- **Key config/symbols:** global icon source/scale/shadow; `#transformed` adds rotation.
- **Dependencies/integration:** Used with check button styled class `transformed`.
- **Risks/study notes:** Ensures shadow placement isn’t incorrectly transformed.

### `sources/desktop/gtk/testsuite/reftests/icon-shadow-no-transform.ref.ui`
- **Purpose:** Reference for icon-shadow transform test.
- **Key config/symbols:** Plain `GtkCheckButton`.
- **Dependencies/integration:** Baseline compared with transformed class variant.
- **Risks/study notes:** Expected visual equivalence under tested condition.

### `sources/desktop/gtk/testsuite/reftests/icon-shadow-no-transform.ui`
- **Purpose:** Variant applying `transformed` style class.
- **Key config/symbols:** `GtkCheckButton` with class `transformed`.
- **Dependencies/integration:** CSS changes icon transform, expected to match ref.
- **Risks/study notes:** Catches transform-shadow composition bugs.

### `sources/desktop/gtk/testsuite/reftests/icon-style-basics.css`
- **Purpose:** Verifies icon style forcing (requested/regular/symbolic).
- **Key config/symbols:** `-gtk-icon-style` default and `.regular`/`.symbolic` overrides.
- **Dependencies/integration:** Drives a large matrix in paired UI files.
- **Risks/study notes:** Tests style resolution across widget and cell renderer paths.

### `sources/desktop/gtk/testsuite/reftests/icon-style-basics.ref.ui`
- **Purpose:** Reference matrix of expected icon-style outcomes.
- **Key config/symbols:** Large grid combining `icon_name`, `gicon`, `GtkTreeView` + `GtkCellRendererPixbuf`.
- **Dependencies/integration:** Baseline against class-decorated test UI.
- **Risks/study notes:** High coverage; fragile if themed icons differ across environments.

### `sources/desktop/gtk/testsuite/reftests/icon-style-basics.ui`
- **Purpose:** Applies `.regular`/`.symbolic` classes across same matrix.
- **Key config/symbols:** Mirrors ref structure, adding style classes on images/treeviews.
- **Dependencies/integration:** CSS-controlled mode switches validated by snapshot diff.
- **Risks/study notes:** Good for regressions in style propagation to embedded cell renderers.

### `sources/desktop/gtk/testsuite/reftests/icon-vfuncs.css`
- **Purpose:** Forces icon source/color/size to test widget icon drawing vfunc consistency.
- **Key config/symbols:** global `-gtk-icon-source`, `color: lime`, min size, `font-size:20px`.
- **Dependencies/integration:** Paired with controls that render icons internally (`GtkCheckButton`, `GtkExpander`).
- **Risks/study notes:** Any widget-specific icon draw path bypassing CSS becomes visible.

### `sources/desktop/gtk/testsuite/reftests/icon-vfuncs.ref.ui`
- **Purpose:** Reference using plain fixed-size `GtkImage` widgets.
- **Key config/symbols:** five centered `GtkImage` nodes with explicit 16x16 requests.
- **Dependencies/integration:** Baseline for mixed-widget icon render in test UI.
- **Risks/study notes:** Verifies internal widget icons render equivalent to image widgets.

### `sources/desktop/gtk/testsuite/reftests/icon-vfuncs.ui`
- **Purpose:** Tests icon rendering in different widgets’ internal icon vfuncs.
- **Key config/symbols:** `GtkImage`, two `GtkCheckButton`s, another `GtkImage`, `GtkExpander`.
- **Dependencies/integration:** Compared against uniform-image reference.
- **Risks/study notes:** Regressions likely in CSS style application inside compound widgets.

### `sources/desktop/gtk/testsuite/reftests/iconview-empty.css`
- **Purpose:** Paints backgrounds for empty `GtkIconView`/`GtkPicture`.
- **Key config/symbols:** blue background for `iconview, picture`.
- **Dependencies/integration:** Used to compare empty iconview allocation against explicit picture placeholders.
- **Risks/study notes:** Makes empty-widget extents visually detectable.

### `sources/desktop/gtk/testsuite/reftests/iconview-empty.ref.ui`
- **Purpose:** Reference grid built from `GtkPicture` placeholders sized 0 or 10.
- **Key config/symbols:** 4x4 grid with different request sizes mimicking iconview combinations.
- **Dependencies/integration:** Baseline for iconview sizing/margin/padding matrix.
- **Risks/study notes:** Tests precise empty-size behavior under spacing/padding variations.

### `sources/desktop/gtk/testsuite/reftests/iconview-empty.ui`
- **Purpose:** Exhaustive matrix of empty `GtkIconView` configuration combinations.
- **Key config/symbols:** varying `column-spacing`, `row-spacing`, `item-padding`, `margin`, `columns`.
- **Dependencies/integration:** Compared to picture-based geometric reference.
- **Risks/study notes:** Good detector for regressions in legacy icon view measurement.

### `sources/desktop/gtk/testsuite/reftests/image-compare.c`
- **Purpose:** CLI utility to compare two images via reftest diff logic.
- **Key config/symbols:** options `--output`, `--quiet`; returns `1` when different.
- **Dependencies/integration:** Uses `reftest_compare_textures`; built by Meson for tooling/debug.
- **Risks/study notes:** Error paths exit immediately; typo in output message (“witten”) is harmless but visible.

### `sources/desktop/gtk/testsuite/reftests/image-icon-name-use-fallback.ref.ui`
- **Purpose:** Reference with valid icon + fallback enabled.
- **Key config/symbols:** `icon_name=edit-delete`, `use_fallback=1`.
- **Dependencies/integration:** Baseline for invalid-name fallback behavior.
- **Risks/study notes:** Confirms fallback selection path reaches expected icon.

### `sources/desktop/gtk/testsuite/reftests/image-icon-name-use-fallback.ui`
- **Purpose:** Tests `use_fallback` for unresolved icon name.
- **Key config/symbols:** invalid `icon_name`, `use_fallback=1`.
- **Dependencies/integration:** Should match reference icon output.
- **Risks/study notes:** Theme and fallback chain changes can affect determinism.

### `sources/desktop/gtk/testsuite/reftests/image-icon-shadow-clipping.css`
- **Purpose:** Exercises large icon shadow clipping behavior.
- **Key config/symbols:** `image { -gtk-icon-shadow: 20px 20px tomato; }`
- **Dependencies/integration:** Applied to centered image in test UI.
- **Risks/study notes:** Intended to catch clipped shadows due to wrong bounds.

### `sources/desktop/gtk/testsuite/reftests/image-icon-shadow-clipping.ref.ui`
- **Purpose:** Reference for shadow clipping test.
- **Key config/symbols:** direct `GtkImage` in `100x100` undecorated window.
- **Dependencies/integration:** Baseline for centered-in-box variant.
- **Risks/study notes:** Expects container nesting not to alter shadow clipping.

### `sources/desktop/gtk/testsuite/reftests/image-icon-shadow-clipping.ui`
- **Purpose:** Variant with centered `GtkBox` wrapping the image.
- **Key config/symbols:** vertical centered box containing icon.
- **Dependencies/integration:** Compared to direct-image reference.
- **Risks/study notes:** Detects clip changes caused by intermediate containers.

### `sources/desktop/gtk/testsuite/reftests/image-load-from-file.css`
- **Purpose:** Builds visual reference surfaces via CSS backgrounds.
- **Key config/symbols:** `#reference1` lime fill; `#reference2` marble background image.
- **Dependencies/integration:** Used to compare file/paintable loading behavior.
- **Risks/study notes:** Asset path resolution must align with test cwd setup.

### `sources/desktop/gtk/testsuite/reftests/image-load-from-file.ref.ui`
- **Purpose:** Reference matching expected appearance of loaded image files.
- **Key config/symbols:** named widgets `reference1`, `reference2`; fixed 384x384 picture.
- **Dependencies/integration:** Baseline against explicit `file`/`paintable` loading UI.
- **Risks/study notes:** Validates size negotiation and painting for loaded paintables.

### `sources/desktop/gtk/testsuite/reftests/image-load-from-file.ui`
- **Purpose:** Tests direct file-backed image/picture properties.
- **Key config/symbols:** `GtkImage.file=green-20x20.png`, `GtkPicture.paintable=marble.png`.
- **Dependencies/integration:** Compared to CSS-based reference.
- **Risks/study notes:** Relative-path asset loading depends on harness `chdir(basedir)`.

### `sources/desktop/gtk/testsuite/reftests/image-sizing.ref.ui`
- **Purpose:** Reference for image alignment/sizing in a fixed window.
- **Key config/symbols:** centered `GtkImage` with `paintable=green-200x200.png`.
- **Dependencies/integration:** Baseline against same image without explicit align props.
- **Risks/study notes:** Ensures default alignment behavior matches intended center case here.

### `sources/desktop/gtk/testsuite/reftests/image-sizing.ui`
- **Purpose:** Tests default image placement/sizing behavior.
- **Key config/symbols:** `GtkImage` with paintable only.
- **Dependencies/integration:** Compared to centered reference.
- **Risks/study notes:** Catches regressions in default halign/valign/image measurement.

### `sources/desktop/gtk/testsuite/reftests/inscription-markup.ref.ui`
- **Purpose:** Reference rendering rich text markup via `GtkLabel`.
- **Key config/symbols:** huge Pango markup coverage: size, style, weight, color, underline/overline, hyphenation, transforms, line-height.
- **Dependencies/integration:** Baseline for `GtkInscription` markup parity.
- **Risks/study notes:** Highly sensitive to text shaping, font availability, and Pango behavior.

### `sources/desktop/gtk/testsuite/reftests/inscription-markup.ui`
- **Purpose:** Tests `GtkInscription.markup` equivalence to label markup rendering.
- **Key config/symbols:** same markup payload as ref, in `GtkInscription`.
- **Dependencies/integration:** Direct functional parity check for newer text widget.
- **Risks/study notes:** Good regression detector for unsupported markup attributes.

### `sources/desktop/gtk/testsuite/reftests/inscription-overflow-multiline.ref.ui`
- **Purpose:** Reference for multiline overflow behaviors.
- **Key config/symbols:** Uses `GtkLabel` with wrap + `lines=2` and ellipsize start/middle/end; clip case modeled with overlay clipping.
- **Dependencies/integration:** Baseline for `GtkInscription.text-overflow` + `nat-lines`.
- **Risks/study notes:** Complex mapping from inscription overflow modes to label behavior.

### `sources/desktop/gtk/testsuite/reftests/inscription-overflow-multiline.ui`
- **Purpose:** Tests multiline `GtkInscription` overflow modes.
- **Key config/symbols:** `text-overflow` set to `clip`, `ellipsize-start`, `ellipsize-middle`, `ellipsize-end`; `nat-lines=2`.
- **Dependencies/integration:** Compared against label-based reference.
- **Risks/study notes:** Edge cases around clip overlay and line-count semantics.

### `sources/desktop/gtk/testsuite/reftests/inscription-overflow-yalign.ref.ui`
- **Purpose:** Reference for overflow + vertical alignment behavior.
- **Key config/symbols:** homogeneous vertical box; inscription items with `yalign=0.0`; header label fixes row height.
- **Dependencies/integration:** Baseline for default-yalign test UI.
- **Risks/study notes:** Ensures top alignment under clipped/ellipsized overflow.

### `sources/desktop/gtk/testsuite/reftests/inscription-overflow-yalign.ui`
- **Purpose:** Tests default `yalign` behavior for overflowed inscriptions.
- **Key config/symbols:** same text-overflow variants, no explicit `yalign`.
- **Dependencies/integration:** Should match ref with `yalign=0.0`.
- **Risks/study notes:** Detects default yalign regressions in overflow paths.

### `sources/desktop/gtk/testsuite/reftests/inscription-overflow.ref.ui`
- **Purpose:** Reference for single-line overflow modes.
- **Key config/symbols:** `GtkLabel` clip modeled via overlay; explicit `ellipsize` start/middle/end.
- **Dependencies/integration:** Baseline for inscription overflow API.
- **Risks/study notes:** Validates mapping from inscription modes to historical label semantics.

### `sources/desktop/gtk/testsuite/reftests/inscription-overflow.ui`
- **Purpose:** Tests `GtkInscription.text-overflow` for clip/ellipsize modes.
- **Key config/symbols:** four inscriptions with long text and different overflow values.
- **Dependencies/integration:** Compared to label-based reference.
- **Risks/study notes:** Breakage indicates divergence in text truncation logic.

### `sources/desktop/gtk/testsuite/reftests/inscription-xalign-rtl.ref.ui`
- **Purpose:** Reference for xalign behavior in RTL context.
- **Key config/symbols:** five `GtkInscription` widgets, xalign 0.0..1.0, mixed Hebrew/English text.
- **Dependencies/integration:** Baseline for runtime direction-switch test UI.
- **Risks/study notes:** Bidirectional text alignment bugs are common and subtle.

### `sources/desktop/gtk/testsuite/reftests/inscription-xalign-rtl.ui`
- **Purpose:** Tests inscription xalign under forced RTL direction.
- **Key config/symbols:** map/destroy signals call reftest handlers to set/reset default direction.
- **Dependencies/integration:** Requires helper module symbols (`set_default_direction_*`).
- **Risks/study notes:** Direction global state can leak between tests if handler fails.

### `sources/desktop/gtk/testsuite/reftests/inscription-xalign.ref.ui`
- **Purpose:** Reference for LTR xalign behavior.
- **Key config/symbols:** `GtkLabel` rows with left/center/right justification matching xalign.
- **Dependencies/integration:** Baseline for inscription xalign in normal direction.
- **Risks/study notes:** Align/justify mapping assumptions are explicit in reference.

### `sources/desktop/gtk/testsuite/reftests/inscription-xalign.ui`
- **Purpose:** Tests `GtkInscription.xalign` with wrapped two-line text.
- **Key config/symbols:** xalign values 0, 0.5, 1 with `min-lines=2`.
- **Dependencies/integration:** Compared against label equivalents.
- **Risks/study notes:** Helps catch mismatch between justification and alignment implementation.

### `sources/desktop/gtk/testsuite/reftests/label-attribute-preference.css`
- **Purpose:** Defines link/visited colors.
- **Key config/symbols:** `:link, :visited { color: blue; }`
- **Dependencies/integration:** Combined with label markup + manual attributes.
- **Risks/study notes:** Used to verify precedence between CSS and text attributes.

### `sources/desktop/gtk/testsuite/reftests/label-attribute-preference.ref.ui`
- **Purpose:** Explicit expected attributed text output.
- **Key config/symbols:** many `foreground` spans + underline ranges.
- **Dependencies/integration:** Baseline for markup-plus-attributes test.
- **Risks/study notes:** Range indices are brittle if text changes.

### `sources/desktop/gtk/testsuite/reftests/label-attribute-preference.ui`
- **Purpose:** Tests precedence between Pango attributes, markup colors, and link styling.
- **Key config/symbols:** `use-markup=1`, hyperlink markup, plus explicit `<attributes>`.
- **Dependencies/integration:** Compared to fully normalized reference attributes.
- **Risks/study notes:** Great regression target for attribute merge order.

### `sources/desktop/gtk/testsuite/reftests/label-background.css`
- **Purpose:** Tests label background painting and overdraw.
- **Key config/symbols:** window darkred, box red, label green; comments note parent colors should be hidden.
- **Dependencies/integration:** Paired with two-label box collapsing to one-label reference.
- **Risks/study notes:** Included in Meson `xfails` due to known positioning assumptions.

### `sources/desktop/gtk/testsuite/reftests/label-background.ref.ui`
- **Purpose:** Reference with a single label “Hello World!”.
- **Key config/symbols:** undecorated window, one label.
- **Dependencies/integration:** Baseline for split-label + container variant.
- **Risks/study notes:** Assumes identical glyph output composition.

### `sources/desktop/gtk/testsuite/reftests/label-background.ui`
- **Purpose:** Tests background compositing with labels inside box.
- **Key config/symbols:** two labels “Hello ” + “World!”.
- **Dependencies/integration:** CSS backgrounds stress parent/child paint order.
- **Risks/study notes:** Off-by-subpixel text placement can cause diff noise.

### `sources/desktop/gtk/testsuite/reftests/label-box-shadow-clip.css`
- **Purpose:** Compares box-shadow border-like stroke to real border.
- **Key config/symbols:** `.test { box-shadow: 0 0 0 1px red; }`, `.reference { border: 1px solid red; }`
- **Dependencies/integration:** Used by test/ref UIs with same centered label.
- **Risks/study notes:** Detects clipping mismatch of box-shadow stroke.

### `sources/desktop/gtk/testsuite/reftests/label-box-shadow-clip.ref.ui`
- **Purpose:** Border-based visual reference.
- **Key config/symbols:** centered label class `reference` in fixed 100x100 window.
- **Dependencies/integration:** Baseline for box-shadow variant.
- **Risks/study notes:** Border expected to match synthetic shadow exactly.

### `sources/desktop/gtk/testsuite/reftests/label-box-shadow-clip.ui`
- **Purpose:** Box-shadow implementation under test.
- **Key config/symbols:** centered label class `test`.
- **Dependencies/integration:** Compared to border reference.
- **Risks/study notes:** Subtle rasterization differences are the target.

### `sources/desktop/gtk/testsuite/reftests/label-clipping.css`
- **Purpose:** Stress text clipping with large italic font.
- **Key config/symbols:** `font-size:40px; font-style:italic`.
- **Dependencies/integration:** Applied to centered-box variant.
- **Risks/study notes:** Italic overhang clipping regressions are common.

### `sources/desktop/gtk/testsuite/reftests/label-clipping.ref.ui`
- **Purpose:** Reference direct label rendering.
- **Key config/symbols:** large window width, label text `fffffffff`.
- **Dependencies/integration:** Baseline for nested-box test.
- **Risks/study notes:** Expected same clip bounds with or without extra container.

### `sources/desktop/gtk/testsuite/reftests/label-clipping.ui`
- **Purpose:** Tests clipping when label is wrapped in centered box.
- **Key config/symbols:** vertical centered `GtkBox` containing same label.
- **Dependencies/integration:** Compared to direct label reference.
- **Risks/study notes:** Container clip propagation bugs show here.

### `sources/desktop/gtk/testsuite/reftests/label-ellipsize-small.ref.ui`
- **Purpose:** Baseline single-character label.
- **Key config/symbols:** text `d`.
- **Dependencies/integration:** Reference for ellipsize-small test.
- **Risks/study notes:** Ensures ellipsize is no-op for trivial text.

### `sources/desktop/gtk/testsuite/reftests/label-ellipsize-small.ui`
- **Purpose:** Tests ellipsize with minimal content.
- **Key config/symbols:** `ellipsize=end` on label `d`.
- **Dependencies/integration:** Should equal reference.
- **Risks/study notes:** Guards against accidental replacement with ellipsis glyph.

### `sources/desktop/gtk/testsuite/reftests/label-ellipsize-with-big.ref.ui`
- **Purpose:** Reference for markup + ellipsize with leading space.
- **Key config/symbols:** `use_markup=1`, `<big><b>...`, leading space preserved.
- **Dependencies/integration:** Same as UI; exists to pin parser/layout stability.
- **Risks/study notes:** Leading whitespace handling is key.

### `sources/desktop/gtk/testsuite/reftests/label-ellipsize-with-big.ui`
- **Purpose:** Test file for same scenario (effectively identity check).
- **Key config/symbols:** identical to ref.
- **Dependencies/integration:** Useful for catching non-deterministic rendering paths.
- **Risks/study notes:** Low semantic delta; acts as regression sentinel.

### `sources/desktop/gtk/testsuite/reftests/label-fonts.css`
- **Purpose:** Tests font-family fallback list behavior.
- **Key config/symbols:** `nonexisting,Sans` vs `Sans`.
- **Dependencies/integration:** Targeted by named label IDs in UI/ref.
- **Risks/study notes:** Requires predictable fallback to `Sans`.

### `sources/desktop/gtk/testsuite/reftests/label-fonts.ref.ui`
- **Purpose:** Reference explicitly using `Sans` selector name.
- **Key config/symbols:** label named `reference`.
- **Dependencies/integration:** Baseline for fallback family case.
- **Risks/study notes:** Font availability differences can destabilize output.

### `sources/desktop/gtk/testsuite/reftests/label-fonts.ui`
- **Purpose:** Tests fallback from missing primary family.
- **Key config/symbols:** label named `label` -> CSS `nonexisting,Sans`.
- **Dependencies/integration:** Compared to `Sans` reference.
- **Risks/study notes:** Detects fallback chain regressions.

### `sources/desktop/gtk/testsuite/reftests/label-huge-max-width-chars.ref.ui`
- **Purpose:** Reference for large `max-width-chars` no-op.
- **Key config/symbols:** plain label `Hello World`.
- **Dependencies/integration:** Baseline against `max-width-chars=1000`.
- **Risks/study notes:** Large constraints should not force wrapping/shrink.

### `sources/desktop/gtk/testsuite/reftests/label-huge-max-width-chars.ui`
- **Purpose:** Tests oversized `max-width-chars` behavior.
- **Key config/symbols:** `max-width-chars=1000`.
- **Dependencies/integration:** Should match ref.
- **Risks/study notes:** Catches incorrect width hint clamping.

### `sources/desktop/gtk/testsuite/reftests/label-max-width-chars-and-halign-and-infinite-width.ref.ui`
- **Purpose:** Reference for wrap/max-width/halign interaction.
- **Key config/symbols:** start/end alignment, xalign 0, monospace attributes.
- **Dependencies/integration:** Baseline for wrapped `max-width-chars=4` variant.
- **Risks/study notes:** Geometry-sensitive; tests infinite width handling logic.

### `sources/desktop/gtk/testsuite/reftests/label-max-width-chars-and-halign-and-infinite-width.ui`
- **Purpose:** Tests max width chars with wrapping and start alignment.
- **Key config/symbols:** `wrap=1`, `max-width-chars=4`, halign start.
- **Dependencies/integration:** Compared to unwrapped reference layout.
- **Risks/study notes:** Important for request/natural size negotiation corner cases.

### `sources/desktop/gtk/testsuite/reftests/label-overdraw-horizontal.ref.ui`
- **Purpose:** Reference for italic horizontal overdraw containment.
- **Key config/symbols:** width-request 100, italic attribute, xalign 0.
- **Dependencies/integration:** Baseline against explicit halign version.
- **Risks/study notes:** Checks left-edge clipping with italic overhang.

### `sources/desktop/gtk/testsuite/reftests/label-overdraw-horizontal.ui`
- **Purpose:** Tests whether `halign=start` changes clipping behavior.
- **Key config/symbols:** same content + `halign=start`.
- **Dependencies/integration:** Should match reference.
- **Risks/study notes:** Targeted at horizontal overdraw bugs.

### `sources/desktop/gtk/testsuite/reftests/label-overdraw-vertical.ref.ui`
- **Purpose:** Reference for vertical overdraw/combining marks handling.
- **Key config/symbols:** text with stacked combining low lines and trailing newline.
- **Dependencies/integration:** Baseline for no-trailing-newline variant.
- **Risks/study notes:** Combining marks can trigger clip bound errors.

### `sources/desktop/gtk/testsuite/reftests/label-overdraw-vertical.ui`
- **Purpose:** Tests vertical clipping with combining marks.
- **Key config/symbols:** same glyph string without terminal newline.
- **Dependencies/integration:** Compared against ref.
- **Risks/study notes:** Newline handling differences should not alter top-aligned rendering unexpectedly.

### `sources/desktop/gtk/testsuite/reftests/label-shadows.css`
- **Purpose:** Tests text-shadow transform clipping/position.
- **Key config/symbols:** default `text-shadow:1px 1px red`; `.no-shadow` override.
- **Dependencies/integration:** Used with rotated/transformed label matrices.
- **Risks/study notes:** Designed to detect shadow transform offsets and pixel rounding.

### `sources/desktop/gtk/testsuite/reftests/label-shadows.ref.ui`
- **Purpose:** Complex reference that overlays no-shadow red-text labels to emulate expected shadow result.
- **Key config/symbols:** `GtkFixed` 200x200, pairs of labels per transform angle with ±1 px translate differences.
- **Dependencies/integration:** Baseline for simpler shadow-rendered test UI.
- **Risks/study notes:** Sensitive to transform math and anchor handling.

### `sources/desktop/gtk/testsuite/reftests/label-shadows.ui`
- **Purpose:** Actual shadow-rendered labels under rotation.
- **Key config/symbols:** four transformed labels at 0/90/180 degrees.
- **Dependencies/integration:** Compared to synthetic no-shadow reference.
- **Risks/study notes:** catches shadow displacement and clipping issues under transforms.

### `sources/desktop/gtk/testsuite/reftests/label-sizing.css`
- **Purpose:** Normalizes typography/margins and styles paned labels for sizing tests.
- **Key config/symbols:** `font:12px Monospace`, zero padding/border/margin.
- **Dependencies/integration:** Shared by `label-sizing` UI/ref not included fully here.
- **Risks/study notes:** Determinism helper stylesheet.

### `sources/desktop/gtk/testsuite/reftests/label-small-ellipsized.ref.ui`
- **Purpose:** Baseline for whitespace label.
- **Key config/symbols:** label text is single space.
- **Dependencies/integration:** Compared with ellipsize-enabled variant.
- **Risks/study notes:** Whitespace labels can be mishandled by truncation logic.

### `sources/desktop/gtk/testsuite/reftests/label-small-ellipsized.ui`
- **Purpose:** Tests ellipsize on whitespace-only label.
- **Key config/symbols:** `ellipsize=end` + single space label.
- **Dependencies/integration:** Should match ref.
- **Risks/study notes:** Verifies no phantom ellipsis appears.

### `sources/desktop/gtk/testsuite/reftests/label-small-max-width-chars.ref.ui`
- **Purpose:** Reference for small `max-width-chars` behavior.
- **Key config/symbols:** plain `Hello World`.
- **Dependencies/integration:** Baseline vs `max-width-chars=2` case.
- **Risks/study notes:** Expected no visible change in unconstrained context.

### `sources/desktop/gtk/testsuite/reftests/label-small-max-width-chars.ui`
- **Purpose:** Tests small `max-width-chars` hint.
- **Key config/symbols:** `max-width-chars=2`.
- **Dependencies/integration:** Compared to reference.
- **Risks/study notes:** Guards against unintended shrinking in this setup.

### `sources/desktop/gtk/testsuite/reftests/label-text-shadow-changes-modify-clip.css`
- **Purpose:** Tests whether animated text-shadow changes invalidate clip correctly.
- **Key config/symbols:** `@keyframes foo` constant shadow value, long duration + tiny delay; `.reference` disables animation.
- **Dependencies/integration:** Works with map-signal test logic in UI.
- **Risks/study notes:** Targets invalidation timing bugs.

### `sources/desktop/gtk/testsuite/reftests/label-text-shadow-changes-modify-clip.ref.ui`
- **Purpose:** Reference static text-shadow state.
- **Key config/symbols:** label class `reference`.
- **Dependencies/integration:** Compared against animated-path UI after helper logic.
- **Risks/study notes:** Ensures animation startup doesn’t alter final clip/paint.

### `sources/desktop/gtk/testsuite/reftests/label-text-shadow-changes-modify-clip.ui`
- **Purpose:** Dynamic test with frame-inhibition and conditional class application.
- **Key config/symbols:** map signals: `reftest:inhibit_for_3_frames`, `reftest:add_reference_class_if_no_animation`.
- **Dependencies/integration:** Requires helper module functions exported in libreftest.
- **Risks/study notes:** Timing-sensitive; potential flakiness if frame scheduling varies.

### `sources/desktop/gtk/testsuite/reftests/label-text-shadow-clipping.css`
- **Purpose:** Large text-shadow clipping stress.
- **Key config/symbols:** `font-size:40px; text-shadow:20px 20px tomato`.
- **Dependencies/integration:** Applied to centered-box test UI.
- **Risks/study notes:** Designed to catch clip extents not expanded for shadow.

### `sources/desktop/gtk/testsuite/reftests/label-text-shadow-clipping.ref.ui`
- **Purpose:** Reference direct label case.
- **Key config/symbols:** fixed 500x100 window with label.
- **Dependencies/integration:** Baseline for nested-container variant.
- **Risks/study notes:** Container nesting should not change shadow clipping.

### `sources/desktop/gtk/testsuite/reftests/label-text-shadow-clipping.ui`
- **Purpose:** Tests clipping with intermediate centered box.
- **Key config/symbols:** label inside centered vertical box.
- **Dependencies/integration:** Compared to direct ref.
- **Risks/study notes:** Exposes clipping bugs introduced by parent layout nodes.

### `sources/desktop/gtk/testsuite/reftests/label-width-chars-dont-shrink.ref.ui`
- **Purpose:** Baseline three identical labels.
- **Key config/symbols:** vertical box, three `Hello World` labels.
- **Dependencies/integration:** Reference for width/max-width chars shrink test.
- **Risks/study notes:** Ensures width hints don’t reduce intrinsic width in this layout.

### `sources/desktop/gtk/testsuite/reftests/label-width-chars-dont-shrink.ui`
- **Purpose:** Tests `max_width_chars` and `width_chars` not causing unwanted shrink.
- **Key config/symbols:** second label `max_width_chars=5`, third `width_chars=5`.
- **Dependencies/integration:** Compared to all-default reference.
- **Risks/study notes:** Regression detector for request mode changes.

### `sources/desktop/gtk/testsuite/reftests/label-wrap-justify.ref.ui`
- **Purpose:** Reference for wrap + justify behavior.
- **Key config/symbols:** four labels with explicit spacing in text to emulate expected alignment without wrap/justify flags.
- **Dependencies/integration:** Baseline for wrapped/justified UI.
- **Risks/study notes:** In Meson `xfails` due to subpixel positioning assumptions.

### `sources/desktop/gtk/testsuite/reftests/label-wrap-justify.ui`
- **Purpose:** Tests wrapped labels with left/center/right justification.
- **Key config/symbols:** labels 1-3 use `wrap=1`; labels 2-3 add `justify`.
- **Dependencies/integration:** Compared to crafted reference.
- **Risks/study notes:** Text layout engine differences can produce persistent small diffs.

### `sources/desktop/gtk/testsuite/reftests/label-wrap-width-chars.ref.ui`
- **Purpose:** Reference for wrap interaction with width-chars.
- **Key config/symbols:** label with `width-chars=20`, no wrap.
- **Dependencies/integration:** Baseline for wrap-enabled variant.
- **Risks/study notes:** Expected identical for short text.

### `sources/desktop/gtk/testsuite/reftests/label-wrap-width-chars.ui`
- **Purpose:** Tests `wrap=1` with `width-chars=20`.
- **Key config/symbols:** same label plus wrapping.
- **Dependencies/integration:** Compared to ref.
- **Risks/study notes:** guards against unnecessary wrap-induced size/paint change.

### `sources/desktop/gtk/testsuite/reftests/label-wrap-word-char-natural-size.ref.ui`
- **Purpose:** Reference natural-size behavior for different text patterns.
- **Key config/symbols:** labels: pre-broken lines, unwrappable words, single-line text.
- **Dependencies/integration:** Baseline for natural-wrap-mode experiment.
- **Risks/study notes:** Natural size behavior is subtle and easy to regress.

### `sources/desktop/gtk/testsuite/reftests/label-wrap-word-char-natural-size.ui`
- **Purpose:** Tests `natural-wrap-mode` options (`word`, `none`) with `wrap-mode=word-char`.
- **Key config/symbols:** second/third labels use wrap + natural-wrap-mode.
- **Dependencies/integration:** Compared to hand-shaped reference line breaks.
- **Risks/study notes:** Strong signal for preferred-size algorithm changes.

### `sources/desktop/gtk/testsuite/reftests/label-wrapped-huge-max-width-chars.ref.ui`
- **Purpose:** Reference for wrapped label baseline.
- **Key config/symbols:** `wrap=1`, `Hello World`.
- **Dependencies/integration:** Baseline vs huge `max-width-chars`.
- **Risks/study notes:** large max-width should be inert.

### `sources/desktop/gtk/testsuite/reftests/label-wrapped-huge-max-width-chars.ui`
- **Purpose:** Tests wrapped label with `max-width-chars=1000`.
- **Key config/symbols:** wrap + huge max width.
- **Dependencies/integration:** Compared to wrapped reference.
- **Risks/study notes:** catches incorrect max-width interactions under wrap.

### `sources/desktop/gtk/testsuite/reftests/late-binding.ref.ui`
- **Purpose:** Reference for builder binding/property order.
- **Key config/symbols:** `binding name="label"` lookup from `label2`, plus style class and xalign.
- **Dependencies/integration:** baseline for same elements in different declaration order.
- **Risks/study notes:** Ensures late binding resolution is order-independent.

### `sources/desktop/gtk/testsuite/reftests/late-binding.ui`
- **Purpose:** Test late binding with reordered style/property/binding blocks.
- **Key config/symbols:** style block precedes xalign/binding.
- **Dependencies/integration:** Compared to ref.
- **Risks/study notes:** Detects builder parser ordering regressions.

### `sources/desktop/gtk/testsuite/reftests/late-property.ref.ui`
- **Purpose:** Reference for late-set object property in composite widgets.
- **Key config/symbols:** `GtkHeaderBar.title-widget` and `child type="start"` ordering.
- **Dependencies/integration:** Baseline for inverted declaration order.
- **Risks/study notes:** Verifies builder handles late property assignment correctly.

### `sources/desktop/gtk/testsuite/reftests/late-property.ui`
- **Purpose:** Tests title-widget property set after start child declaration.
- **Key config/symbols:** same objects/properties as ref, different order.
- **Dependencies/integration:** Compared to ref.
- **Risks/study notes:** catches ordering bugs in builder child/property processing.

### `sources/desktop/gtk/testsuite/reftests/letter-spacing.c`
- **Purpose:** Helper callback applying Pango letter spacing imperatively.
- **Key config/symbols:** `set_letter_spacing(GtkLabel*)` sets `pango_attr_letter_spacing_new(10 * PANGO_SCALE)`.
- **Dependencies/integration:** Invoked by signal in `.ref.ui`; linked into `libreftest`.
- **Risks/study notes:** Confirms CSS `letter-spacing` equivalence to Pango attribute path.

### `sources/desktop/gtk/testsuite/reftests/letter-spacing.css`
- **Purpose:** CSS side of letter-spacing equivalence test.
- **Key config/symbols:** `#spaced { letter-spacing: 10px; }`
- **Dependencies/integration:** Applied to test UI label named `spaced`.
- **Risks/study notes:** Unit conversion consistency (`px` vs Pango units) is under test.

### `sources/desktop/gtk/testsuite/reftests/letter-spacing.ref.ui`
- **Purpose:** Reference generated via runtime signal callback.
- **Key config/symbols:** map signal `reftest:set_letter_spacing`.
- **Dependencies/integration:** Compares imperative attribute path to CSS path.
- **Risks/study notes:** Requires module signal resolution to succeed.

### `sources/desktop/gtk/testsuite/reftests/letter-spacing.ui`
- **Purpose:** CSS-driven letter-spacing test case.
- **Key config/symbols:** label `name=spaced`, text `abc`.
- **Dependencies/integration:** Compared against callback-based reference.
- **Risks/study notes:** Useful for CSS text style pipeline validation.

### `sources/desktop/gtk/testsuite/reftests/linear-gradient-transition-to-other.css`
- **Purpose:** Tests animation transition from gradient to non-gradient image and reference gradient path.
- **Key config/symbols:** `anim` to `url(green-20x20.png)`, `ref` to constant lime gradient; `steps(5,end) 20s`.
- **Dependencies/integration:** `#reference` window uses alternate animation.
- **Risks/study notes:** Targets interpolation/type-transition correctness in CSS engine.

### `sources/desktop/gtk/testsuite/reftests/linear-gradient-transition-to-other.ref.ui`
- **Purpose:** Reference window marked with `name=reference`.
- **Key config/symbols:** 20x20 undecorated window.
- **Dependencies/integration:** CSS `#reference` selector redirects animation path.
- **Risks/study notes:** Window naming is critical to get reference style branch.

### `sources/desktop/gtk/testsuite/reftests/linear-gradient-transition-to-other.ui`
- **Purpose:** Test window without reference selector.
- **Key config/symbols:** same geometry minus `name`.
- **Dependencies/integration:** Compared to `#reference` branch output.
- **Risks/study notes:** isolates animation transition logic difference only.

### `sources/desktop/gtk/testsuite/reftests/linear-gradient.css`
- **Purpose:** Validates equivalence of linear/repeating gradient syntaxes and stop handling.
- **Key config/symbols:** IDs `a,b,c,d` with paired `#reference` overrides; comments document caveats about cairo/pixman rounding.
- **Dependencies/integration:** Applied to same UI structure in test/ref; reference behavior selected via parent name.
- **Risks/study notes:** explicitly avoids untestable cases due to known rounding drift.

### `sources/desktop/gtk/testsuite/reftests/linear-gradient.ref.ui`
- **Purpose:** Reference UI with parent `name=reference`.
- **Key config/symbols:** vertical box containing buttons `a..d`.
- **Dependencies/integration:** Activates `#reference #a/#b/#c/#d` CSS branches.
- **Risks/study notes:** Parent naming drives all ref equivalence mappings.

### `sources/desktop/gtk/testsuite/reftests/linear-gradient.ui`
- **Purpose:** Test UI for gradient syntax variants.
- **Key config/symbols:** same button IDs `a..d`, without reference parent name.
- **Dependencies/integration:** Compared to reference parent branch.
- **Risks/study notes:** Good coverage of parser normalization and angle interpretation.

### `sources/desktop/gtk/testsuite/reftests/link-coloring.css`
- **Purpose:** Defines link and visited link colors/underlines for style-state tests.
- **Key config/symbols:** `:link` blue, `:visited` purple, forced underline decoration.
- **Dependencies/integration:** Drives label markup links and `GtkLinkButton` state tests.
- **Risks/study notes:** Includes impossible `:link:visited` red rule as sanity guard.

### `sources/desktop/gtk/testsuite/reftests/link-coloring.ref.ui`
- **Purpose:** Explicit markup-based expected coloring/underline output.
- **Key config/symbols:** labels with hardcoded blue/purple spans and underline attributes.
- **Dependencies/integration:** Baseline for automatic link-state styling.
- **Risks/study notes:** Anchors expected state rendering independent of widget internals.

### `sources/desktop/gtk/testsuite/reftests/link-coloring.ui`
- **Purpose:** Tests real link state styling via markup links and `GtkLinkButton`.
- **Key config/symbols:** label with `<a href>`, normal linkbutton, visited linkbutton.
- **Dependencies/integration:** Compared against explicit-color reference.
- **Risks/study notes:** State pseudo-class handling (`visited`) is key.

### `sources/desktop/gtk/testsuite/reftests/listview-margin.css`
- **Purpose:** Tests margin/padding application on list views and boxes.
- **Key config/symbols:** `listview, box { margin:50px; padding:50px; }`, `row { all: unset; }`
- **Dependencies/integration:** Used to compare `GtkListView` against plain `GtkBox`.
- **Risks/study notes:** `all: unset` on rows isolates container spacing effects.

### `sources/desktop/gtk/testsuite/reftests/listview-margin.ref.ui`
- **Purpose:** Reference visualized via simple `GtkBox` + labels.
- **Key config/symbols:** vertical box class `view` with labels `One/Two/Three`.
- **Dependencies/integration:** Baseline for listview-built equivalent content.
- **Risks/study notes:** Ensures listview default row/node styling doesn’t add extra spacing.

### `sources/desktop/gtk/testsuite/reftests/listview-margin.ui`
- **Purpose:** Tests `GtkListView` spacing behavior with factory-generated labels.
- **Key config/symbols:** `GtkStringList` model, `GtkNoSelection`, `GtkBuilderListItemFactory` bytes template.
- **Dependencies/integration:** Compared against box reference under same CSS.
- **Risks/study notes:** Factory template parsing and row css node reset are both involved.

### `sources/desktop/gtk/testsuite/reftests/listview-with-wrapped-labels.ref.ui`
- **Purpose:** Reference listview with direct wrapped labels as list item children.
- **Key config/symbols:** scrolled `GtkListView`, factory template with single wrapped `GtkLabel`.
- **Dependencies/integration:** Baseline for extra-nesting variant.
- **Risks/study notes:** Focuses on wrapped label height/measurement inside list rows.

### `sources/desktop/gtk/testsuite/reftests/listview-with-wrapped-labels.ui`
- **Purpose:** Tests wrapped labels with additional nested boxes in list item template.
- **Key config/symbols:** template wraps label inside two `GtkBox` layers.
- **Dependencies/integration:** Compared to flat-template reference.
- **Risks/study notes:** Detects row height or wrapping regressions caused by container nesting.

### `sources/desktop/gtk/testsuite/reftests/marble.png`
- **Purpose:** Raster fixture used for image/picture file-loading tests.
- **Key config/symbols:** PNG asset (binary).
- **Dependencies/integration:** Referenced by `image-load-from-file.ui` and CSS reference.
- **Risks/study notes:** Large binary fixture; path/cwd correctness required for reproducible loads.

### `sources/desktop/gtk/testsuite/reftests/meson.build`
- **Purpose:** Build/test orchestration for GTK reftests.
- **Key config/symbols:**
  - Builds `libgtkreftestprivate`, `libreftest`, executables `gtk-reftest` and `image-compare`.
  - Registers huge `testdata` list; only `.ui` (excluding `.ref.ui`) become tests.
  - Marks known `xfails` and `flaky` suites; sets deterministic env (`GTK_A11Y=test`, memory settings backend, module dir, etc.).
- **Dependencies/integration:** Central integration point connecting helper C modules, resource compilation, and all UI/CSS/assets.
- **Risks/study notes:**  
  - `is_parallel:false` indicates global state/timing sensitivity.  
  - `xfails/flaky` list is a reliability map worth tracking during fixes.  
  - `--tap -k -o` args ensure artifact generation and TAP integration.

### `sources/desktop/gtk/testsuite/reftests/messagedialog-secondarytext.ref.ui`
- **Purpose:** Reference for repeated property assignment semantics.
- **Key config/symbols:** `GtkMessageDialog.secondary_text = "Secondary text #5"`.
- **Dependencies/integration:** Baseline for UI setting same property multiple times.
- **Risks/study notes:** Ensures last-assignment-wins behavior.

### `sources/desktop/gtk/testsuite/reftests/messagedialog-secondarytext.ui`
- **Purpose:** Tests repeated `secondary_text` properties in builder input.
- **Key config/symbols:** sets secondary text five times (`#1`..`#5`).
- **Dependencies/integration:** Compared with ref expecting final value `#5`.
- **Risks/study notes:** Catches parser/property application ordering regressions.

