# Research: sources/desktop/gtk/testsuite/gtk/filterlistmodel-exhaustive.c

Source group: `group-010758-ba507ffde320`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gtk/entry.c`
- **Purpose:** Verifies `GtkEditable`/`GtkEntry` signal semantics for insert/delete/edit operations.
- **Important symbols/config:** `EntryData`, global `serial`, callbacks `notify`, `insert_text`, `delete_text`, `changed`; tests `/entry/delete`, `/entry/insert`, `/entry/editable`.
- **Dependencies:** GTK editable API, GObject signals, GLib test assertions.
- **Integration role:** Guards ordering and state contracts between mutation signals and property notifications.
- **Risks:** Sensitive to signal emission order or cursor/selection semantics changes; relies on exact counts and ordering.
- **Study notes:** Clear pre-state (`insert-text`/`delete-text`) vs post-state (`notify::*`/`changed`) contract checks.

### `sources/desktop/gtk/testsuite/gtk/enumlist.c`
- **Purpose:** Tests `GtkEnumList` over normal, negative-valued, and gapped enums.
- **Important symbols/config:** `gtk_enum_list_new`, `gtk_enum_list_find`, `GtkEnumListItem` getters; tests `/enum-list/basic`, `/negative`, `/gaps`.
- **Dependencies:** `GListModel`, GTK enum metadata.
- **Integration role:** Ensures enum-backed list models are stable for UI choices and data binding.
- **Risks:** Fails if enum definitions/order/counts change (intentional ABI/API drift detection).
- **Study notes:** Good reference for expected handling of negative enum values and invalid lookup positions.

### `sources/desktop/gtk/testsuite/gtk/expression.c`
- **Purpose:** Broad conformance suite for `GtkExpression`, watches, binding, nested/subwatch behavior, and lifetime handling.
- **Important symbols/config:** `gtk_property_expression_new`, `gtk_cclosure_expression_new`, `gtk_expression_watch`, `gtk_expression_bind`, `gtk_try_expression_new`, many `/expression/*` tests.
- **Dependencies:** GTK expression framework, `GtkStringFilter`, `GtkFilterListModel`, `GValue`, closures.
- **Integration role:** Protects declarative binding/evaluation behavior used by list/filter/sorter/view models.
- **Risks:** High complexity; brittle around watch invalidation, object destruction timing, and `this` semantics.
- **Study notes:** Especially valuable tests: `nested`, `nested-this-destroyed`, `bind-child`, `double-bind`, `try`.

### `sources/desktop/gtk/testsuite/gtk/filefilter.c`
- **Purpose:** Validates `GtkFileFilter` matching, builder parsing, and `GVariant` serialization.
- **Important symbols/config:** pattern/suffix/MIME tests, `gtk_file_filter_to_gvariant`, XML builder inputs; `/filefilter/*`.
- **Dependencies:** GTK filter API, `GFileInfo`, content-type helpers, `GtkBuilder`.
- **Integration role:** Ensures file chooser filtering and persisted filter representations are consistent.
- **Risks:** String-serialized variant comparisons can be fragile if representation order changes.
- **Study notes:** `test_variant_no_name` is a robustness sweep over many additive combinations.

### `sources/desktop/gtk/testsuite/gtk/filter.c`
- **Purpose:** Tests filter primitives (`custom`, `string`, `bool`, `any`, `every`) with `GtkFilterListModel`.
- **Important symbols/config:** number tagging via `GQuark`, helpers (`get_spelled_out`), tests for match modes, invert, and disposal.
- **Dependencies:** `GtkFilterListModel`, `GtkStringFilter`, `GtkBoolFilter`, `GtkMultiFilter`.
- **Integration role:** Verifies filter composition logic used in model-driven widgets.
- **Risks:** Depends on exact text generation and filter semantics; locale pinned to `"C"` to reduce drift.
- **Study notes:** Useful example of expression-backed string filtering and multifilter behavior.

### `sources/desktop/gtk/testsuite/gtk/filterlistmodel-exhaustive.c`
- **Purpose:** Randomized/exhaustive validation of `GtkFilterListModel` change signaling and equivalence properties.
- **Important symbols/config:** `ensure_updated`, `assert_items_changed_correctly`, model variants (`N_MODELS=8`), filter variants (`N_FILTERS=5`).
- **Dependencies:** Main loop iteration, `GtkFilterListModel`, `GtkEveryFilter`, `GtkFlattenListModel`, `GtkSectionModel`.
- **Integration role:** Stress-tests incremental/non-incremental and deferred setup paths for correctness.
- **Risks:** Random tests can be hard to debug; asynchronous behavior requires careful event draining.
- **Study notes:** Strong reference for validating `items-changed`/`notify::n-items` consistency.

### `sources/desktop/gtk/testsuite/gtk/filterlistmodel.c`
- **Purpose:** Deterministic unit tests for `GtkFilterListModel` content and emitted change patterns.
- **Important symbols/config:** `changes_quark` string log, `assert_changes`, custom test objects (`GtkMutableStringObject`, `GtkBoolObject`), watch-items tests.
- **Dependencies:** `GtkFilterListModel`, `GtkCustomFilter`, `GtkStringFilter`, `GtkAnyFilter`/`GtkEveryFilter`.
- **Integration role:** Validates semantic deltas and signal behavior crucial for list UI updates.
- **Risks:** Encoded expected change strings are tightly coupled to current emission strategy.
- **Study notes:** `watch-items-signaling` isolates regression surface for item property mutation propagation.

### `sources/desktop/gtk/testsuite/gtk/flattenlistmodel.c`
- **Purpose:** Tests `GtkFlattenListModel` flattening behavior across add/remove/splice in parent and child models.
- **Important symbols/config:** helper mutators (`splice`, `insert`, `add_store`), `assert_changes` signal log.
- **Dependencies:** `GListStore` of `G_TYPE_LIST_MODEL`, `GtkFlattenListModel`.
- **Integration role:** Protects correctness of hierarchical model flattening used by higher-level composite views.
- **Risks:** Expected event-position strings may break with internal optimization changes.
- **Study notes:** Good blueprint for reasoning about positional deltas in nested list updates.

### `sources/desktop/gtk/testsuite/gtk/floating.c`
- **Purpose:** Confirms floating reference lifecycle semantics for GTK widgets.
- **Important symbols/config:** `g_object_is_floating`, `g_object_ref_sink`, `g_object_force_floating`, destroy signal probe.
- **Dependencies:** GObject refcount/floating mechanics, `GtkLabel`.
- **Integration role:** Guards ownership expectations in object construction/container adoption.
- **Risks:** Uses legacy-ish floating behavior; implementation changes in object ownership policy can break assumptions.
- **Study notes:** Minimal but precise check for sink/unsink transitions and final destruction.

### `sources/desktop/gtk/testsuite/gtk/flowbox.c`
- **Purpose:** Regression test for historical `gtk_flow_box_measure()` crash (#2702).
- **Important symbols/config:** custom `GtkFlowBoxChild` with `css-name`, vertical orientation, zero row spacing, delayed show loop.
- **Dependencies:** `GtkFlowBox`, main loop timing.
- **Integration role:** Crash-prevention smoke test around measure/allocation.
- **Risks:** Time-based wait (`500ms`) can be flaky on overloaded CI.
- **Study notes:** Focused “construct + realize + destroy” crash reproducer pattern.

### `sources/desktop/gtk/testsuite/gtk/fnmatch.c`
- **Purpose:** Tests GTK private glob/fnmatch helpers, including UTF-8, ranges, escaping, and case-insensitive pattern generation.
- **Important symbols/config:** `_gtk_fnmatch`, `_gtk_make_ci_glob_pattern`, platform-conditional `DO_ESCAPE`.
- **Dependencies:** Private header `gtk/gtkprivate.h`, path separator macros.
- **Integration role:** Validates matching logic used by filters and icon lookup style code paths.
- **Risks:** Private API coupling; platform-dependent behavior differences are intentional.
- **Study notes:** Comprehensive edge-case table; good for fuzzing seed ideas.

### `sources/desktop/gtk/testsuite/gtk/gestures.c`
- **Purpose:** Deep event propagation and gesture-state machine tests (capture/target/bubble, claims, grouping, legacy controllers).
- **Important symbols/config:** synthetic event injection (`Gdk*Event` instances), `PointState`, `add_gesture`, many `/gestures/*` tests.
- **Dependencies:** GTK gestures/controllers, GDK event internals (`gdkeventsprivate.h`).
- **Integration role:** Ensures controller ordering and sequence claiming contracts for interactive widgets.
- **Risks:** Uses private event structs and manual injection; high fragility across backend/internal changes.
- **Study notes:** Several multitouch/grab tests are `#if 0`, indicating known instability or unresolved behavior.

### `sources/desktop/gtk/testsuite/gtk/grid-layout.c`
- **Purpose:** Verifies `GtkGridLayout` measure/allocation math with fixed-size synthetic children.
- **Important symbols/config:** custom `GtkGizmo` widget with deterministic measure/allocate, tests for row/column/span/homogeneous/simple layouts.
- **Dependencies:** `GtkLayoutManager`, `GtkGridLayout`, layout child APIs.
- **Integration role:** Protects layout algorithm correctness independent of real widget variability.
- **Risks:** Assertions encode exact allocation outcomes; internal distribution policy tweaks will fail tests.
- **Study notes:** Excellent minimal harness for layout engine behavior.

### `sources/desktop/gtk/testsuite/gtk/grid.c`
- **Purpose:** Tests `gtk_grid_attach_next_to()` placement heuristics and tie-breaking.
- **Important symbols/config:** `gtk_grid_query_child` checks for computed `(left, top, width, height)`.
- **Dependencies:** `GtkGrid`, `GtkLabel`.
- **Integration role:** Guards auto-placement behavior used by UI builders/manual layout code.
- **Risks:** Heuristic-sensitive; may fail if placement strategy intentionally changes.
- **Study notes:** Includes cases around unrelated sibling occupancy and spanning interactions.

### `sources/desktop/gtk/testsuite/gtk/gtktreemodelrefcount.c`
- **Purpose:** Implements a test-only `GtkTreeStore` subclass that records per-node `ref_node`/`unref_node` activity.
- **Important symbols/config:** `GtkTreeModelRefCountPrivate::node_hash`, `NodeInfo.ref_count`, overrides for `GtkTreeModelIface`, cleanup on `row-deleted`.
- **Dependencies:** Deprecated `GtkTreeModel`/`GtkTreeStore` APIs, `GHashTable`, iter internals (`iter->user_data` uniqueness assumption).
- **Integration role:** Utility backend for tree-view tests requiring reference-count observability.
- **Risks:** Explicitly depends on `GtkTreeStore` iter representation; brittle if iter internals change.
- **Study notes:** `check_level`/`check_node` support assert and non-assert validation modes.

### `sources/desktop/gtk/testsuite/gtk/gtktreemodelrefcount.h`
- **Purpose:** Public test helper interface/macros for `GtkTreeModelRefCount`.
- **Important symbols/config:** type macros, creation API, dump/check APIs, inline assertion helpers (`assert_entire_model_unreferenced`, etc.).
- **Dependencies:** GTK tree model types; paired with the `.c` implementation.
- **Integration role:** Reusable assertions for legacy tree model reference-behavior tests.
- **Risks:** Helper macros assume model semantics from the specialized subclass, not generic models.
- **Study notes:** Inline helpers encode common test expectations succinctly.

### `sources/desktop/gtk/testsuite/gtk/icontheme.c`
- **Purpose:** Comprehensive icon theme lookup tests: fallback chains, symbolic/regular forcing, RTL variants, size selection, inheritance, and lookup order tracing.
- **Important symbols/config:** `get_test_icontheme`, `assert_icon_lookup*`, `LOOKUP_ORDER_TEST` subprocess+`GTK_DEBUG_ICONTHEME` stderr matching.
- **Dependencies:** `GtkIconTheme`, `GtkIconPaintable`, filesystem test assets (`G_TEST_DIST`, `G_TEST_SRCDIR`).
- **Integration role:** Ensures stable icon resolution algorithm and naming fallback behavior.
- **Risks:** Asset-path and debug-log-string dependent; can be brittle if diagnostics or theme assets change.
- **Study notes:** Lookup-order tests are particularly strong for regression detection in search precedence.

### `sources/desktop/gtk/testsuite/gtk/imcontext.c`
- **Purpose:** Tests IM context surrounding-text retrieval/deletion for both `GtkText` and `GtkTextView`.
- **Important symbols/config:** private accessors (`gtk_text_get_key_controller`, `gtk_text_view_get_key_controller`), `gtk_im_context_get_surrounding_with_selection`, delete-surrounding operations.
- **Dependencies:** GTK IM APIs, private text headers (`gtktextprivate.h`, `gtktextviewprivate.h`), locale setup.
- **Integration role:** Validates IME integration points critical for composition/edit behavior.
- **Risks:** Private-header coupling; selection/cursor offset semantics are sensitive to text buffer behavior.
- **Study notes:** Good examples of offset handling across single-line editable and multiline buffer contexts.

### `sources/desktop/gtk/testsuite/gtk/label.c`
- **Purpose:** Verifies label text parsing for markup + mnemonics + underline interactions, including produced Pango attributes.
- **Important symbols/config:** attribute pretty-printers (`print_attribute`, `print_attr_list`), tests `/label/markup-parse`, `/underline-parse`, `/parse-more`.
- **Dependencies:** GTK label/layout APIs, Pango attribute introspection.
- **Integration role:** Guards user-visible text rendering and accelerator parsing behavior.
- **Risks:** Hardcoded serialized Pango attribute output can be fragile to styling/default attribute changes.
- **Study notes:** Useful reference for how `use_markup` and `use_underline` combine and affect mnemonic extraction.

