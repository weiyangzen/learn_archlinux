# Research: sources/desktop/gtk/testsuite/gtk/widget-refcount.c

Source group: `group-010761-25e55bea100f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gtk/textbuffer.c`
- **Purpose:** Large integration-style test suite for `GtkTextBuffer`/`GtkTextIter` behavior: text storage, line semantics, tags, marks, clipboard, anchors, iter APIs, and undo/redo.
- **Important symbols/config:** `run_tests()`, `fill_buffer()`, `test_line_separator()`, `test_logical_motion()`, `test_clipboard()`, `test_undo0..5()`, `test_serialize_wrap_mode()`. Uses private headers `gtktexttypesprivate.h` and `gtktextbufferprivate.h` to validate `GTK_TEXT_UNKNOWN_CHAR`.
- **Dependencies:** GTK text stack (`GtkTextBuffer`, `GtkTextIter`, `GtkTextTag`, `GtkTextMark`, `GtkTextView`), GDK clipboard/texture, GLib test framework.
- **Integration role:** Acts as regression coverage for many historically fragile text-editing paths (CR/LF handling, cursor movement over grapheme clusters, tag toggle traversal, async clipboard changed signal, undo grouping and irreversible boundaries).
- **Risks:** Heavy monolithic test; some checks rely on exact offsets and may be sensitive to iterator semantics changes. Clipboard tests depend on display clipboard availability and signal timing.
- **Study notes:** Good map of expected `GtkTextBuffer` invariants: empty buffer is 1 line/0 chars, offsets are character-based, line separators normalized in motion APIs, and undo batching rules are explicit.

### `sources/desktop/gtk/testsuite/gtk/texthistory.c`
- **Purpose:** Focused unit tests for internal `GtkTextHistory` command/history engine, independent from full widget stack.
- **Important symbols/config:** `Text` harness struct, callback table `GtkTextHistoryFuncs funcs`, `Command` DSL (`INSERT`, `UNDO`, `BEGIN_USER`, `BEGIN_IRREVERSIBLE`, `SET_MAX_UNDO`, etc.), `run_test()`.
- **Dependencies:** Private header `gtktexthistoryprivate.h`, GLib (`GString`, assertions), no direct UI widgets.
- **Integration role:** Verifies undo/redo stack semantics used by text buffers: grouping typed sequences, selection restoration, modified-state transitions, irreversible barriers, max-undo truncation, and issue-specific regressions (`issue_4276`, `4575`, `5777`).
- **Risks:** Test harness mutates a parallel plain string buffer manually; correctness depends on harness mirroring engine edits exactly. `INSERT_SEQ` iterates bytes, so non-ASCII edge cases are not deeply exercised there.
- **Study notes:** Best reference for expected history state machine behavior and signal/state transitions (`can_undo`, `can_redo`, `is_modified`).

### `sources/desktop/gtk/testsuite/gtk/textiter.c`
- **Purpose:** Unit tests for `GtkTextIter` search/navigation primitives.
- **Important symbols/config:** `check_found_forward/backward()`, `test_search*()`, `test_word_boundaries()`, `test_visible_*()`, `test_cursor_positions()`, `test_sentence_boundaries()`, `test_invisible_text()`.
- **Dependencies:** `GtkTextBuffer` + `GtkTextIter`, text tags for invisibility, GLib test/assert.
- **Integration role:** Defines iterator contract for search (including case-insensitive and Unicode composition), word/sentence/cursor movement, CRLF cursor validity, and visible-only navigation with invisible tags.
- **Risks:** Some expectations are acknowledged as imperfect with `FIXME` comments (visible word boundary offsets), so behavior may intentionally reflect current implementation quirks.
- **Study notes:** Useful for understanding offsets vs glyph clusters and how `forward_*`/`backward_*` return booleans at boundaries.

### `sources/desktop/gtk/testsuite/gtk/theme-validate.c`
- **Purpose:** Sanity-check built-in GTK themes parse without CSS errors.
- **Important symbols/config:** `Theme` table (`Adwaita`, `HighContrast`, light/dark variants), `theme_parsing_error()` callback causing test failure.
- **Dependencies:** `GtkCssProvider`, CSS parser signal `"parsing-error"`.
- **Integration role:** Guards shipped theme resources from syntax/compat regressions.
- **Risks:** Only validates parsing, not visual correctness or runtime style behavior.
- **Study notes:** Minimal pattern for asserting CSS load health via `gtk_css_provider_load_named()` + parser error hook.

### `sources/desktop/gtk/testsuite/gtk/timsort.c`
- **Purpose:** Tests GTK private TimSort implementation against GLib reference sorting.
- **Important symbols/config:** `run_comparison()`, `compare_int`, `compare_pointer`, `test_integers*`, `test_pointers*`, `test_steps()`. Uses `gtk/timsort/gtktimsortprivate.h`.
- **Dependencies:** Private TimSort API (`gtk_tim_sort`, step API), `g_sort_array`, monotonic timing, locale forced to `"C"`.
- **Integration role:** Validates correctness and incremental-step invariants for algorithm used in GTK internals; includes large-random datasets.
- **Risks:** Performance messages are informative only; huge random tests can be expensive/flaky on constrained CI resources.
- **Study notes:** `test_steps()` is key for understanding incremental merge behavior and in-place mutation guarantees.

### `sources/desktop/gtk/testsuite/gtk/tooltips.c`
- **Purpose:** Verifies tooltip text/markup accessor semantics on widgets.
- **Important symbols/config:** `test_tooltips_widget_accessors()` checks `gtk_widget_set/get_tooltip_text()` and `..._markup()`.
- **Dependencies:** Basic widgets (`GtkCheckButton`, `GtkLabel`) and Pango markup escaping behavior.
- **Integration role:** Ensures conversion rules between plain text and markup are stable (`&` escaping, stripping markup to text).
- **Risks:** Narrow scope; does not test dynamic tooltip queries.
- **Study notes:** Good quick reference for expected text-vs-markup roundtrip behavior.

### `sources/desktop/gtk/testsuite/gtk/treelistmodel.c`
- **Purpose:** Stress tests `GtkTreeListModel` flattening/expansion and change-signal correctness.
- **Important symbols/config:** Quarks `number_quark`/`changes_quark`, `assert_model`, `assert_changes`, `check_model_changes()`, `test_expand/remove_some/splice/collapse-change/same-child-model`.
- **Dependencies:** `GListStore`, `GtkTreeListModel`, custom `DemoNode` GObject type, model signals (`items-changed`, `notify::n-items`).
- **Integration role:** Validates emitted diffs match actual list mutations, row expansion behavior, and tricky reuse of child models across multiple parents.
- **Risks:** Complex expectations encoded as full flattened strings can be brittle. One commented “real outcome” indicates historical ordering issue sensitivity.
- **Study notes:** Strong example of verifying model-change contracts by replaying signaled deltas into a mirror model.

### `sources/desktop/gtk/testsuite/gtk/treemodel.c`
- **Purpose:** Main wrapper for legacy `GtkTreeModel`-related suites and shared signal-monitor infrastructure.
- **Important symbols/config:** `main()` registering list/tree/sort/filter/refcount subtests; `SignalMonitor` queue-based verifier for `row-*` and `rows-reordered` signals.
- **Dependencies:** Deprecated tree model APIs, helpers declared in `treemodel.h`, GLib queues/signals.
- **Integration role:** Centralizes orchestration and enforces signal ordering/content expectations across multiple tree-model tests.
- **Risks:** Queue-based strict matching can fail noisily if unrelated signal sequences change; uses deprecated APIs by design.
- **Study notes:** Signal monitor is reusable for deterministic assertion of emitted model events.

### `sources/desktop/gtk/testsuite/gtk/treemodel.h`
- **Purpose:** Shared declarations for tree-model test modules.
- **Important symbols/config:** Test registration function prototypes and `SignalMonitor`/`SignalName` API.
- **Dependencies:** GTK tree model types.
- **Integration role:** Contract header linking independent test files to the common runner and signal checker.
- **Risks:** Minimal; drift risk if enum/prototypes diverge from implementation.
- **Study notes:** Read with `treemodel.c` to understand expected test-module interface.

### `sources/desktop/gtk/testsuite/gtk/treepath.c`
- **Purpose:** Unit tests for `GtkTreePath` creation, mutation, comparison, and navigation.
- **Important symbols/config:** `test_append`, `test_prepend`, `test_to_string`, `test_from_indices`, `test_navigation`.
- **Dependencies:** Deprecated `GtkTreePath` APIs; GLib assertions.
- **Integration role:** Verifies path depth/index integrity and ancestor/descendant semantics used throughout tree widgets/models.
- **Risks:** Mostly deterministic; limited to path logic only.
- **Study notes:** Concise coverage of core path transformations (`next`, `prev`, `up`, `down`).

### `sources/desktop/gtk/testsuite/gtk/treesorter.c`
- **Purpose:** Tests `GtkTreeListRowSorter` behavior and ordering consistency.
- **Important symbols/config:** `get_with_parents()` (builds hierarchical numeric keys), `new_numeric_sorter()`, `test_simple`, `test_compare_total_order`, `test_compare_no_order`.
- **Dependencies:** `GtkTreeListModel`, `GtkSortListModel`, `GtkTreeListRowSorter`, `GtkNumericSorter`, expression API.
- **Integration role:** Ensures tree-row sorter comparison aligns with row order and optional child-item sorter.
- **Risks:** Relies on synthetic numeric encoding and object qdata; mainly validates ordering contract, not performance.
- **Study notes:** Clear example of composing sorter over flattened tree rows.

### `sources/desktop/gtk/testsuite/gtk/treestore.c`
- **Purpose:** Extensive behavioral tests for legacy `GtkTreeStore` mutation and iterator validity.
- **Important symbols/config:** Fixture `TreeStore`, helpers `iters_equal`, `iter_position`, `check_model`; many tests for insert/remove/reorder/swap/move and invalidation; bug regressions `77977`, `698396`.
- **Dependencies:** `treemodel.h` registration interface, deprecated tree APIs, subprocess trap for expected failure case.
- **Integration role:** Regression safety net for mutable tree-store operations and persistence/invalidity of `GtkTreeIter`.
- **Risks:** Large matrix but mostly root-level scenarios; TODO notes indicate missing deeper child-level permutations.
- **Study notes:** Helpful when debugging iterator corruption or move/reorder edge cases; includes expected fatal-path behavior checks.

### `sources/desktop/gtk/testsuite/gtk/treeview.c`
- **Purpose:** Basic `GtkTreeView` regression tests for cursor, selection, sizing, and empty-model behavior.
- **Important symbols/config:** `test_bug_546005`, `test_bug_539377`, `test_select_collapsed_row`, `test_row_separator_height`, `test_selection_count`, `test_selection_empty`.
- **Dependencies:** Deprecated `GtkTreeView`/`GtkTreeSelection`, `GtkListStore`/`GtkTreeStore`, realized window for geometry checks.
- **Integration role:** Guards against crashes/incorrect selection state with invalid paths, collapsed children, and empty selections.
- **Risks:** UI geometry test depends on realized rendering (`gtk_test_widget_wait_for_draw`), potentially sensitive to theme/layout changes.
- **Study notes:** Good reference for safe handling of invalid tree paths and expected selection count semantics.

### `sources/desktop/gtk/testsuite/gtk/typename.c`
- **Purpose:** Verifies GtkBuilder type-name mangling heuristic (`TypeName` -> `symbol_get_type`).
- **Important symbols/config:** Local `type_name_mangle()` (kept in sync with `gtkbuilder.c`), dual mode via `split_first_cap`.
- **Dependencies:** GLib string/ASCII utilities only.
- **Integration role:** Protects builder’s dynamic type resolution naming rules, including acronym/capitalization edge cases.
- **Risks:** Duplication risk: local copy can diverge from production implementation if not updated.
- **Study notes:** Includes useful corner cases like `GWeatherLocation` and `GThemedIcon` split-cap variants.

### `sources/desktop/gtk/testsuite/gtk/widget-refcount.c`
- **Purpose:** Lifecycle/refcount tests for selected widgets and ownership-transfer semantics.
- **Important symbols/config:** `check_finalized` weak-ref callback; tests `popover`, `popover2`, `filechooserwidget`, `window`.
- **Dependencies:** GTK object floating references, widget destruction behavior, weak refs.
- **Integration role:** Confirms ownership contracts (e.g., popover managed by menu button, window held by GTK until destroy) and no leaks in common containment paths.
- **Risks:** Narrow sample set; does not broadly prove all widget ownership patterns.
- **Study notes:** Practical examples of floating vs sunk refs and when explicit unref is unnecessary/required.

### `sources/desktop/gtk/testsuite/gtk/widgetorder.c`
- **Purpose:** Tests widget child-list ordering and sibling linkage APIs (`insert_before/after`, reordering, self-insert no-op).
- **Important symbols/config:** Many small topology tests (`simple`, `two`, `prepend`, `reorder_*`, `no_loop`, `reorder_refcount`).
- **Dependencies:** Core `GtkWidget` parent/child/sibling APIs and raw refcount observations.
- **Integration role:** Validates internal child-list invariants, preventing loops/corruption during reorder operations.
- **Risks:** Uses direct `ref_count` inspection in one test, which is low-level and implementation-sensitive.
- **Study notes:** Strong executable spec for expected sibling pointers after each insertion/reorder operation.

