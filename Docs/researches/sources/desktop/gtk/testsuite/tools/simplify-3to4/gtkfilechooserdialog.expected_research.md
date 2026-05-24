# Research: sources/desktop/gtk/testsuite/tools/simplify-3to4/gtkfilechooserdialog.expected

Source group: `group-010806-41bf6b7d41d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/actionbar.expected`
- **Purpose:** Golden GTK4 output for `GtkActionBar` migration.
- **Important symbols/config:** Adds `<requires gtk 4.0>`, rewrites child packing to `child type="start"`, normalizes `visible` to `0`.
- **Dependencies:** GTK Builder XML, `GtkActionBar`, `GtkButton`.
- **Integration/risk/study:** Verifies `pack-type` mapping correctness; risk is wrong slot mapping (`start/end/center`) changing UI order.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/actionbar.ui`
- **Purpose:** GTK3-style input fixture for action bar conversion.
- **Important symbols/config:** Uses `<packing><property name="pack-type">start</property>`.
- **Dependencies:** GTK3 builder semantics.
- **Integration/risk/study:** Baseline for start-slot migration; risk is converter ignoring child packing block.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/assistant.expected`
- **Purpose:** Golden GTK4 conversion for `GtkAssistant`.
- **Important symbols/config:** Converts raw child+packing to explicit `GtkAssistantPage` objects with `title` and `child`.
- **Dependencies:** `GtkAssistant`, `GtkAssistantPage`, button children.
- **Integration/risk/study:** Checks structural rewrite, not just property renames; risk is page metadata loss.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/assistant.ui`
- **Purpose:** GTK3 input fixture with assistant page info in packing nodes.
- **Important symbols/config:** `packing/title`, explicit `visible=True` on child buttons.
- **Dependencies:** GTK3 assistant packing conventions.
- **Integration/risk/study:** Exercises migration from packing metadata to page object metadata.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/bin.expected`
- **Purpose:** Golden conversion for single-child container semantics.
- **Important symbols/config:** Keeps gesture child in `<child>`, moves content widget to `property name="child"`.
- **Dependencies:** `GtkFrame`, `GtkGestureClick`, `GtkButton`.
- **Integration/risk/study:** Confirms split between controller children vs content child in GTK4; risk is treating all children equally.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/bin.ui`
- **Purpose:** GTK3 input where `GtkFrame` has multiple `<child>` entries.
- **Important symbols/config:** One gesture child and one button child.
- **Dependencies:** GTK3 container parsing.
- **Integration/risk/study:** Triggers container child-role disambiguation logic.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/box.expected`
- **Purpose:** Large golden stress test for box/centerbox migration rules.
- **Important symbols/config:** Converts `expand/fill/pack-type/position` into `hexpand/vexpand/halign/valign`; rewrites end/start/center packed box into `GtkCenterBox` with `start-widget/center-widget/end-widget`; normalizes legacy class usage.
- **Dependencies:** `GtkBox`, `GtkCenterBox`, many buttons and alignment properties.
- **Integration/risk/study:** High-coverage regression fixture for layout semantics; major risk is subtle geometry regressions from expand/fill translation.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/box.ui`
- **Purpose:** Massive GTK3 input covering many packing permutations.
- **Important symbols/config:** Uses `GtkHBox/GtkVBox`, `packing` (`expand`, `fill`, `pack-type`, `position`), baseline/start/end/center valign combinations.
- **Dependencies:** GTK3 box model.
- **Integration/risk/study:** Canonical source for validating conversion heuristics under combinatorial layout cases.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/checkbutton.expected`
- **Purpose:** Golden migration for check/radio API simplification.
- **Important symbols/config:** `GtkCheckButton` retained, container child moved to window `child` property, orientation enum normalized.
- **Dependencies:** `GtkWindow`, `GtkBox`, `GtkCheckButton`.
- **Integration/risk/study:** Ensures `draw_indicator`-style legacy flags are removed safely.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/checkbutton.ui`
- **Purpose:** GTK3 input with older enum/property spellings.
- **Important symbols/config:** `orientation=GTK_ORIENTATION_VERTICAL`, `draw_indicator=1`, explicit visibility.
- **Dependencies:** GTK3 property names and enum constants.
- **Integration/risk/study:** Exercises enum/string normalization and obsolete-property pruning.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/dialog.expected`
- **Purpose:** Golden rewrite of `GtkDialog` internals.
- **Important symbols/config:** Maps internal child `"vbox"` to `"content_area"` and preserves `"action_area"`.
- **Dependencies:** Dialog internal-child conventions.
- **Integration/risk/study:** Verifies GTK4 internal-child naming changes; risk is broken dialog button layout if mapping is wrong.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/dialog.ui`
- **Purpose:** GTK3-style dialog fixture using legacy internal child `vbox`.
- **Important symbols/config:** Nested internal action area under vbox.
- **Dependencies:** GTK3 dialog template conventions.
- **Integration/risk/study:** Input for internal-child remapping logic.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/fixed.expected`
- **Purpose:** Golden conversion for `GtkFixed` child coordinates.
- **Important symbols/config:** Converts packing `x/y` into `<layout><property name="transform">translate(x,y)</property></layout>`.
- **Dependencies:** `GtkFixed`, layout transform support.
- **Integration/risk/study:** Ensures coordinate semantics preserved in GTK4 layout model.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/fixed.ui`
- **Purpose:** GTK3 input with fixed-position packing values.
- **Important symbols/config:** `packing/x` and `packing/y`.
- **Dependencies:** GTK3 fixed child packing.
- **Integration/risk/study:** Direct input for transform translation rewrite.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/grid.expected`
- **Purpose:** Golden migration for grid attach/span semantics and button class changes.
- **Important symbols/config:** Packing `left_attach/top_attach/width/height` becomes layout `column/row/column-span/row-span`; `GtkRadioButton` converted to grouped `GtkCheckButton` / `GtkToggleButton`; `expand` split into `hexpand`+`vexpand`; margin shorthand expanded.
- **Dependencies:** `GtkGrid`, switch/check/toggle/button classes.
- **Integration/risk/study:** Critical for class substitution correctness and geometry preservation.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/grid.ui`
- **Purpose:** GTK3 grid input with radio buttons and old packing keys.
- **Important symbols/config:** Uses `GtkRadioButton`, `packing` attach/size props, `expand`, `margin`.
- **Dependencies:** GTK3 grid and legacy toggle widgets.
- **Integration/risk/study:** Drives multi-rule conversion in one fixture.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/gtkfilechooserdialog.expected`
- **Purpose:** Golden template migration for `GtkFileChooserDialog`.
- **Important symbols/config:** Internal child `vbox`→`content_area`, separate `action_area`, widget child gets `vexpand=1`, gtk4 requirement injected.
- **Dependencies:** Template syntax, dialog internals, file chooser widget signals.
- **Integration/risk/study:** High-value real-world template case; risks are signal breakage or internal child misplacement.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/gtkfilechooserdialog.ui`
- **Purpose:** GTK3 template input copied from complex dialog structure.
- **Important symbols/config:** Internal `vbox`, embedded `action_area`, multiple widget signals.
- **Dependencies:** GTK3 dialog template conventions.
- **Integration/risk/study:** Regression guard for nontrivial template migration.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/headerbar.expected`
- **Purpose:** Golden migration for header bar API changes.
- **Important symbols/config:** `custom-title` becomes `title-widget`; end-packed child represented as `child type="end"`.
- **Dependencies:** `GtkHeaderBar`, detached `box1` object reference.
- **Integration/risk/study:** Ensures title widget reference survives rename.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/headerbar.ui`
- **Purpose:** GTK3 header bar input.
- **Important symbols/config:** `show-close-button`, `custom-title`, packing `pack-type=end`.
- **Dependencies:** GTK3 header bar properties.
- **Integration/risk/study:** Input for property rename and child-slot rewrite.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/image.expected`
- **Purpose:** Golden conversion for image source property.
- **Important symbols/config:** `pixbuf` rewritten to `file`; child moved into window `child` property.
- **Dependencies:** `GtkImage`, `GtkWindow`.
- **Integration/risk/study:** Checks image source migration path for file-backed assets.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/image.ui`
- **Purpose:** GTK3 image input fixture.
- **Important symbols/config:** Uses `pixbuf` property with `test.svg`.
- **Dependencies:** GTK3 image property semantics.
- **Integration/risk/study:** Exercises property rewrite correctness.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/nm-crash.expected`
- **Purpose:** Golden output for crash-regression scenario (`nm-applet` domain).
- **Important symbols/config:** Assistant child wrapped into `GtkAssistantPage`; keeps `page_type` and `complete`.
- **Dependencies:** `GtkAssistant`, domain attribute preservation.
- **Integration/risk/study:** Specifically validates converter stability on minimal/edge assistant input.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/nm-crash.ui`
- **Purpose:** Minimal GTK input reproducing historical crash pattern.
- **Important symbols/config:** Page metadata only in packing node.
- **Dependencies:** Assistant packing parsing.
- **Integration/risk/study:** Sentinel fixture for non-crashing structured rewrite.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/notebook.expected`
- **Purpose:** Golden migration for notebook page/tab pairing.
- **Important symbols/config:** Each page becomes `GtkNotebookPage` object with `child` and `tab`.
- **Dependencies:** `GtkNotebook`, `GtkNotebookPage`, tab labels.
- **Integration/risk/study:** Verifies page-tab association integrity and order.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/notebook.ui`
- **Purpose:** GTK3 notebook input with alternating `child` and `child type="tab"`.
- **Important symbols/config:** Separate nodes for pages and tabs.
- **Dependencies:** GTK3 notebook builder format.
- **Integration/risk/study:** Input for pairing logic; risk is mismatched tabs after conversion.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/office-runner.expected`
- **Purpose:** Large realistic golden conversion of an app UI.
- **Important symbols/config:** Notebook pages rewritten to `GtkNotebookPage`; grid packing→layout nodes; margin-left/right renamed to start/end; visibility normalization; legacy toggle/button options preserved where still legal.
- **Dependencies:** Many GTK widgets, translation flags, text attributes.
- **Integration/risk/study:** End-to-end regression fixture; catches cross-feature interactions missed by micro-tests.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/office-runner.ui`
- **Purpose:** GTK3 real-world input UI for broad migration coverage.
- **Important symbols/config:** Tabs, grids, labels with attributes/markup, margins, packing positions, legacy boolean/property spellings.
- **Dependencies:** Full GTK3 builder feature set.
- **Integration/risk/study:** Stress input for converter robustness and fidelity.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/overlay.expected`
- **Purpose:** Golden migration for overlay child semantics.
- **Important symbols/config:** Main content moved to `property child`; overlay child keeps `type="overlay"`; packing `pass-through` converted to `can-target=0`.
- **Dependencies:** `GtkOverlay`, overlay event targeting behavior.
- **Integration/risk/study:** Important behavioral mapping; wrong mapping changes hit-testing.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/overlay.ui`
- **Purpose:** GTK3 overlay input using `pass-through`.
- **Important symbols/config:** `packing/pass-through=True`, overlay index metadata.
- **Dependencies:** GTK3 overlay packing keys.
- **Integration/risk/study:** Source for event-target conversion checks.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/paned.expected`
- **Purpose:** Golden conversion for paned children and resize/shrink flags.
- **Important symbols/config:** Child nodes become `start-child`/`end-child` properties; packing flags map to `resize-end-child`/`shrink-start-child`.
- **Dependencies:** `GtkPaned` GTK4 child API.
- **Integration/risk/study:** Ensures behavioral equivalence of splitter resizing constraints.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/paned.ui`
- **Purpose:** GTK3 paned input fixture.
- **Important symbols/config:** Per-child packing `resize` and `shrink`.
- **Dependencies:** GTK3 paned packing model.
- **Integration/risk/study:** Drives directional mapping logic; risk is swapped start/end semantics.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/popover.expected`
- **Purpose:** Golden migration for popover modal behavior rename.
- **Important symbols/config:** `modal=0` becomes `autohide=0`.
- **Dependencies:** `GtkPopover` property model.
- **Integration/risk/study:** Checks semantic inversion/rename handling.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/popover.ui`
- **Purpose:** GTK3 input for popover property conversion.
- **Important symbols/config:** Only `modal` toggle included.
- **Dependencies:** GTK3 popover API.
- **Integration/risk/study:** Minimal targeted rename fixture.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/scale.expected`
- **Purpose:** Golden behavior around default/legacy property names.
- **Important symbols/config:** Normalizes `draw_value` to `draw-value`; preserves explicit true, drops false override in third object.
- **Dependencies:** `GtkScale` property parser.
- **Integration/risk/study:** Tests default-value folding and alias handling.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/scale.ui`
- **Purpose:** GTK input with mixed property naming and values.
- **Important symbols/config:** Empty scale, explicit `draw-value=1`, legacy `draw_value=0`.
- **Dependencies:** Property alias compatibility.
- **Integration/risk/study:** Ensures converter neither over-preserves nor loses intentional overrides.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/separator.expected`
- **Purpose:** Golden conversion for deprecated separator subclasses.
- **Important symbols/config:** `GtkVSeparator`/`GtkHSeparator` become `GtkSeparator` with orientation set only for vertical case.
- **Dependencies:** Separator class replacement logic.
- **Integration/risk/study:** Confirms class unification and default orientation assumptions.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/separator.ui`
- **Purpose:** GTK3 input with deprecated concrete separator classes.
- **Important symbols/config:** `GtkVSeparator`, `GtkHSeparator`.
- **Dependencies:** GTK3 class names.
- **Integration/risk/study:** Targeted class-migration test.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/stack.expected`
- **Purpose:** Golden migration for stack pages and homogeneous flags.
- **Important symbols/config:** Child+packing converted into `GtkStackPage` objects; `homogeneous` split into `hhomogeneous` and `vhomogeneous`; page metadata retained.
- **Dependencies:** `GtkStack`, `GtkStackSwitcher`, `GtkStackPage`.
- **Integration/risk/study:** Ensures per-page metadata survives and defaults split correctly.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/stack.ui`
- **Purpose:** GTK3 stack input fixture.
- **Important symbols/config:** Uses single `homogeneous` property and packing metadata (`name`, `title`, `icon-name`, `needs-attention`).
- **Dependencies:** GTK3 stack child packing format.
- **Integration/risk/study:** Source case for page object synthesis.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/toolbar.expected`
- **Purpose:** Golden replacement of removed `GtkToolbar` family.
- **Important symbols/config:** `GtkToolbar` → `GtkBox` with `css-classes=toolbar`; `GtkToolButton` → `GtkButton`; separator tool item → vertical `GtkSeparator`; toggle tool button → `GtkToggleButton`.
- **Dependencies:** Widget class substitution and CSS-based styling.
- **Integration/risk/study:** High-risk migration because behavior/styling shifts from specialized container to generic box.

### `sources/desktop/gtk/testsuite/tools/simplify-3to4/toolbar.ui`
- **Purpose:** GTK3 toolbar input with tool-item classes.
- **Important symbols/config:** `GtkToolButton`, `GtkSeparatorToolItem`, `GtkToggleToolButton`, `toolbar_style=both`.
- **Dependencies:** GTK3 toolbar API.
- **Integration/risk/study:** Exercises class-level migration and property carry-over limits (some toolbar-specific properties may be dropped).

