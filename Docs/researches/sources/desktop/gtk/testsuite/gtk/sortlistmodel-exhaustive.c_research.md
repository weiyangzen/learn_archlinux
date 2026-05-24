# Research: sources/desktop/gtk/testsuite/gtk/sortlistmodel-exhaustive.c

Source group: `group-010760-070271fd413a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/testsuite/gtk/recentmanager.c`
- **Purpose:** Validates `GtkRecentManager` behavior for add/move/lookup/remove/purge flows, including error handling for missing mandatory `GtkRecentData` fields.
- **Important symbols/config:** `uri`/`uri2`, `AddManyClosure`, `recent_manager_add_*` tests, `gtk-recent-files-enabled=TRUE`, subprocess trap checks for warning/failure paths.
- **Dependencies:** GTK test harness (`gtk_test_init`, `g_test_add_func`), GLib main loop/signal APIs, filesystem call `g_unlink`.
- **Integration role:** Contract test for recent-files backend semantics and signal-driven update behavior (`changed`) under bulk inserts.
- **Risks:** Uses global/default recent manager and fixed `/tmp` URIs, so test isolation depends on purge/order assumptions; stderr message matching is string-fragile.
- **Study notes:** Track how `gtk_recent_manager_add_full()` validates `mime_type/app_name/app_exec`; compare with backend implementation for async `changed` emission timing.

## `sources/desktop/gtk/testsuite/gtk/regression-tests.c`
- **Purpose:** Reproduces two historical sensitivity-state regressions in widget hierarchy.
- **Important symbols/config:** Hash-named tests, `gtk_widget_set_sensitive`, assertions with `gtk_widget_get_sensitive` vs `gtk_widget_is_sensitive`.
- **Dependencies:** Core GTK widget/window APIs and GLib test runner.
- **Integration role:** Prevents regressions in propagation of effective sensitivity between parent and child.
- **Risks:** Very narrow scope; only label-in-window topology is covered.
- **Study notes:** Useful reference for difference between local property (`get_sensitive`) and computed state (`is_sensitive`).

## `sources/desktop/gtk/testsuite/gtk/revealer-size.c`
- **Purpose:** Ensures `GtkRevealer` size requests collapse/retain dimensions correctly per transition type.
- **Important symbols/config:** `KEEP_HEIGHT`, `KEEP_WIDTH`, `keep_size()`, `gtk-enable-animations` toggling, transition-specific test matrix.
- **Dependencies:** GTK measurement APIs (`gtk_widget_measure`), `GtkSettings`.
- **Integration role:** Guards layout invariants for animated reveal/collapse behavior.
- **Risks:** Mutates global animation setting; if cleanup fails, later tests could inherit wrong setting.
- **Study notes:** The expected collapsed dimension depends on transition axis (`SLIDE_*` vs `NONE/CROSSFADE`).

## `sources/desktop/gtk/testsuite/gtk/scrolledwindow.c`
- **Purpose:** Verifies `min-content-*` and `max-content-*` constraints under overlay/non-overlay and policy modes.
- **Important symbols/config:** `MIN_SIZE/MAX_SIZE/BOX_SIZE`, `TestProperty` flags, scrollbar-size compensation when `GTK_POLICY_ALWAYS` and non-overlay.
- **Dependencies:** `GtkScrolledWindow`, sizing APIs, scrollbar accessors.
- **Integration role:** Regression coverage for preferred-size computation with content constraints and scrollbar policy.
- **Risks:** Assumes exact arithmetic on measured sizes; theme/platform scrollbar metrics can make tests brittle if compensation logic changes.
- **Study notes:** Key subtlety is subtracting scrollbar contribution when checking content-size semantics.

## `sources/desktop/gtk/testsuite/gtk/searchbar.c`
- **Purpose:** Confirms `GtkSearchBar` key-capture widget reference lifecycle behavior.
- **Important symbols/config:** `gtk_search_bar_set_key_capture_widget`, tests for explicit unset and captured widget destruction.
- **Dependencies:** Basic GTK object lifecycle and test APIs.
- **Integration role:** Prevents stale pointer/reference bugs in search key routing.
- **Risks:** Limited to ownership semantics; no key-event behavior coverage.
- **Study notes:** Good minimal example of expected nulling behavior after target object unref/destroy.

## `sources/desktop/gtk/testsuite/gtk/shortcuts.c`
- **Purpose:** Exercises `GtkShortcutTrigger`/`GtkShortcutAction` creation, equality, parsing, and activation/trigger matching.
- **Important symbols/config:** `key_event_new()` fabricates `GdkKeyEvent` via private structs; parse tests for `never`, keyvals, mnemonics, alternatives; action parse/activate tests.
- **Dependencies:** GTK shortcuts API, GDK display/seat/keyboard mapping, private header `gdk/gdkeventsprivate.h`.
- **Integration role:** Behavioral contract for shortcut DSL parsing and runtime matching semantics (`GdkKeyMatch`).
- **Risks:** Uses private GDK internals and synthetic events, so it is tightly coupled to internal event struct layout.
- **Study notes:** `test_trigger_trigger` is the core truth table for mnemonic vs non-mnemonic matching.

## `sources/desktop/gtk/testsuite/gtk/singleselection.c`
- **Purpose:** Deep behavioral test suite for `GtkSingleSelection` across mutations, autoselect/can-unselect modes, model replacement, persistence, sections, and signal emissions.
- **Important symbols/config:** Quarks for embedded test metadata (`number_quark`, change logs), assertion macros (`assert_model`, `assert_selection_changes`), `new_model()` normalizes initial state.
- **Dependencies:** `GListStore`, `GtkSelectionModel`, `GtkSectionModel`, `GtkSortListModel`, GLib version guards for known old GLib bugs.
- **Integration role:** Verifies both visible selection state and emitted change protocol (`items-changed`, `selection-changed`, `sections-changed`, `notify::n-items`).
- **Risks:** High coupling to exact change-signal strings/order; can fail on benign internal batching differences.
- **Study notes:** This file is effectively a spec for single-selection invariants under structural list changes.

## `sources/desktop/gtk/testsuite/gtk/slicelistmodel.c`
- **Purpose:** Validates `GtkSliceListModel` windowing behavior (offset/size), mutation propagation, bug regressions, and section handling.
- **Important symbols/config:** Similar quark/assertion infrastructure as other model tests; explicit bug tests `added_equals_removed`, `skip_amount`.
- **Dependencies:** `GListStore`, `GtkSliceListModel`, `GtkSortListModel`, section model API.
- **Integration role:** Ensures slice views remain coherent and emit correct deltas when source changes near/outside slice boundaries.
- **Risks:** Exact delta-string assertions are sensitive to implementation strategy changes.
- **Study notes:** Compare with `sortlistmodel.c` and `singleselection.c` for shared test idioms around signal auditing.

## `sources/desktop/gtk/testsuite/gtk/sorter.c`
- **Purpose:** Comprehensive tests for sorter types (`custom`, `string`, `numeric`, `multi`) including changes, stability, ordering, and builder integration.
- **Important symbols/config:** `TEST_NUMERIC` macro expands per numeric GType; `modify_sorter()` randomized mutations for stability property; spelled-out string generation to test collation behavior.
- **Dependencies:** `GtkSorter` family, `GtkSortListModel`, `GtkExpression`, GtkBuilder.
- **Integration role:** Defines expected ordering semantics and `changed` signal behavior for sort infrastructure.
- **Risks:** Some randomized tests may be harder to debug when failing; one helper (`set_expression_get_number_mod_5`) appears to set plain `get_number`, worth checking intent.
- **Study notes:** `test_stable` is key: compares multi-sorter composition against sequential stable sorts.

## `sources/desktop/gtk/testsuite/gtk/sortlistmodel-exhaustive.c`
- **Purpose:** Stress/exhaustive randomized validation of `GtkSortListModel` invariants across constructor/setter permutations and incremental mode.
- **Important symbols/config:** `N_MODELS=8` bit-encoded model setup variants; `ensure_updated`; custom signal hooks assert `items-changed` and `notify::n-items` consistency.
- **Dependencies:** `GtkSortListModel`, `GtkMultiSorter`, `GtkFlattenListModel`, `GtkStringList`, GLib randomized test helpers.
- **Integration role:** Property-based safety net ensuring sort-model consistency under frequent source/sorter churn.
- **Risks:** Randomness can produce rare failures; requires deterministic seeding strategy in CI for reproducibility.
- **Study notes:** Strong reference for validating list-model delta correctness, not just final sorted output.

## `sources/desktop/gtk/testsuite/gtk/sortlistmodel.c`
- **Purpose:** Deterministic unit/regression tests for `GtkSortListModel` CRUD updates, sorter swapping, incremental remove stress, oob access, and sections.
- **Important symbols/config:** Shared quark/change-log macros, `compare`/`compare_modulo`/`weird` comparators, `test_incremental_remove` with 100k shuffled items.
- **Dependencies:** `GListStore`, `GtkSortListModel`, custom sorters, main-loop iteration for incremental completion.
- **Integration role:** Baseline functional correctness suite complementing the exhaustive randomized file.
- **Risks:** Heavy incremental test can be expensive/flaky under constrained CI; assumes stable behavior of random removal while pending sort.
- **Study notes:** `test_sections` captures important distinction between main sorter and section sorter effects.

## `sources/desktop/gtk/testsuite/gtk/sortmodel.c`
- **Purpose:** Extensive legacy `GtkTreeModelSort` tests (deprecated APIs) for ref-counting, reorder signals, sorting correctness, and historical bug reproductions.
- **Important symbols/config:** Depends on helper infra from `treemodel.h` and `gtktreemodelrefcount.h`; many ref-count assertions across expand/collapse/cache-clear paths.
- **Dependencies:** Deprecated `GtkTreeModel*` stack, `GtkTreeView`, custom signal monitor utilities.
- **Integration role:** Protects old tree-model sorting behavior still shipped for compatibility.
- **Risks:** Complex stateful tests are brittle; heavy dependence on internal ref-count expectations and cache semantics.
- **Study notes:** Valuable for understanding how `GtkTreeModelSort` cache/reference lifecycle interacts with view expansion and row references.

## `sources/desktop/gtk/testsuite/gtk/spinbutton.c`
- **Purpose:** Checks signal emission semantics of `GtkSpinButton` for value and adjustment changes.
- **Important symbols/config:** `value_changed_count`, `adjustment_changed_count`; validates no duplicate emissions on idempotent set.
- **Dependencies:** `GtkSpinButton`, `GtkAdjustment`, property notification.
- **Integration role:** Guards public signal contract for apps relying on change notifications.
- **Risks:** Focused only on signal counts, not full numeric clamping/formatting behavior.
- **Study notes:** Explicitly distinguishes adjustment replacement notifications from range updates that reuse existing adjustment.

## `sources/desktop/gtk/testsuite/gtk/stringlist.c`
- **Purpose:** Tests `GtkStringObject`/`GtkStringList` creation, builder parsing, lookup, splice/add/remove/take/find, and signal deltas.
- **Important symbols/config:** `changes_quark` audit trail, builder XML variants (`<items>` vs newline `strings` property).
- **Dependencies:** GTK list model APIs, GtkBuilder.
- **Integration role:** Verifies model content and `items-changed` signaling for common string-list operations.
- **Risks:** Relies on exact change-string formatting; no locale/collation behavior coverage.
- **Study notes:** Good concise spec for `gtk_string_list_splice()` semantics.

## `sources/desktop/gtk/testsuite/gtk/symbolic.c`
- **Purpose:** Renders symbolic SVG icons into textures and compares against PNG references; supports outputting diff artifacts.
- **Important symbols/config:** `--output` option, `TEST_OUTPUT_SUBDIR`, `svg_to_texture()`, `reftest_compare_textures`, `.out.png`/`.diff.png` emission.
- **Dependencies:** GIO file APIs, GTK symbolic paintable snapshot API, GSK renderer, reftest compare helper.
- **Integration role:** Pixel-regression test for symbolic icon rendering pipeline and color-layer handling.
- **Risks:** Rendering can be backend/environment-sensitive; file I/O and output-dir behavior add infra dependencies.
- **Study notes:** Also usable as a one-shot converter mode (`argc > 1`) to inspect generated PNG manually.

## `sources/desktop/gtk/testsuite/gtk/templates.c`
- **Purpose:** Smoke tests many composite/template-based GTK widgets/dialogs for construct/show/destroy lifecycle correctness.
- **Important symbols/config:** `show_and_wait()` timed loop, `GTK_WIDGET_ASSERT_COMPONENTS=1`, `GSETTINGS_BACKEND=memory`, GVFS warning filter, optional unix-print tests via `HAVE_UNIX_PRINT_WIDGETS`.
- **Dependencies:** Wide GTK widget surface area, GLib main loop/log handlers, optional `gtkunixprint`.
- **Integration role:** Broad regression net for template wiring and child finalization leaks across high-level widgets.
- **Risks:** Time-based waits can be flaky on slow/headless setups; warning filtering may hide relevant messages.
- **Study notes:** Good inventory of legacy/deprecated composite widgets still expected to instantiate cleanly.

## `sources/desktop/gtk/testsuite/gtk/test-focus-chain.c`
- **Purpose:** Generates or validates keyboard focus traversal chains from `.ui` files against reference outputs.
- **Important symbols/config:** direction-extension map (`tab`, `up`, `left`, etc.), `--generate`, `generate_focus_chain()`, `check_focus_states()` for `:focus`/`:focus-within`.
- **Dependencies:** GtkBuilder UI loading, GTK focus movement signal (`move-focus`), external `diff_string_with_file` utility.
- **Integration role:** Golden-file testing for focus navigation behavior and focus-state propagation.
- **Risks:** Depends on active window focus; exits with skip code 77 in headless/no-focus conditions.
- **Study notes:** Includes loop guards (`STOP/WRAP/ABORT`) to diagnose traversal dead ends vs cycles.

## `sources/desktop/gtk/testsuite/gtk/test-link`
- **Purpose:** Shell-level link hygiene check to prevent bundled symbol leakage when not using system `librsvg`.
- **Important symbols/config:** Uses `ldd` + `grep librsvg`; falls back to `nm -D` checks for leaked `rsvg_`/`cr_` symbols.
- **Dependencies:** External tooling (`ldd`, `nm`, `grep`) and target binary path argument.
- **Integration role:** Build/test guard ensuring symbol visibility boundaries for icon stack dependencies.
- **Risks:** Tool output formats differ by platform/toolchain; heuristic greps may miss renamed symbols.
- **Study notes:** Fast sanity check, but not a full ABI/symbol export audit.

