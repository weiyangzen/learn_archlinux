# Research: sources/desktop/gtk/testsuite/reftests/vbox-with-2-wrapping-labels-where-one-should-wrap.ref.ui

Source group: `group-010787-7edae98284af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/reftests/sibling-pseudoclasses.ref.ui`
- **Purpose:** Reference rendering for sibling pseudoclass behavior outcome.
- **Key config/symbols:** `GtkToggleButton#togglebutton1` active, `GtkLabel#label1` with explicit foreground attribute (`#ffff63634747`).
- **Dependencies/integration:** Compared against `sibling-pseudoclasses.ui` under test CSS; this file encodes expected final color directly.
- **Risks/study notes:** Color expectation is hardcoded in UI attributes, so minor color pipeline/theme changes can break pixel comparison.

### `sources/desktop/gtk/testsuite/reftests/sibling-pseudoclasses.ui`
- **Purpose:** Input scene for sibling pseudoclass test.
- **Key config/symbols:** Same widget tree as ref; label has no explicit color.
- **Dependencies/integration:** Relies on external CSS/test harness to style label based on sibling state (`togglebutton1` active).
- **Risks/study notes:** If selector specificity or sibling matching semantics change, divergence from `.ref.ui` appears immediately.

### `sources/desktop/gtk/testsuite/reftests/simple.ref.ui`
- **Purpose:** Baseline reference scene for trivial window rendering.
- **Key config/symbols:** `GtkWindow` request size `10x10`, `decorated=0`, empty `GtkBox`.
- **Dependencies/integration:** Paired with identical `simple.ui`; validates harness stability.
- **Risks/study notes:** Mostly a smoke test; failures often indicate harness/regression outside widget logic.

### `sources/desktop/gtk/testsuite/reftests/simple.ui`
- **Purpose:** Test input matching `simple.ref.ui`.
- **Key config/symbols:** Same window/box/placeholder structure.
- **Dependencies/integration:** Used to assert no unintended transformations between input and reference.
- **Risks/study notes:** Any mismatch here points to systemic rendering or builder behavior issues.

### `sources/desktop/gtk/testsuite/reftests/sizegroups-basics.css`
- **Purpose:** Uniform styling to make sizegroup effects visually obvious.
- **Key config/symbols:** `label` gets purple background and white text; `background-image:none`.
- **Dependencies/integration:** Applied to sizegroup basic UI/ref pair.
- **Risks/study notes:** Style is broad (`label` selector), so unintended labels in scene also get colored.

### `sources/desktop/gtk/testsuite/reftests/sizegroups-basics.ref.ui`
- **Purpose:** Expected layout after sizegroup equalization.
- **Key config/symbols:** `GtkGrid#grid2` set `row-homogeneous=1`, `column-homogeneous=1`; three labels in diagonal cells.
- **Dependencies/integration:** Represents expected equivalent geometry produced by `GtkSizeGroup` in `.ui`.
- **Risks/study notes:** Homogeneous grid is an approximation of sizegroup result; subtle measurement changes can desync.

### `sources/desktop/gtk/testsuite/reftests/sizegroups-basics.ui`
- **Purpose:** Exercises `GtkSizeGroup` basic behavior.
- **Key config/symbols:** `GtkSizeGroup#sizegroup1 mode=both` over `label1/2/3`; non-homogeneous grid.
- **Dependencies/integration:** Harness compares rendered result to homogeneous-grid reference.
- **Risks/study notes:** Sensitive to size request computation, wrapping, and font metrics.

### `sources/desktop/gtk/testsuite/reftests/sizegroups-evolution-identity-page.ref.ui`
- **Purpose:** Reference for complex form layout after sizegroup/evolution behavior.
- **Key config/symbols:** Single `GtkGrid` containing all sections; labels/entries aligned into unified column system.
- **Dependencies/integration:** Encodes expected final geometry for scene defined as multiple grids in `.ui`.
- **Risks/study notes:** Large layout tree makes failures noisy; hard to isolate single-property regressions.

### `sources/desktop/gtk/testsuite/reftests/sizegroups-evolution-identity-page.ui`
- **Purpose:** Complex multi-grid form exercising cross-section alignment via sizegroups.
- **Key config/symbols:** Three section grids in vertical box; one `GtkSizeGroup` over label widgets (`label4/6/7/9/10`).
- **Dependencies/integration:** Expected to render like flattened reference grid.
- **Risks/study notes:** Depends on consistent mnemonic label sizing and inter-grid request propagation.

### `sources/desktop/gtk/testsuite/reftests/sizegroups-get-preferred-null.ref.ui`
- **Purpose:** Reference for crash-regression test around preferred-size APIs with NULL outputs.
- **Key config/symbols:** `GtkFixed` + wrapping label containing test description text.
- **Dependencies/integration:** Visual output should match `.ui` while ensuring no crash path is triggered.
- **Risks/study notes:** Core value is non-crash behavior, not visual variance.

### `sources/desktop/gtk/testsuite/reftests/sizegroups-get-preferred-null.ui`
- **Purpose:** Same scene as ref plus `GtkSizeGroup` involvement.
- **Key config/symbols:** `GtkSizeGroup` includes `label1`.
- **Dependencies/integration:** Targets containers calling preferred-size with `NULL` min/nat in presence of size groups.
- **Risks/study notes:** Regression is likely runtime critical (crash/assert) rather than pixel-level.

### `sources/desktop/gtk/testsuite/reftests/statusbar-remove-all.c`
- **Purpose:** Callback logic for statusbar stack-clearing test.
- **Key config/symbols:** `statusbar_remove_all()` pushes “One”/“Two”, then `gtk_statusbar_remove_all(s,0)`.
- **Dependencies/integration:** Exported as `reftest:statusbar_remove_all` for `.ui` signal handler.
- **Risks/study notes:** Uses deprecated API block; future API removals need test migration.

### `sources/desktop/gtk/testsuite/reftests/statusbar-remove-all.ref.ui`
- **Purpose:** Expected empty statusbar after removal.
- **Key config/symbols:** Plain `GtkStatusbar` with margins, no signal handlers.
- **Dependencies/integration:** Compared against `.ui` after runtime callback execution.
- **Risks/study notes:** Timing of signal/callback execution must complete before snapshot.

### `sources/desktop/gtk/testsuite/reftests/statusbar-remove-all.ui`
- **Purpose:** Drives statusbar mutation before snapshot.
- **Key config/symbols:** `realize` signal -> `reftest:statusbar_remove_all`.
- **Dependencies/integration:** Requires compiled C helper and reftest signal resolver.
- **Risks/study notes:** Signal phase choice (`realize`) can be fragile if lifecycle semantics shift.

### `sources/desktop/gtk/testsuite/reftests/style-context-save-inheritance.css`
- **Purpose:** Tests inheritance after style context save/restore and link-state handling.
- **Key config/symbols:** `.background{color:red}`, `label{color:green}`, `label:link/:visited{color:inherit}`, `#reference * {color:green}`.
- **Dependencies/integration:** Works with markup label scene and reference naming.
- **Risks/study notes:** Pseudoclass inheritance bugs can appear only with links/visited states.

### `sources/desktop/gtk/testsuite/reftests/style-context-save-inheritance.ref.ui`
- **Purpose:** Reference where both plain and link text appear green.
- **Key config/symbols:** Label named `reference`; markup text includes `<a href=...>`.
- **Dependencies/integration:** Coupled with CSS `#reference` override.
- **Risks/study notes:** Markup parsing and link rendering must remain deterministic.

### `sources/desktop/gtk/testsuite/reftests/style-context-save-inheritance.ui`
- **Purpose:** Non-reference input for same markup label.
- **Key config/symbols:** Same label content but no `name=reference`.
- **Dependencies/integration:** Expected to match ref through correct style inheritance behavior.
- **Risks/study notes:** Breakage indicates inheritance/state restoration regression.

### `sources/desktop/gtk/testsuite/reftests/style-properties-only-child.css`
- **Purpose:** Verifies `:only-child` equivalence to `:first-child:last-child`.
- **Key config/symbols:** `.only-child-ref:first-child:last-child` and `.only-child-notref:only-child` assign identical colors.
- **Dependencies/integration:** Paired UI/ref use different classes expecting same style result.
- **Risks/study notes:** Pseudoclass matching in widget tree is the core risk area.

### `sources/desktop/gtk/testsuite/reftests/style-properties-only-child.ref.ui`
- **Purpose:** Reference branch using explicit combined pseudoclasses.
- **Key config/symbols:** Single button class `only-child-ref` in vertical box.
- **Dependencies/integration:** Visual baseline for `:only-child` branch.
- **Risks/study notes:** Any extra child insertion in harness invalidates test premise.

### `sources/desktop/gtk/testsuite/reftests/style-properties-only-child.ui`
- **Purpose:** Test branch using `:only-child`.
- **Key config/symbols:** Same tree but class `only-child-notref`.
- **Dependencies/integration:** Must render identically to ref under CSS.
- **Risks/study notes:** Tree mutations or hidden children can alter selector truth.

### `sources/desktop/gtk/testsuite/reftests/symbolic-icon-translucent-color.css`
- **Purpose:** Checks symbolic icon color resolution with translucent foreground.
- **Key config/symbols:** `.background` red bg + `rgba(0,255,0,0.6)` fg; `#reference` opaque `rgb(102,153,0)`.
- **Dependencies/integration:** Expected premultiplied/effective icon color is encoded in reference.
- **Risks/study notes:** Color compositing/premultiplication changes will break this test.

### `sources/desktop/gtk/testsuite/reftests/symbolic-icon-translucent-color.ref.ui`
- **Purpose:** Reference icon scene with explicit target color identity.
- **Key config/symbols:** `GtkImage#image1` named `reference`, icon `gtk-test-foreground-symbolic`.
- **Dependencies/integration:** Relies on CSS `#reference` color.
- **Risks/study notes:** Requires symbolic icon asset availability in runtime resources.

### `sources/desktop/gtk/testsuite/reftests/symbolic-icon-translucent-color.ui`
- **Purpose:** Input icon scene using translucent inherited color path.
- **Key config/symbols:** Same icon without `reference` name.
- **Dependencies/integration:** Compared against reference to validate translucent conversion behavior.
- **Risks/study notes:** Theme/context background assumptions matter for computed final color.

### `sources/desktop/gtk/testsuite/reftests/texture-icon.ref.ui`
- **Purpose:** Reference for image paintable/gicon conversion path.
- **Key config/symbols:** Window contains `GtkImage` with `paintable` resource PNG.
- **Dependencies/integration:** Baseline for `.ui` binding-based creation path.
- **Risks/study notes:** Depends on packaged resource path remaining stable.

### `sources/desktop/gtk/testsuite/reftests/texture-icon.ui`
- **Purpose:** Exercises texture creation then rebinding as `gicon`.
- **Key config/symbols:** Hidden `GtkImage#just-creating-a-texture` with `paintable`; second image binds `gicon` to source `paintable` (`sync-create`).
- **Dependencies/integration:** Tests property binding/type conversion pipeline.
- **Risks/study notes:** Binding type compatibility regressions likely show as missing/broken icon.

### `sources/desktop/gtk/testsuite/reftests/textview-border-windows.c`
- **Purpose:** Programmatically add textview border gutters for all four sides.
- **Key config/symbols:** `set_border_window_size()`, `add_border_windows()`, `gtk_text_view_set_gutter()` for `LEFT/RIGHT/TOP/BOTTOM`.
- **Dependencies/integration:** Invoked from `.ui` `map` signal.
- **Risks/study notes:** API behavior differs across GTK versions; gutter sizing assumptions are strict (`30`).

### `sources/desktop/gtk/testsuite/reftests/textview-border-windows.css`
- **Purpose:** Color-encodes gutter positions for easy visual comparison.
- **Key config/symbols:** `.top/#label_n` blue, `.left/#label_w` green, `.right/#label_e` yellow, `.bottom/#label_s` red.
- **Dependencies/integration:** Applies to both textview and reference-grid representation.
- **Risks/study notes:** Relies on style classes/IDs emitted by textview gutters.

### `sources/desktop/gtk/testsuite/reftests/textview-border-windows.ref.ui`
- **Purpose:** Reference manual grid equivalent of textview + four border windows.
- **Key config/symbols:** Center 100x100 label with four edge labels sized 30.
- **Dependencies/integration:** Expected rendering of dynamic gutter setup from `.ui` + C callback.
- **Risks/study notes:** Strict spatial equivalence may fail with padding/theme defaults.

### `sources/desktop/gtk/testsuite/reftests/textview-border-windows.ui`
- **Purpose:** Runtime textview scene that gets gutter widgets on map.
- **Key config/symbols:** `GtkTextView` 160x160, `cursor_visible=0`, signal `map -> reftest:add_border_windows`.
- **Dependencies/integration:** Requires compiled helper and CSS for side-color assertions.
- **Risks/study notes:** Signal timing and widget realization order are key.

### `sources/desktop/gtk/testsuite/reftests/textview-margins.css`
- **Purpose:** Make textview allocation/background region clearly visible.
- **Key config/symbols:** `.background { background-color: rebeccapurple; }`.
- **Dependencies/integration:** Used with margins UI/ref pair.
- **Risks/study notes:** Broad `.background` may color more than intended if style classes change.

### `sources/desktop/gtk/testsuite/reftests/textview-margins.ref.ui`
- **Purpose:** Expected margin semantics baseline.
- **Key config/symbols:** `margin_start/end=8`, `left_margin/right_margin=2`, wrapped text buffer.
- **Dependencies/integration:** Compared against swapped-margin input in `.ui`.
- **Risks/study notes:** Distinguishes widget margins vs text internal margins; regressions are subtle.

### `sources/desktop/gtk/testsuite/reftests/textview-margins.ui`
- **Purpose:** Test for correct interpretation/mapping of margin properties.
- **Key config/symbols:** `margin_start/end=2`, `left_margin/right_margin=8` (inverse of ref).
- **Dependencies/integration:** Should match ref if property behavior under test normalizes as expected.
- **Risks/study notes:** If semantic mapping changes, snapshot drift appears around content inset.

### `sources/desktop/gtk/testsuite/reftests/textview-tags.c`
- **Purpose:** Applies overlapping text tags to validate precedence and layering.
- **Key config/symbols:** `apply_tags_blue()` and `apply_tags_red_blue()`; character ranges `[0..end]`, `[4..8]`, `[8..end]`.
- **Dependencies/integration:** Called via `map` signal from respective UI files.
- **Risks/study notes:** Offsets are char-based; UTF-8 multi-byte strings could alter expectations.

### `sources/desktop/gtk/testsuite/reftests/textview-tags.css`
- **Purpose:** Sets hostile default colors to ensure tag colors dominate.
- **Key config/symbols:** `textview` foreground/background both yellow.
- **Dependencies/integration:** Makes tag rendering regressions obvious.
- **Risks/study notes:** If tag application fails, text may disappear into yellow background.

### `sources/desktop/gtk/testsuite/reftests/textview-tags.ref.ui`
- **Purpose:** Reference branch using `apply_tags_red_blue`.
- **Key config/symbols:** Tag table (`red/blue/black/white`), text `"red or blue or what"`, map handler `reftest:apply_tags_red_blue`.
- **Dependencies/integration:** Baseline for overlap-order behavior.
- **Risks/study notes:** Tag priority resolution is implementation-sensitive.

### `sources/desktop/gtk/testsuite/reftests/textview-tags.ui`
- **Purpose:** Test branch using `apply_tags_blue`.
- **Key config/symbols:** Same tag table/buffer; map handler `reftest:apply_tags_blue`.
- **Dependencies/integration:** Must visually match ref despite different application sequence.
- **Risks/study notes:** Any change in tag merge semantics causes mismatch.

### `sources/desktop/gtk/testsuite/reftests/transform-origin.css`
- **Purpose:** Tests `transform-origin` correctness under rotation.
- **Key config/symbols:** `#box` rotated `-90deg` around `top left`; vertical gradient. `#reference` horizontal gradient.
- **Dependencies/integration:** `.ui` rotated box should equal `.ref.ui` unrotated equivalent.
- **Risks/study notes:** Transform math and gradient coordinate-space bugs are primary targets.

### `sources/desktop/gtk/testsuite/reftests/transform-origin.ref.ui`
- **Purpose:** Expected visual result of transformed box.
- **Key config/symbols:** `GtkBox name=reference`, 100x100, centered horizontally and aligned start vertically.
- **Dependencies/integration:** Uses CSS `#reference` gradient direction baseline.
- **Risks/study notes:** Alignment differences can masquerade as transform errors.

### `sources/desktop/gtk/testsuite/reftests/transform-origin.ui`
- **Purpose:** Input scene for transform-origin behavior.
- **Key config/symbols:** `GtkBox name=box`, centered both axes, 100x100.
- **Dependencies/integration:** CSS applies rotation/origin to simulate ref.
- **Risks/study notes:** Center vs start alignment plus transform origin is easy to regress.

### `sources/desktop/gtk/testsuite/reftests/treeview-crash-too-wide.ref.ui`
- **Purpose:** Reference for extreme-width treeview row content crash regression.
- **Key config/symbols:** `GtkListStore` with very long string; `GtkTreeView` inside framed scrolled window.
- **Dependencies/integration:** Identical to test input; emphasizes non-crash/stability.
- **Risks/study notes:** Memory/layout overflow paths are target; visual differences are secondary.

### `sources/desktop/gtk/testsuite/reftests/treeview-crash-too-wide.ui`
- **Purpose:** Test input replicating very wide cell text case.
- **Key config/symbols:** Same model/view/column setup as ref.
- **Dependencies/integration:** Should match ref and avoid asserts/crashes.
- **Risks/study notes:** Sensitive to text measurement limits and integer overflow in sizing code.

### `sources/desktop/gtk/testsuite/reftests/treeview-fixed-height.css`
- **Purpose:** Full legacy-style theme stressing treeview metrics and row height behavior.
- **Key config/symbols:** Global colors, gradients, padding, borders, selected/hover states, headers/cells rules.
- **Dependencies/integration:** Applied to fixed-height-mode UI/ref to expose spacing/height regressions.
- **Risks/study notes:** Broad selectors can introduce incidental changes; hard to isolate root cause.

### `sources/desktop/gtk/testsuite/reftests/treeview-fixed-height.ref.ui`
- **Purpose:** Reference treeview without fixed-height mode.
- **Key config/symbols:** Model with bool + text columns; three fixed-width columns (`100` each).
- **Dependencies/integration:** Baseline expected to equal fixed-height variant under this data/theme.
- **Risks/study notes:** Any row-height discrepancy under theme padding causes mismatch.

### `sources/desktop/gtk/testsuite/reftests/treeview-fixed-height.ui`
- **Purpose:** Enables fixed-height mode for same treeview data.
- **Key config/symbols:** `fixed-height-mode=1`; otherwise same as ref.
- **Dependencies/integration:** Validates fixed-height path preserves rendering.
- **Risks/study notes:** Optimization path may diverge in cell size calculations.

### `sources/desktop/gtk/testsuite/reftests/treeview-headers-hidden.ref.ui`
- **Purpose:** Reference for hidden-header treeview rendering.
- **Key config/symbols:** `headers-visible=0`, autosized single text column.
- **Dependencies/integration:** Identical pair with `.ui`; checks stable output.
- **Risks/study notes:** Header suppression regressions usually appear as extra top row/chrome.

### `sources/desktop/gtk/testsuite/reftests/treeview-headers-hidden.ui`
- **Purpose:** Input scene for hidden header behavior.
- **Key config/symbols:** Same liststore and treeview config as ref.
- **Dependencies/integration:** Used as no-diff guard against unintended header painting/layout.
- **Risks/study notes:** Breakage likely from treeview header allocation lifecycle.

### `sources/desktop/gtk/testsuite/reftests/unresolvable.css`
- **Purpose:** Tests parser/runtime handling of unresolved CSS symbolic values.
- **Key config/symbols:** Uses nonexistent color vars (`@doesntexist`, etc.) in `box` properties; `#reference` explicitly neutral.
- **Dependencies/integration:** Paired with basic box UI/ref to verify graceful fallback.
- **Risks/study notes:** Should not crash or apply garbage values; fallback semantics are key.

### `sources/desktop/gtk/testsuite/reftests/unresolvable.ref.ui`
- **Purpose:** Reference neutral box state when invalid CSS values are ignored.
- **Key config/symbols:** `GtkBox name=reference`, `10x10`, undecorated window.
- **Dependencies/integration:** CSS `#reference` sets transparent/no effects baseline.
- **Risks/study notes:** Any parser behavior change for invalid tokens may alter computed style.

### `sources/desktop/gtk/testsuite/reftests/unresolvable.ui`
- **Purpose:** Same structure without `reference` name, exposed to invalid CSS declarations.
- **Key config/symbols:** Plain `GtkBox` `10x10`.
- **Dependencies/integration:** Should match ref if invalid declarations are discarded cleanly.
- **Risks/study notes:** Partial acceptance of invalid values can cause visible mismatch.

### `sources/desktop/gtk/testsuite/reftests/vbox-with-2-wrapping-labels-where-one-should-wrap.ref.ui`
- **Purpose:** Reference for wrapping decision in compact vertical layout.
- **Key config/symbols:** Two labels in vertical box; first contains explicit newline (`perfectly\ncromulent`), second `Hi Ho`.
- **Dependencies/integration:** Expected result of `.ui` where both labels are wrappable with max width constraints.
- **Risks/study notes:** Line-breaking heuristics and minimum width calculations are brittle.

### `sources/desktop/gtk/testsuite/reftests/vbox-with-2-wrapping-labels-where-one-should-wrap.ui`
- **Purpose:** Input where wrapping/max-width heuristics choose effective wraps.
- **Key config/symbols:** Both labels `wrap=1`, `max-width-chars=1`; first text single-line phrase.
- **Dependencies/integration:** Should render like reference with only first label effectively broken.
- **Risks/study notes:** Depending on measurement changes, second label may also wrap unexpectedly.

### `sources/desktop/gtk/testsuite/reftests/vbox-with-max-width-chars-label.ref.ui`
- **Purpose:** Reference for label wrapping in horizontal container context.
- **Key config/symbols:** Outer box `orientation=horizontal`; label `wrap=1`, `max-width-chars=1`.
- **Dependencies/integration:** Baseline for vertical-container test case.
- **Risks/study notes:** Targets potential orientation-specific width allocation bug.

### `sources/desktop/gtk/testsuite/reftests/vbox-with-max-width-chars-label.ui`
- **Purpose:** Variant under test using vertical box.
- **Key config/symbols:** Same label, but outer box `orientation=vertical`.
- **Dependencies/integration:** Should match horizontal reference if label width constraints are container-agnostic.
- **Risks/study notes:** VBox width propagation changes can alter wrap results.

### `sources/desktop/gtk/testsuite/reftests/window-border-width.ref.ui`
- **Purpose:** Reference for window child containment/border-width semantics.
- **Key config/symbols:** Window child is `GtkBox` containing wrapping label.
- **Dependencies/integration:** Compared with `.ui` where label is direct child.
- **Risks/study notes:** Test likely guards legacy “border width implies container” behavior.

### `sources/desktop/gtk/testsuite/reftests/window-border-width.ui`
- **Purpose:** Direct-child variant of same label scene.
- **Key config/symbols:** Label attached directly to `GtkWindow`.
- **Dependencies/integration:** Expected to render like boxed reference.
- **Risks/study notes:** Window child layout semantics changed across GTK generations; can regress subtly.

### `sources/desktop/gtk/testsuite/reftests/window-default-size.ref.ui`
- **Purpose:** Reference for default size resolving into effective request.
- **Key config/symbols:** Window has explicit `width_request=103`, `height_request=97`.
- **Dependencies/integration:** Baseline against `.ui` using `default_width/default_height`.
- **Risks/study notes:** Distinguishes preferred/default vs hard request behavior.

### `sources/desktop/gtk/testsuite/reftests/window-default-size.ui`
- **Purpose:** Tests `default_width/default_height` handling.
- **Key config/symbols:** `default_width=103`, `default_height=97`, undecorated.
- **Dependencies/integration:** Should snapshot-equate to request-size reference.
- **Risks/study notes:** Window manager/platform interactions can influence realized size paths.

### `sources/desktop/gtk/testsuite/reftests/window-height-for-width.ref.ui`
- **Purpose:** Reference for dialog height-for-width wrapping/layout outcome.
- **Key config/symbols:** Label text already line-broken (`...WubWubWub\nTs`), form grid below.
- **Dependencies/integration:** Equivalent expected rendering to auto-wrap input `.ui`.
- **Risks/study notes:** Height-for-width algorithms and label wrap opportunities are sensitive to width negotiation.

### `sources/desktop/gtk/testsuite/reftests/window-height-for-width.ui`
- **Purpose:** Inputs long single-line label with wrapping constraints in dialog.
- **Key config/symbols:** `max-width-chars=1`, `wrap=1` on `screen_reader_blurb`; same grid controls.
- **Dependencies/integration:** Should produce reference’s explicit two-line result.
- **Risks/study notes:** Minor text metric changes can shift break position and dialog height.

### `sources/desktop/gtk/testsuite/reftests/window-show-contents-on-map.ref.ui`
- **Purpose:** Reference for window resizing after child becomes visible on map.
- **Key config/symbols:** Window fixed request `200x200`; visible wrapping label with width constraints.
- **Dependencies/integration:** Expected final mapped state of `.ui` signal-driven visibility change.
- **Risks/study notes:** Snapshot timing must occur after map callback and relayout.

### `sources/desktop/gtk/testsuite/reftests/window-show-contents-on-map.ui`
- **Purpose:** Tests deferred child visibility and post-map resize path.
- **Key config/symbols:** Window `map` signal calls `gtk_widget_show` on hidden `label1`.
- **Dependencies/integration:** Requires signal dispatch support for built-in function target.
- **Risks/study notes:** Race/order differences in map/allocate sequence can cause flaky diffs.

### `sources/desktop/gtk/testsuite/reftests/wrap-margin-align-critical.ref.ui`
- **Purpose:** Reference for critical wrap+alignment case avoiding layout assertions.
- **Key config/symbols:** Center-aligned wrapping `GtkLabel` directly in window.
- **Dependencies/integration:** Expected equivalent to boxed+margined variant in `.ui`.
- **Risks/study notes:** Historically tied to critical warnings with wrap/margin/halign interactions.

### `sources/desktop/gtk/testsuite/reftests/wrap-margin-align-critical.ui`
- **Purpose:** Stress case with centered box margins around wrapping label.
- **Key config/symbols:** `GtkBox halign=center`, margins `50/50`, child wrapping label.
- **Dependencies/integration:** Must match reference and avoid runtime criticals.
- **Risks/study notes:** Width allocation through intermediary box is the likely failure point.

### `sources/desktop/gtk/testsuite/reftests/wrapping-in-boxes-in-boxes.ref.ui`
- **Purpose:** Reference for label wrapping under shallow nesting.
- **Key config/symbols:** Minimal nested boxes then long wrapped label (`max-width-chars=60`).
- **Dependencies/integration:** Baseline for deeply nested equivalent in `.ui`.
- **Risks/study notes:** Validates wrapping should be invariant to extra container depth.

### `sources/desktop/gtk/testsuite/reftests/wrapping-in-boxes-in-boxes.ui`
- **Purpose:** Deeply nested container stress test for wrapping propagation.
- **Key config/symbols:** Repeated `GtkBox` nesting before same wrapped label.
- **Dependencies/integration:** Expected to render like shallow reference.
- **Risks/study notes:** Easy to trigger cumulative allocation bugs; file is structurally noisy and hard to maintain.

### `sources/desktop/gtk/testsuite/reftests/wrapping-label-in-nested-boxes.ref.ui`
- **Purpose:** Reference for long-word wrapping in unconstrained direct-label case.
- **Key config/symbols:** GTK4 requirement; label text includes many long place names with manual line breaks.
- **Dependencies/integration:** Baseline for deeply nested GTK4 wrapping test.
- **Risks/study notes:** Non-ASCII characters and extreme token lengths stress line-breaking algorithms.

### `sources/desktop/gtk/testsuite/reftests/wrapping-label-in-nested-boxes.ui`
- **Purpose:** Deep nesting + tiny default width stress for GTK4 wrapping behavior.
- **Key config/symbols:** `default-width=10`, many alternating box orientations, final label `wrap=true`, `hexpand/vexpand=true`.
- **Dependencies/integration:** Should match reference rendering despite container complexity.
- **Risks/study notes:** Width propagation through nested expand flags is a common regression area.

