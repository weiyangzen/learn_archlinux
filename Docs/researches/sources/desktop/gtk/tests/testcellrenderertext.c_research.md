# Research: sources/desktop/gtk/tests/testcellrenderertext.c

Source group: `group-010716-f79c380eb43e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/tests/testassistant.c`
- **Purpose:** Interactive testbed for `GtkAssistant` flows: linear, anonymous, conditional branching, looping, progress page behavior, runtime page visibility, and page reordering.
- **Key symbols/config:** `PageData`, `complete_cb()`, `prepare_callback()`, `nonlinear_assistant_forward_page()`, `looping_assistant_forward_page()`, multiple `create_*_assistant()` constructors, global `selected_branch`.
- **Dependencies:** GTK widgets/signals, timeout (`g_timeout_add`) for progress simulation, assistant page APIs (`append/insert/remove`, page types, completion state, forward-page func).
- **Integration role:** Regression/demo surface for assistant navigation semantics and dynamic page mutations under user actions.
- **Risks/study notes:** `PageData` allocations are never freed (intentional in short-lived test, but leak pattern). Forward-page logic depends on global mutable state. Useful reference for custom assistant routing and page-complete gating.

## `sources/desktop/gtk/tests/testbaseline.c`
- **Purpose:** Visual/interactive baseline-alignment test across boxes, grids, buttons, labels, entries, icons, toggles, and mixed font sizes.
- **Key symbols/config:** `baseline_pos_str[]`, callbacks for baseline row, homogeneous rows, baseline position, image pixel size; CSS classes `small/medium/large-font`.
- **Dependencies:** `GtkBox` baseline APIs, `GtkGrid` row baseline APIs, CSS provider, multiple control widgets (`GtkSpinButton`, `GtkComboBoxText`, toggles).
- **Integration role:** Manual QA harness for typography/layout baseline behavior in common container/widget mixes.
- **Risks/study notes:** Dense imperative UI setup is hard to maintain; baseline behavior can differ across fonts/themes/platform renderers. Good specimen for reproducing baseline regressions quickly.

## `sources/desktop/gtk/tests/testbaseline2.c`
- **Purpose:** Baseline layout diagnostics using a custom widget that explicitly reports baseline and paints above/below regions.
- **Key symbols/config:** `BaselineWidget` GObject type with properties `above`, `below`, `across`; custom `measure()` and `snapshot()` implementations.
- **Dependencies:** GTK widget subclassing, `GdkPaintable`-style rendering via snapshot primitives, `GtkStack` pages for boxes/grids/controls/labels scenarios.
- **Integration role:** Low-level verification tool for baseline math and container interaction with nonstandard widget metrics.
- **Risks/study notes:** Baseline calculations are hand-authored and easy to misinterpret; great for understanding `minimum_baseline`/`natural_baseline` contract in custom widgets.

## `sources/desktop/gtk/tests/testblur.c`
- **Purpose:** Demonstrates blur render effect over a container subtree with runtime radius control.
- **Key symbols/config:** `GtkBlurBox` subclass (`GtkBox`), overridden `snapshot_blur()` with `gtk_snapshot_push_blur/pop`, scale-driven `radius`.
- **Dependencies:** GTK snapshot pipeline, range/label callbacks, Pango attributes for oversized label text.
- **Integration role:** Minimal reproducible sample for blur-node behavior and redraw cost under changing effect parameters.
- **Risks/study notes:** Continuous blur updates can be expensive on slower GPUs/software renderers. No property API for `radius`; direct struct mutation is test-only style.

## `sources/desktop/gtk/tests/testborderdrawing.c`
- **Purpose:** CSS border rendering stress test for asymmetric borders, radii (`px`, `%`, huge radii), and partial-edge borders.
- **Key symbols/config:** Inline CSS classes `.one`..`.five`, `.b1`..`.b4`; all widgets are styled buttons.
- **Dependencies:** `GtkCssProvider`, style provider registration at application priority.
- **Integration role:** Visual regression fixture for border geometry/radius clipping behavior in GTK CSS engine.
- **Risks/study notes:** Purely visual; no assertions. Highly theme/CSS-engine sensitive and useful for screenshot diff workflows.

## `sources/desktop/gtk/tests/testcalendar.c`
- **Purpose:** Full-featured `GtkCalendar` example/test with option toggles and signal history display.
- **Key symbols/config:** `CalendarData`, `calendar_date_to_string()`, signal handlers for day/month/year changes, flags mapped to calendar properties (`show-heading`, `show-day-names`, `show-week-numbers`).
- **Dependencies:** `GtkCalendar`, frame/pane/layout widgets, `GDateTime` formatting.
- **Integration role:** Behavior validation for calendar signals/properties and an example for property-bound option panels.
- **Risks/study notes:** Uses static `CalendarData`; okay for single-window test. Good reference for signal sequencing and runtime property toggling.

## `sources/desktop/gtk/tests/testcellarea.c`
- **Purpose:** Multi-part tests for deprecated cell-area APIs: packing/alignment/expand, focus siblings, and background area spacing in `GtkIconView`.
- **Key symbols/config:** `simple_*`, `focus_*`, and `background_area()` sections; global renderer pointers; toggles/spins updating `GtkCellAreaBox` and icon-view spacing/padding.
- **Dependencies:** Deprecated `GtkCellRenderer`/`GtkCellArea`/`GtkIconView` stack, list stores/tree models.
- **Integration role:** Legacy compatibility and behavior regression harness for old model/view cell-layout mechanics.
- **Risks/study notes:** Deprecated APIs with limited forward relevance. Infinite main loop (`while TRUE`) depends on process termination; not a clean close lifecycle.

## `sources/desktop/gtk/tests/testcellrenderertext.c`
- **Purpose:** Matrix-style conformance test for `GtkCellRendererText` properties (alignment, padding, wrapping, ellipsization, paragraph mode, RTL/LTR).
- **Key symbols/config:** `cell_params[]` table drives all rows; `create_list_store()` maps columns 0..16; dual trees via `create_tree(FALSE/TRUE)`.
- **Dependencies:** Deprecated tree view/cell renderer APIs, Pango enums, external image `apple-red.png`.
- **Integration role:** High-value regression corpus for text cell rendering edge cases and bug-report row pinpointing.
- **Risks/study notes:** Asset path dependency may fail if run outside expected cwd. Large static table is brittle but excellent for deterministic visual checks.

## `sources/desktop/gtk/tests/testcenterbox.c`
- **Purpose:** Minimal `GtkCenterBox` behavior test with start/center/end labels and ellipsization.
- **Key symbols/config:** `gtk_center_box_set_start_widget/center_widget/end_widget`, optional RTL via `RTL` env.
- **Dependencies:** Basic GTK window/layout/label APIs.
- **Integration role:** Smoke test for center-box distribution and ellipsis handling.
- **Risks/study notes:** Very small scope; useful as a baseline before investigating more complex header/layout issues.

## `sources/desktop/gtk/tests/testcolumnview.c`
- **Purpose:** Heavy-duty `GtkColumnView` file-browser-like test with tree expansion, async directory loading throttling, filtering, sorting, dynamic extra columns, and status updates.
- **Key symbols/config:** Global queueing (`pending`, `active`), `create_directory_list()`, `create_list_model_for_file_info()`, `match_file()`, `compare_file_attribute()`, UI XML strings for factories/columns, `extra_columns[]`.
- **Dependencies:** GTK4 list-model stack (`GtkTreeListModel`, `GtkSortListModel`, `GtkFilterListModel`, `GtkSingleSelection`), GIO file metadata (`GFileInfo` attributes), GtkBuilder scope callbacks.
- **Integration role:** Comprehensive integration test for modern GTK model/view architecture and declarative factory binding.
- **Risks/study notes:** Complex async state + manual ref management is error-prone. `update_statusbar()` currently sets `G_SOURCE_CONTINUE` unconditionally, so tick callback never stops. Good study target for advanced column-view patterns.

## `sources/desktop/gtk/tests/testcombo.c`
- **Purpose:** Broad deprecated `GtkComboBox`/`GtkCellView` test suite: list/tree models, dynamic population, custom child, separators, sensitivity funcs, animated model mutation, long-text/ellipsize behavior.
- **Key symbols/config:** Many model constructors (`create_*`), separator/sensitivity funcs, `capital_animation()` timer, custom displayed-row syncing.
- **Dependencies:** Deprecated combo and cell-layout APIs, tree/list stores, timeout callbacks.
- **Integration role:** Legacy combo behavior regression fixture with many real-world edge cases.
- **Risks/study notes:** Very large imperative setup; mixed lifetimes and reused temp vars reduce readability. Timer is cleaned up, but many behaviors rely on deprecated stack.

## `sources/desktop/gtk/tests/testcombochange.c`
- **Purpose:** Focused test for combo robustness under concurrent model insert/delete/reorder operations, with operation log.
- **Key symbols/config:** Globals `model`, `contents`, `next_value`; actions `on_insert/on_delete/on_reorder`; `animation_timer()` randomized changes.
- **Dependencies:** `GtkComboBox` + `GtkListStore`, `GtkTextView` logging, `GMainLoop`.
- **Integration role:** Reproducer for selection/model-consistency issues during mutations.
- **Risks/study notes:** Timer logic uses `return n_animations > G_SOURCE_REMOVE` (non-idiomatic truthy style). Good case for validating no-crash/no-invalid-selection behavior.

## `sources/desktop/gtk/tests/testcursor.c`
- **Purpose:** Tick-driven cursor-name cycling test to verify cursor theme/lookup behavior.
- **Key symbols/config:** `names[]` cursor list, `change_cursor()` tick callback updates cursor + label counter.
- **Dependencies:** `gtk_widget_set_cursor_from_name`, frame-clock tick callbacks.
- **Integration role:** Simple runtime probe for cursor availability/rendering across backends/themes.
- **Risks/study notes:** `done` is never updated; loop exits only if externally terminated, so tick callback removal is effectively unreachable.

## `sources/desktop/gtk/tests/testdatatable.c`
- **Purpose:** Performance/stress test for large `GtkColumnView` tables (10k rows, configurable column count/widget type) with optional auto-scroll.
- **Key symbols/config:** `DataTableItem` type, CLI options (`--widget`, `--no-auto-scroll`, `--columns`, `--pages`), factory `setup/bind`, scroll helpers.
- **Dependencies:** GTK4 list model/selection/column view stack, `frame-stats.h` instrumentation hooks, `GOptionContext`.
- **Integration role:** Benchmark-style workload for rendering, virtualization, and scroll behavior under different cell widget types.
- **Risks/study notes:** Large UI workload may mask logic bugs via performance noise. `widget_type=text` introduces editable widgets in many cells, affecting perf comparability.

## `sources/desktop/gtk/tests/testdialog.c`
- **Purpose:** Dialog showcase/regression app covering message dialogs, chooser dialogs, header bars, button configurations, builder-loaded dialogs, and template-based custom dialog subclasses.
- **Key symbols/config:** `show_*` dialog constructors, `MyDialog`/`MyDialog2` template classes loading `mydialog*.ui`, global setting bind for `gtk-dialogs-use-header`.
- **Dependencies:** GtkDialog APIs, GtkBuilder file loading (`dialog.ui`, template files), settings/property binding.
- **Integration role:** Integration test for dialog API variants and template/builder interoperability.
- **Risks/study notes:** Assumes UI files exist in cwd (`g_chdir(GTK_SRCDIR)` helps in-tree). Contains duplicate button creation lines (benign but noisy). Infinite main iteration loop lacks explicit quit path.

## `sources/desktop/gtk/tests/testdnd2.c`
- **Purpose:** Advanced drag-and-drop demo with texture payloads, multi-action drops (`copy/move/ask`), async drop reads, drag icons/hotspots, and custom popover action chooser.
- **Key symbols/config:** `render_paintable_to_texture()`, `get_image_texture()`, `drag_prepare()`, async drop pipeline (`perform_drop`/`got_texture`), accept/reject timing (`delayed_deny`).
- **Dependencies:** GDK DnD APIs (`GtkDragSource`, `GtkDropTargetAsync`, `GdkContentProvider/Formats`), snapshot/render-node/cairo interop.
- **Integration role:** Rich DnD behavior test across content formats and action negotiation paths.
- **Risks/study notes:** `get_image_texture()` unrefs `paintable` even when borrowed (likely refcount hazard). Good candidate for memory/lifetime audit.

## `sources/desktop/gtk/tests/testdndresize.c`
- **Purpose:** Tests drag icon behavior under dynamic size changes and animated paintable invalidation.
- **Key symbols/config:** `GtkAnimatedIcon` paintable type, `update_size()` tick callback adjusting icon widget + hotspot, `drag_begin_non_resizing()` with invalidating paintable contents.
- **Dependencies:** GTK DnD icon APIs (`gtk_drag_icon_*`, `gdk_drag_set_hotspot`), paintable interface implementation.
- **Integration role:** Regression harness for drag-surface resizing/animation correctness during active drags.
- **Risks/study notes:** Includes internal header `gtkcssprovider.h`; fragile outside GTK source tree. Tick callbacks rely on stop flag; verify no stale callbacks after drag end.

## `sources/desktop/gtk/tests/testdropdown.c`
- **Purpose:** Demonstrates modern `GtkDropDown` usage with custom object models, custom factories, expressions, searchable lists, icon/description rows, and linked entry+dropdown behavior.
- **Key symbols/config:** `StringHolder` and `GtkStringPair` GObject types, `strings_factory_new()`, `drop_down_new_from_strings()`, expression callbacks (`get_family_name`, `get_title`), selection callbacks.
- **Dependencies:** GTK4 list/factory/expression APIs, `GListStore`, Pango font family model.
- **Integration role:** Reference implementation for replacing legacy combo patterns with dropdown/list factory architecture.
- **Risks/study notes:** Validation check in `drop_down_new_from_strings()` compares wrong vectors (`descriptions` length check uses `icons`), potential bug. Good learning file for factory separation (`factory` vs `list-factory`).

## `sources/desktop/gtk/tests/testellipsise.c`
- **Purpose:** Visualizes label ellipsization effects and size negotiation (minimum/natural/allocation) with overlay diagnostics.
- **Key symbols/config:** `combo_changed_cb()` sets `PangoEllipsizeMode`; `overlay_draw()` renders guide rectangles/dashed outlines.
- **Dependencies:** `GtkOverlay`, `GtkDrawingArea` draw func with cairo, size request/requisition APIs, Pango layout markup.
- **Integration role:** Debug aid for text truncation/layout issues and understanding allocation vs preferred sizes.
- **Risks/study notes:** Scale widget is created but not connected to behavior (likely leftover). Strong manual rendering assumptions; best used as exploratory visual tool.

## `sources/desktop/gtk/tests/testentrycompletion.c`
- **Purpose:** Multi-scenario `GtkEntryCompletion` test: simple text completion, pixbuf+text completion with custom match/selection handling, dynamic model mutation, and model-less completion behavior.
- **Key symbols/config:** `create_simple_completion_model()`, `create_completion_model()`, `match_func()`, `match_selected_cb()`, timer-driven `animation_timer()` toggling model presence and row churn.
- **Dependencies:** Deprecated entry completion API, list stores/tree models, inline XPM pixbuf.
- **Integration role:** Regression and demo bed for completion popup behavior under custom matching and runtime model instability.
- **Risks/study notes:** `animation_timer()` uses static `old_store` and frequent model detach/reattach; good for stress but noisy for deterministic testing. Timer is correctly cleaned on exit.

