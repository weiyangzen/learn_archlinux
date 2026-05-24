# Research: sources/desktop/gtk/tests/testtreecolumnsizing.c

Source group: `group-010720-9da24bbe0308`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/tests/teststack.c`
- **Purpose:** Interactive `GtkStack` exercise app for child switching, transitions, homogeneity, page metadata, and navigation button sensitivity.
- **Important symbols/config:** Global `stack/switcher/sidebar/w1`; callbacks `set_visible_child*`, `toggle_*`, `on_back_button_clicked`, `on_forward_button_clicked`; transition duration set to `1500ms`; page names `"1"`, `"2"`, `"3"`.
- **Dependencies:** GTK widgets (`GtkStack`, `GtkStackSwitcher`, `GtkStackSidebar`, `GtkTreeView`, `GtkListStore`), GObject property updates on `GtkStackPage`.
- **Integration role:** Manual regression surface for stack APIs and page properties (`needs-attention`, `icon-name`) plus `notify::visible-child-name` behavior.
- **Risks/study notes:** Uses globals and infinite main loop; transition type assumes enum index matches combo selection; hardcoded page sequence in back/forward logic.

## `sources/desktop/gtk/tests/teststackedheaders.ui`
- **Purpose:** UI definition demonstrating stacked titlebars (`header_stack`) synchronized with stacked content (`page_stack`).
- **Important symbols/config:** Two header pages (`main`, `secondary`), `GtkStackSwitcher` bound to `page_stack`, page names/titles (`page1`, `page2`, `secondary`), titlebar buttons (`new_btn`, `back_btn`).
- **Dependencies:** GTK Builder XML objects (`GtkWindow`, `GtkStack`, `GtkHeaderBar`, `GtkScrolledWindow`, `GtkLabel`).
- **Integration role:** Declarative fixture for stacked header/content navigation patterns and builder parsing.
- **Risks/study notes:** Behavior wiring (when to switch header stack page) is not in this file; must be provided by controller code elsewhere.

## `sources/desktop/gtk/tests/testsuspended.c`
- **Purpose:** Minimal probe for `GtkWindow:suspended` state and notifications.
- **Important symbols/config:** `report_suspended_state`, `suspended_changed_cb`, signal `notify::suspended`.
- **Dependencies:** `GtkWindow`, main-context iteration loop, `gtk_window_is_suspended()`.
- **Integration role:** Verifies lifecycle/suspension signaling from backend/compositor integration.
- **Risks/study notes:** Environment-dependent (platform may never emit useful suspended transitions during test run).

## `sources/desktop/gtk/tests/testswitch.c`
- **Purpose:** Demonstrates `GtkSwitch` states, sensitivity, property binding, and async “pending state” UX.
- **Important symbols/config:** `boolean_to_text` transform binding; delayed setter via `set_state` + `g_timeout_add_full(2000)`; spinner sync in `sw_delay_notify`.
- **Dependencies:** GTK switch/label/spinner/check button; GObject binding APIs.
- **Integration role:** Exercises distinction between `active` and `state`, especially delayed state confirmation patterns.
- **Risks/study notes:** Timeout IDs stored in object data; handler is on generic `"notify"` (broader than needed); useful for testing state race/cancel paths.

## `sources/desktop/gtk/tests/testtextscroll.c`
- **Purpose:** Tests `GtkTextView::scroll_to_mark` semantics with configurable margin/alignment and forward/backward marker navigation.
- **Important symbols/config:** Global controls `_margin/_align/_xalign/_yalign`; mark `"mimi"`; highlight tag `"hihi"` over line range.
- **Dependencies:** `GtkTextBuffer` search APIs (`forward_search`, `backward_search`), marks/tags, spin/check buttons.
- **Integration role:** Manual validation of text scrolling behavior and viewport placement options.
- **Risks/study notes:** Infinite loop with no quit handling; search delimiter hardcoded (`"\n-----"`), so behavior depends on loaded text content.

## `sources/desktop/gtk/tests/testtexture.c`
- **Purpose:** Custom widget (`GtkTextureView`) test for measuring/snapshotting a `GdkTexture`.
- **Important symbols/config:** Type `GTK_TYPE_TEXTURE_VIEW`; overrides `measure`, `snapshot`, `finalize`; texture loaded from CLI path.
- **Dependencies:** GTK widget subclassing, GSK snapshot path, `gdk_texture_new_from_file`.
- **Integration role:** Verifies custom rendering pipeline and texture lifetime management in a lightweight widget.
- **Risks/study notes:** Ownership is manually assigned (`((GtkTextureView*)view)->texture = ...`), bypassing property API; no scaling logic beyond clipping/centering.

## `sources/desktop/gtk/tests/testtextview.c`
- **Purpose:** Text rendering demo for RGBA foreground/background/paragraph tags with custom checkerboard background layer.
- **Important symbols/config:** Subclass `MyTextView` overrides `snapshot_layer`; tags: `italic`, `bold`, `x-large`, `semi_*`, `word_wrap`; child anchor and overlay widgets.
- **Dependencies:** GTK text APIs, Pango style/weight/scale, snapshot drawing primitives.
- **Integration role:** Regression sample for translucent text backgrounds and text-view layering hooks.
- **Risks/study notes:** Infinite main loop; strong coupling to tag names and custom snapshot assumptions.

## `sources/desktop/gtk/tests/testtextview2.c`
- **Purpose:** Stress tests text marks and cursor movement under periodic updates.
- **Important symbols/config:** `marks[]` array per character offset; `toggle_mark` every ~16ms; optional wandering cursor (`move_insert`); controllable single mark (`the_mark`) with visibility/position toggles.
- **Dependencies:** `GtkTextBuffer`, mark APIs, periodic GLib timeouts.
- **Integration role:** Validates mark visibility and cursor-update robustness under high-frequency mutations.
- **Risks/study notes:** Potentially heavy UI churn for large text; cleanup for allocated marks/timeouts is basic and test-oriented.

## `sources/desktop/gtk/tests/testtooltips.c`
- **Purpose:** Broad tooltip behavior testbed across widgets, rich markup, custom widgets, tree/text hit-testing, and drawing area regions.
- **Important symbols/config:** Custom tooltip widget type `MyTooltip`; multiple `query-tooltip` callbacks; rectangle hit map for drawing area; asserts on text/markup escaping.
- **Dependencies:** GTK tooltip API, tree view/text view coordinate translation, cairo drawing.
- **Integration role:** End-to-end manual coverage for tooltip content sources and context-sensitive lookup.
- **Risks/study notes:** Large mixed scenario file; custom tooltip widgets are `ref_sink`’d and reused, so lifecycle assumptions are important.

## `sources/desktop/gtk/tests/testtransform.c`
- **Purpose:** Demonstrates `GtkFixed` child transforms with 3D translation, perspective, and rotation.
- **Important symbols/config:** `gsk_transform_translate_3d`, `gsk_transform_perspective`, `gsk_transform_rotate`, `gsk_transform_rotate_3d`; transform applied both to button and enclosing frame.
- **Dependencies:** GTK fixed layout + GSK transform APIs + Graphene vectors/points.
- **Integration role:** Visual regression for transform composition and nested transformed nodes.
- **Risks/study notes:** Reused transform build sequence duplicated; no explicit unref of transforms shown (test code pattern).

## `sources/desktop/gtk/tests/testtreechanging.c`
- **Purpose:** Randomized mutation “dance” for `GtkTreeView`/`GtkTreeStore` with sanity checks for cursor/selection invariants.
- **Important symbols/config:** Row count bookkeeping via object data `"rows"`; operations `add/delete/expand/collapse/select/unselect/reset_model`; invariant checks using `GtkTreeRowReference`.
- **Dependencies:** Tree model/view APIs, selection APIs, idle callback loop.
- **Integration role:** Fuzz-like stress test for model/view synchronization under continuous structural churn.
- **Risks/study notes:** Assertions can terminate quickly on edge regressions (by design); random behavior complicates reproducibility without fixed seed.

## `sources/desktop/gtk/tests/testtreecolumns.c`
- **Purpose:** Complex test harness for dynamic tree view column attachment/reordering across multiple views/windows.
- **Important symbols/config:** Custom `ViewColumnModel` implementing `GtkTreeModel`, `GtkTreeDragSource`, `GtkTreeDragDest`; `move_row` routes (`left`, `top_right`, `bottom_right`); `columns-changed` diff logic.
- **Dependencies:** Tree DnD row-data APIs, list/tree stores, column objects (`GtkTreeViewColumn`) treated as model payload.
- **Integration role:** Exercises column lifecycle, drag/drop moves, and synchronization between model representations and actual view columns.
- **Risks/study notes:** Explicitly marked as intentionally confusing; high complexity and manual path/order logic make it brittle but useful for edge-case coverage.

## `sources/desktop/gtk/tests/testtreecolumnsizing.c`
- **Purpose:** Tests tree column resizing/expand policies under varying content.
- **Important symbols/config:** Expand modes via combo (`NO_EXPAND`, `SINGLE_EXPAND`, etc.); optional long-content row toggle to force scrollbar/width pressure.
- **Dependencies:** `GtkTreeViewColumn::expand`, resizable columns, list store with fixed columns.
- **Integration role:** Manual matrix for column allocation behavior when multiple columns claim extra width.
- **Risks/study notes:** Selection logic depends on string matching of combo labels; useful to compare backend/theme differences.

## `sources/desktop/gtk/tests/testtreednd.c`
- **Purpose:** Minimal drag-and-drop example from tree model rows to external drop target label.
- **Important symbols/config:** `MyModel` (`GtkListStore` subclass) overrides `drag_data_get` to export plain `G_TYPE_STRING`; `GtkDropTarget` accepts same type.
- **Dependencies:** GTK tree DnD source APIs and event controller drop target APIs.
- **Integration role:** Verifies conversion from row selection to content provider payload and drop reception.
- **Risks/study notes:** Infinite loop/no quit handler; source model only customizes export path, not robust for more complex payloads.

## `sources/desktop/gtk/tests/testtreeedit.c`
- **Purpose:** Demonstrates editable/sensitive cell renderers, per-cell area controls, and mixed renderer columns.
- **Important symbols/config:** Model columns include text/editable/sensitive/icons/progress; callbacks `edited`, `editable_toggled`, `sensitive_toggled`; area cell properties toggled (`align`, `expand`, `fixed-size`).
- **Dependencies:** `GtkTreeStore`, `GtkCellArea`, multiple renderer types (`text`, `pixbuf`, `toggle`, `progress`), gesture for deselect-on-empty-click.
- **Integration role:** Functional test for renderer property propagation and interactive tree editing behavior.
- **Risks/study notes:** Deprecation-guarded APIs; control panel directly manipulates `GtkCellArea` internals, useful but easy to misinterpret as app architecture guidance.

## `sources/desktop/gtk/tests/testtreeflow.c`
- **Purpose:** Incremental reflow stress test for list model under frequent random insert/delete operations.
- **Important symbols/config:** `futz_row` random operation; timer-driven `futz` every second plus manual “Futz!!” trigger; protected selected row from mutation.
- **Dependencies:** `GtkListStore`, random generator `GRand`, selection APIs.
- **Integration role:** Detects rendering/performance issues in repeated model churn and re-layout.
- **Risks/study notes:** Contains unreachable code in modify branch (`return` before modify logic), so mutation coverage is insert/delete only.

## `sources/desktop/gtk/tests/testtreefocus.c`
- **Purpose:** Multi-column toggle tree showcasing focus/selection and per-row renderer behavior in hierarchical data.
- **Important symbols/config:** `TreeStruct` holiday dataset; toggle callbacks per person column; `VISIBLE_COLUMN` hides toggles on month rows; `WORLD_COLUMN` controls activatability; custom indicator sizing in Dave column.
- **Dependencies:** `GtkTreeStore`, multiple toggle renderers, fixed-width columns.
- **Integration role:** Regression surface for focus, toggle activation, visibility binding, and expanded tree interaction.
- **Risks/study notes:** Static dataset with many booleans; duplicated callback patterns suggest maintenance overhead.

## `sources/desktop/gtk/tests/testtreemodel.c`
- **Purpose:** Microbenchmark for list/tree store insertion strategies and optional memory usage reporting.
- **Important symbols/config:** CLI options `--repeats/-r`, `--max-size/-m`; test cases for append/prepend/random insert (flat/deep), sorted vs unsorted; timer output table.
- **Dependencies:** GLib `GOptionContext`, `GTimer`, optional `mallinfo`.
- **Integration role:** Performance profiling utility for model operations, not UI behavior.
- **Risks/study notes:** `mallinfo` is optional/legacy; deep insert uses `gtk_tree_model_foreach` to find nth row, potentially expensive by design.

## `sources/desktop/gtk/tests/testtreepos.c`
- **Purpose:** Tests hit detection of specific cell renderer (icon) within a tree row at pointer coordinates.
- **Important symbols/config:** `clicked_icon` computes per-cell bounds and manual indent compensation (including hardcoded expander size); capture-phase click gesture.
- **Dependencies:** Tree view coordinate conversion APIs, cell layout/position APIs.
- **Integration role:** Validates row/cell mapping logic for custom click handling in complex columns.
- **Risks/study notes:** Hardcoded expander metrics are fragile against internal GTK changes/themes.

## `sources/desktop/gtk/tests/testtreesort.c`
- **Purpose:** Demonstrates sorting/search behavior with `GtkTreeStore` and nested `GtkTreeModelSort` wrappers across multiple windows.
- **Important symbols/config:** Dataset arrays `data`/`childdata`; sortable columns with sort IDs; `switch_search_method` toggles between custom search entry and default search.
- **Dependencies:** `GtkTreeStore`, `GtkTreeModelSort`, tree view column sorting/search entry APIs.
- **Integration role:** Comparison harness for base model vs one-layer vs two-layer sorted wrappers.
- **Risks/study notes:** Reuses `model` after unref in code path near end (test-style roughness); includes legacy/deprecation-guarded patterns.

## `sources/desktop/gtk/tests/testtreeview-plan.txt`
- **Purpose:** Manual checklist for validating `GtkTreeView` and related model/column/selection/cell-renderer behaviors.
- **Important symbols/config:** Test dimensions: model swapping, column visibility/sizing/title/justification, expand/collapse, scrolling/autosize, selection modes, key nav (noted FIXME).
- **Dependencies:** Intended for `testtreeview` with `--gtk-debug=tree`.
- **Integration role:** Human QA guide complementing automated smoke checks in code.
- **Risks/study notes:** Non-formal and incomplete (explicit FIXME), so should be paired with modern automated tests.

## `sources/desktop/gtk/tests/testtreeview.c`
- **Purpose:** Large interactive sandbox for `GtkTreeView` with switchable models/column layouts plus embedded automated mutation smoke tests.
- **Important symbols/config:** Model variants (`TREE/LIST/SORTED/EMPTY/NULL`), column presets (`NONE/ONE/LOTS`), callbacks for toggle/edit, custom `GtkTreeModelTypes` implementation of `GtkTreeModel`.
- **Dependencies:** Broad GTK tree APIs, pixbuf/XPM use, DnD row data, GLib type system introspection.
- **Integration role:** Central exploratory regression app for model/view, sorting wrappers, renderer behaviors, DnD, and model transitions.
- **Risks/study notes:** Mixes legacy and intentionally “bad example” patterns; some TODO/FIXME paths (e.g., editing through `GtkTreeModelSort` not implemented).

## `sources/desktop/gtk/tests/testupload.c`
- **Purpose:** Memory texture upload/conversion playground across `GdkMemoryFormat` variants and row padding.
- **Important symbols/config:** Large conversion matrix (`converters[src][dest]`), swizzle/premultiply macros, `make_texture`, dynamic controls (`GtkDropDown` format, spin padding).
- **Dependencies:** GDK memory texture APIs, pixbuf loading/compositing, low-level pixel conversion routines.
- **Integration role:** Validates/illustrates upload path correctness for format conversion and stride handling.
- **Risks/study notes:** Assumes local image path `tests/portland-rose.jpg`; unsupported conversion combinations hard-fail via `g_error`.

## `sources/desktop/gtk/tests/testverticalcells.c`
- **Purpose:** Demonstrates vertically oriented cell area within a tree column for rich row layout (text + progress + fine print).
- **Important symbols/config:** Nested `TreeEntry` data hierarchy; columns for icon/info/description/fine-print/color/progress; vertical orientation via `gtk_orientable_set_orientation(area, GTK_ORIENTATION_VERTICAL)`.
- **Dependencies:** `GtkTreeStore`, `GtkCellArea`, pixbuf/text/progress renderers.
- **Integration role:** Tests non-default cell packing/orientation and large hierarchical content rendering.
- **Risks/study notes:** Large generated dataset (`populate_model` repeated 20x) can stress rendering/perf intentionally.

## `sources/desktop/gtk/tests/testvolumebutton.c`
- **Purpose:** Tests `GtkVolumeButton` interaction and grab behavior when dialog appears during use.
- **Important symbols/config:** `value_changed` signal logging; delayed `show_error` via `g_timeout_add_once(4000)` opens modal message dialog.
- **Dependencies:** `GtkVolumeButton`, dialogs, timeout scheduling.
- **Integration role:** Regression check for popup/grab robustness around volume button popovers/sliders.
- **Risks/study notes:** Infinite loop/no explicit quit path; behavior timing-sensitive.

## `sources/desktop/gtk/tests/testwidgetfocus.c`
- **Purpose:** Custom composite widget for focus/motion visualization with four button children and custom snapshot overlays.
- **Important symbols/config:** `GtkFocusWidget` subclass overrides `measure`, `size_allocate`, `snapshot`; motion controller tracks cursor and draws crosshair/text; custom CSS.
- **Dependencies:** GTK widget subclassing, event controllers, snapshot drawing, CSS provider.
- **Integration role:** Focus/hover/input-coordinate diagnostic surface for widget layout and rendering behavior.
- **Risks/study notes:** Manual child parenting/unparenting requires careful lifecycle handling; undecorated window and custom CSS may obscure platform defaults.

