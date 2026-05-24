# Research: sources/desktop/gtk/testsuite/css/nodes/notebook.bottom.rtl.nodes

Source group: `group-010731-e5af3628711d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/box.ltr.nodes`
- **Purpose:** Golden CSS node tree for a simple horizontal `GtkBox` in LTR.
- **Important symbols/config:** `window.background`, `box.horizontal`, and named labels `#label1..#label3`, all with `:dir(ltr)`.
- **Integration/risks/study notes:** Compared against runtime output from `test-css-nodes.c`; catches regressions in node naming/classing/order for `GtkBox` children.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/box.ltr.ui`
- **Purpose:** UI fixture that instantiates the widget tree used by `box.ltr.nodes`.
- **Important symbols/config:** `GtkWindow id="window1"` (undecorated), one `GtkBox`, three `GtkLabel`s with `name` properties matching node IDs.
- **Integration/risks/study notes:** ID/name alignment is critical for deterministic node output; changing child order or names breaks expected `.nodes`.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/box.rtl.nodes`
- **Purpose:** RTL golden tree for the same `GtkBox` case.
- **Important symbols/config:** Same structure as LTR but `:dir(rtl)` on each node.
- **Integration/risks/study notes:** Validates direction propagation into node dump, not structural mirroring logic.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/box.rtl.ui`
- **Purpose:** UI fixture for RTL box test.
- **Important symbols/config:** Same widget structure as LTR UI.
- **Integration/risks/study notes:** Direction is selected by filename suffix (`.rtl.ui`) in test runner; renaming file can silently change test mode.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/buttons.nodes`
- **Purpose:** Golden node tree covering multiple button-like controls and states.
- **Important symbols/config:** Includes `toggle:checked`, plain `checkbutton`, grouped/radio-style checks, `switch` on/off subnodes, text and image `GtkButton`s.
- **Integration/risks/study notes:** High-value regression surface for CSS node classes (`text-button`, `image-button`, `grouped`) and state pseudo-classes.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/buttons.ui`
- **Purpose:** Builds a `GtkGrid` matrix of toggle/check/radio/switch/button variants.
- **Important symbols/config:** `button3` + `button4` group modeling radio behavior; two switches (active/inactive); text vs icon buttons.
- **Integration/risks/study notes:** Depends on GTK internals mapping widgets to node classes; icon-name/theme changes should not alter node topology, but widget type changes will.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/checkbutton.ltr.nodes`
- **Purpose:** LTR golden tree for unchecked and checked `GtkCheckButton`.
- **Important symbols/config:** `checkbutton.text-button` with `check` + `label`; second instance adds `:checked` on parent and `check`.
- **Integration/risks/study notes:** Verifies state-specific node flags for check indicator.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/checkbutton.ltr.ui`
- **Purpose:** Fixture with two vertical checkbuttons (inactive/active).
- **Important symbols/config:** `GtkBox` vertical; second `GtkCheckButton` has `active=1`.
- **Integration/risks/study notes:** Minimal test intentionally isolates state delta effects.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/checkbutton.rtl.nodes`
- **Purpose:** RTL counterpart of checkbutton node expectations.
- **Important symbols/config:** Same hierarchy and states with `:dir(rtl)`.
- **Integration/risks/study notes:** Confirms directional pseudo-class propagation with checkbutton internals.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/checkbutton.rtl.ui`
- **Purpose:** RTL checkbutton fixture.
- **Important symbols/config:** Structurally identical to LTR UI.
- **Integration/risks/study notes:** Controlled by filename suffix; content symmetry helps isolate direction effects.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/combobox.nodes`
- **Purpose:** Deep golden tree for non-entry and entry `GtkComboBoxText`, including popup internals.
- **Important symbols/config:** `combobox` with linked `button.combo`; second variant adds `entry.combo`; popup subtree includes `popover.background.menu`, `scrolledwindow`, `modelbutton.flat`, scrollbars, overshoot/undershoot/junction nodes.
- **Integration/risks/study notes:** Sensitive to GTK popup/container implementation details; high regression detector but brittle across intentional internal refactors.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/combobox.ui`
- **Purpose:** Fixture creating two combos: plain and `has-entry`.
- **Important symbols/config:** Shared items (`One/Two/Three`), `has-entry=1` on second combo.
- **Integration/risks/study notes:** Enables assertion of distinct node trees for editable vs non-editable combo variants.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/entries.nodes`
- **Purpose:** Golden tree for label+entry+spinbutton combinations and entry features.
- **Important symbols/config:** Entry text nodes with undershoots, progress subnode (`progress.horizontal`), icon nodes (`image.left/right`), `spinbutton` with up/down buttons.
- **Integration/risks/study notes:** Exercises multiple entry code paths (password, icons, progress) and spinbutton-specific child nodes.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/entries.ui`
- **Purpose:** Fixture for entry-related node coverage.
- **Important symbols/config:** `GtkAdjustment` for spinbutton; mnemonic labels tied to widgets; normal entry with progress, password entry (`visibility=0`), icon entry, spinbutton.
- **Integration/risks/study notes:** Accessibility mnemonic wiring likely irrelevant to nodes but preserves realistic widget setup.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/expander.ltr.nodes`
- **Purpose:** LTR expected node tree for `GtkExpander`.
- **Important symbols/config:** `expander-widget` root internals: `title.horizontal`, `expander.horizontal`, `label`.
- **Integration/risks/study notes:** Validates CSS-node naming around expander header composition.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/expander.ltr.ui`
- **Purpose:** Expander fixture with label and child box.
- **Important symbols/config:** Label provided as `child type="label"`.
- **Integration/risks/study notes:** Simple fixture focused on expander title nodes, not expanded content behavior.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/expander.rtl.nodes`
- **Purpose:** RTL expander golden tree.
- **Important symbols/config:** Same nodes as LTR, all `:dir(rtl)`.
- **Integration/risks/study notes:** Directional validation for expander header nodes.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/expander.rtl.ui`
- **Purpose:** RTL expander fixture.
- **Important symbols/config:** Same structure as LTR UI.
- **Integration/risks/study notes:** Filename-based direction switch is the only intended delta.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/levelbar.ltr.nodes`
- **Purpose:** LTR golden coverage for continuous/discrete `GtkLevelBar` values and offsets.
- **Important symbols/config:** `block.filled.low/high/full` vs `block.empty`, plus order differences for inverted/non-inverted and value thresholds.
- **Integration/risks/study notes:** Detects logic regressions in value-to-style-class mapping and block ordering.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/levelbar.ltr.ui`
- **Purpose:** Fixture with seven levelbar scenarios.
- **Important symbols/config:** Continuous bars (`value` 0.2/0.5/0.8), inverted variant, discrete mode with `max-value=10` and `low/high/full` offsets.
- **Integration/risks/study notes:** Good functional spread; offset names directly drive expected CSS classes.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/levelbar.rtl.nodes`
- **Purpose:** RTL counterpart for levelbar node expectations.
- **Important symbols/config:** Same classes as LTR but with reversed visual ordering where direction affects fill placement.
- **Integration/risks/study notes:** Important for catching RTL layout/painting-to-node ordering mismatches.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/levelbar.rtl.ui`
- **Purpose:** RTL levelbar fixture.
- **Important symbols/config:** Structurally identical to LTR UI.
- **Integration/risks/study notes:** Direction-mode inference remains filename-driven.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/meson.build`
- **Purpose:** Build and register the CSS node test executable.
- **Important symbols/config:** `test-css-nodes` target; test env sets `GTK_A11Y=test`, `GSK_RENDERER=cairo`, memory GSettings backend, source/build dirs, diagnostics off.
- **Integration/risks/study notes:** Deterministic CI setup; renderer/env changes can alter output and invalidate references.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook-arrows.nodes`
- **Purpose:** Golden tree for scrollable notebook header with arrow buttons.
- **Important symbols/config:** `arrow.down` disabled + `arrow.up` active around `tabs`; `stack` contains page buttons.
- **Integration/risks/study notes:** Verifies overflow-navigation nodes for notebook tabs.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook-arrows.ui`
- **Purpose:** Scrollable notebook fixture with two pages/tabs.
- **Important symbols/config:** `scrollable=1`; named page and tab labels for deterministic node IDs.
- **Integration/risks/study notes:** Arrow presence can depend on allocation/runtime conditions; test expects stable node emission.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook-arrows2.nodes`
- **Purpose:** Second golden snapshot for same scrollable notebook-arrow scenario.
- **Important symbols/config:** Node content matches `notebook-arrows.nodes`.
- **Integration/risks/study notes:** Acts as duplicate/coverage redundancy; potential maintenance drift if only one file is updated.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook-arrows2.ui`
- **Purpose:** Duplicate fixture matching `notebook-arrows.ui`.
- **Important symbols/config:** Same `scrollable` notebook and named tabs/pages.
- **Integration/risks/study notes:** Useful for deterministic ordering/tests-by-filename behavior; otherwise appears redundant.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.bottom.ltr.nodes`
- **Purpose:** LTR notebook with bottom tabs and start/end action widgets.
- **Important symbols/config:** `header.bottom.horizontal` contains `button#start`, `tabs`, `button#end`; `stack` pages listed separately.
- **Integration/risks/study notes:** Validates tab-position-dependent header classes and action-child placement.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.bottom.ltr.ui`
- **Purpose:** Fixture for bottom-tab notebook layout.
- **Important symbols/config:** `tab-pos=bottom`; `child type="action-start"` and `action-end` buttons named `start`/`end`.
- **Integration/risks/study notes:** Action-child types are key to expected node order/class names.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.bottom.rtl.nodes`
- **Purpose:** RTL golden tree for bottom-tab notebook.
- **Important symbols/config:** Same logical structure as LTR with `:dir(rtl)`.
- **Integration/risks/study notes:** Directional pseudo-class plus ordering checks for RTL header content.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.bottom.rtl.ui`
- **Purpose:** RTL bottom notebook fixture.
- **Important symbols/config:** Same UI as LTR bottom variant.
- **Integration/risks/study notes:** Filename controls direction behavior.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.left.ltr.nodes`
- **Purpose:** LTR notebook with left-positioned vertical tabs/actions.
- **Important symbols/config:** `header.left.vertical` before `stack`, with start/tabs/end.
- **Integration/risks/study notes:** Ensures side-tab header orientation/classing is correct.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.left.ltr.ui`
- **Purpose:** Fixture for `tab-pos=left`.
- **Important symbols/config:** Includes start/end action children and two pages.
- **Integration/risks/study notes:** Combines side tabs and action widgets, a frequent CSS edge case.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.left.rtl.nodes`
- **Purpose:** RTL golden for logical left tab position.
- **Important symbols/config:** Header becomes `header.right.vertical:dir(rtl)` while `tab-pos` remains left in UI.
- **Integration/risks/study notes:** Captures GTK’s bidi-aware physical side remapping behavior.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.left.rtl.ui`
- **Purpose:** RTL fixture using `tab-pos=left`.
- **Important symbols/config:** Same structural UI as LTR left.
- **Integration/risks/study notes:** Critical paired case for logical-vs-physical placement in RTL.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.right.ltr.nodes`
- **Purpose:** LTR notebook with right-side vertical header.
- **Important symbols/config:** `header.right.vertical` + standard start/tabs/end.
- **Integration/risks/study notes:** Completes tab-position matrix coverage.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.right.ltr.ui`
- **Purpose:** Fixture for `tab-pos=right` in LTR.
- **Important symbols/config:** Same page/action pattern as other notebook fixtures.
- **Integration/risks/study notes:** Baseline for right-side behavior before RTL transformations.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.right.rtl.nodes`
- **Purpose:** RTL golden for right-tab notebook.
- **Important symbols/config:** Header appears as `header.left.vertical:dir(rtl)`, mirroring physical side behavior.
- **Integration/risks/study notes:** Confirms bidi transformation opposite of `left.rtl`.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.right.rtl.ui`
- **Purpose:** RTL fixture with `tab-pos=right`.
- **Important symbols/config:** Same structure as LTR right.
- **Integration/risks/study notes:** Paired with `.nodes` to assert direction-dependent header side.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.top.ltr.nodes`
- **Purpose:** LTR top-tab notebook golden tree with action buttons.
- **Important symbols/config:** `header.horizontal.top` + `start/tabs/end`, then `stack`.
- **Integration/risks/study notes:** Represents default notebook orientation plus action children.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.top.ltr.ui`
- **Purpose:** Default notebook fixture (top tabs).
- **Important symbols/config:** No explicit `tab-pos`; includes start/end action children.
- **Integration/risks/study notes:** Useful baseline for other tab-pos variants.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.top.rtl.nodes`
- **Purpose:** RTL golden for top-tab notebook.
- **Important symbols/config:** Same node hierarchy with `:dir(rtl)`.
- **Integration/risks/study notes:** Verifies direction class propagation without side remapping (top remains top).

### FILE: `sources/desktop/gtk/testsuite/css/nodes/notebook.top.rtl.ui`
- **Purpose:** RTL fixture for default top tabs.
- **Important symbols/config:** Same as LTR top UI.
- **Integration/risks/study notes:** Direction-only control case for notebook tests.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/paned.ltr.nodes`
- **Purpose:** LTR golden tree for `GtkPaned`.
- **Important symbols/config:** `paned.horizontal` with `label1`, `separator`, `label2`.
- **Integration/risks/study notes:** Asserts separator node existence and child ordering.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/paned.ltr.ui`
- **Purpose:** Paned fixture with two named labels.
- **Important symbols/config:** Single `GtkPaned` under undecorated window.
- **Integration/risks/study notes:** Minimal setup isolates paned internals.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/paned.rtl.nodes`
- **Purpose:** RTL paned golden tree.
- **Important symbols/config:** Same structure with `:dir(rtl)`.
- **Integration/risks/study notes:** Ensures direction tagging across paned and separator nodes.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/paned.rtl.ui`
- **Purpose:** RTL paned fixture.
- **Important symbols/config:** Same as LTR UI.
- **Integration/risks/study notes:** Filename suffix determines RTL mode.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/progressbar.nodes`
- **Purpose:** Golden tree for varied progressbar states/orientations.
- **Important symbols/config:** Cases for `trough.empty`, `trough.full`, text on/off, inverted (`progress.right`), and vertical (`progress.top`).
- **Integration/risks/study notes:** Good coverage of directional fill-node classes.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/progressbar.ui`
- **Purpose:** Fixture with five progressbars to map directly to node cases.
- **Important symbols/config:** Mixed `show-text`, `fraction`, `inverted`, `orientation=vertical`; parent box named `progressbars`.
- **Integration/risks/study notes:** Parent name appears in nodes (`box#progressbars`), so renaming affects expected output.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/scale.nodes`
- **Purpose:** Golden tree for multiple `GtkScale` configurations including value label, inversion, fill-level, and marks.
- **Important symbols/config:** `value.top/bottom`, `highlight.top/bottom`, `fill.top`, `marks-before/after`, `mark` subnodes with `label` and `indicator`.
- **Integration/risks/study notes:** Broad CSS-node coverage for slider adornments and mark positioning logic.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/scale.ui`
- **Purpose:** Fixture creating seven horizontal scales matching node scenarios.
- **Important symbols/config:** Shared `GtkAdjustment`; variants for draw-value position, inverted mode, fill-level, and top/bottom mark definitions.
- **Integration/risks/study notes:** `marks` declarations are essential to `marks-before/after` class expectations.

### FILE: `sources/desktop/gtk/testsuite/css/nodes/test-css-nodes.c`
- **Purpose:** Test harness that loads `.ui` files, renders/mounts widgets, dumps CSS node trees, and diffs against `.nodes`.
- **Important symbols/config:**  
  - `test_get_reference_file()` maps `.ui` -> `.nodes` fallback behavior.  
  - `style_context_changed()` captures recursive style context string on `map`.  
  - `load_ui_file()` sets direction by filename (`.rtl.ui`), presents window, waits main loop, compares with `diff_string_with_file()`, optional `--generate`.  
  - `add_tests_for_files_in_directory()` auto-discovers/sorts `.ui` files and registers tests.  
  - `main()` sets `GTK_CSS_DEBUG=1`, supports batch generation or normal `g_test_run()`.
- **Dependencies/integration/risks/study notes:** Depends on GLib/GIO/GTK and `testsuite/testutils.h`; tightly coupled to exact node-string format and internal widget node structure, so legitimate GTK internal changes require synchronized `.nodes` updates.

