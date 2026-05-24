# Research: sources/desktop/gtk/testsuite/gtk/filtermodel.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/testsuite/gtk/filtermodel.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/testsuite/gtk/filtermodel.c/chunk-41f40180d7fa-00001-of-00002_research.md` |
| 2 | 262144-265705 | `Docs/researches/chunks/sources/desktop/gtk/testsuite/gtk/filtermodel.c/chunk-41f40180d7fa-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-41f40180d7fa-00001-of-00002`

## CHUNK Notes — `sources/desktop/gtk/testsuite/gtk/filtermodel.c` (bytes 0–262144)

### Purpose
This chunk defines a large GTK testsuite for `GtkTreeModelFilter`, focused on correctness of:
- Visibility filtering behavior across deep trees.
- Signal emission ordering/content (`row-inserted`, `row-deleted`, `row-changed`, `row-has-child-toggled`, `rows-reordered`).
- Virtual-root (`vroot`) path handling.
- Cache/reference-count behavior under expand/collapse, filtering, reorder, insert/remove.
- Regression coverage for many historical bug scenarios.

### Important Symbols / Configuration
- `LEVEL_LENGTH` = `5`: fixed branching factor used across synthetic trees.
- Tree builders:
  - `create_tree_store_set_values`, `create_tree_store_recurse`, `create_tree_store`.
- Fixture:
  - `FilterTest` (`store`, `filter`, `tree_view`, `monitor`, `block_signals`).
  - Setup variants: filtered/unfiltered, empty/filled, vroot/non-vroot, expanded/collapsed.
- Validation helpers:
  - `check_filter_model[_with_root]`, `check_filter_model_recurse`.
  - `check_level_length`, `set_path_visibility`, `strip_virtual_root`.
- Signal expectation machinery:
  - `signal_monitor_*` calls + `filter_test_append_refilter_signals[_with_vroot]`.
- Refcount-specific tests use `GtkTreeModelRefCount` and assertions like `assert_node_ref_count`, `assert_root_level_referenced`, etc.
- End-of-chunk test registration:
  - `register_filter_model_tests()` adds many `g_test_add`/`g_test_add_func` cases by category.

### Dependencies
- GTK/GLib: `gtk/gtk.h`, GObject signals, `GtkTreeStore`, `GtkListStore`, `GtkTreeModelSort`, `GtkTreeView`, `GtkTreeRowReference`.
- Local test infra:
  - `"treemodel.h"` (signal monitor + assertion helpers).
  - `"gtktreemodelrefcount.h"` (instrumented model for refcount assertions).
- Event-loop flushing in several “specific bug” tests via `g_main_context_pending/iteration`.

### Integration Role
This file is a central conformance/regression suite for `GtkTreeModelFilter` internals in GTK’s testsuite. It stress-tests interactions between:
- Child model mutations and filter projections.
- Tree view expansion state and cached levels.
- Filtering + sorting stacks.
- Row references and node lifetime/ref transfer logic.

### Risks / Fragile Areas Observed
- Heavy dependence on exact signal sequences and path remapping makes tests brittle to behavioral refactors.
- Many tests rely on view expansion/collapse side effects for cache/reference behavior; timing/order sensitivity is high.
- Several tests explicitly note known oddities (duplicate `ROW_HAS_CHILD_TOGGLED` propagation).
- Recursive visible functions and structure-dependent filters can mask edge-case regressions if not mirrored by broader randomized tests.
- File itself notes remaining coverage gaps and TODOs (iterator stamp checks, randomized models, sort+filter combinations).

### Study Notes
- Read in layers:
  1. Fixture/setup and `check_filter_model*` helpers.
  2. Filled/empty/unfiltered/vroot behavior suites.
  3. Reorder/insert/remove suites.
  4. Refcount transfer suites.
  5. `specific_bug_*` targeted regressions.
- Treat `filter_test_append_refilter_signals_recurse` as core logic for expected refilter signal synthesis.
- This is chunk `1/2`; `register_filter_model_tests()` is truncated (`g_test_a...`), so remaining registrations and possibly additional tests are in the next chunk.

### Chunk 2: `chunk-41f40180d7fa-00002-of-00002`

## `sources/desktop/gtk/testsuite/gtk/filtermodel.c` (chunk `...00002-of-00002`)

### Purpose
This chunk is the tail of the test registration function for `GtkTreeModelFilter` tests. It wires many pre-defined test callbacks into GLib’s test runner using hierarchical test paths.

### Important symbols / configuration
- `g_test_add_func(const char *testpath, GTestFunc func)`
  - Core registration API from GLib test framework.
- Test namespace structure:
  - `"/TreeModelFilter/specific/..."`
  - `"/TreeModelFilter/signal/row-changed"`
- Registered callbacks include behavior tests and regression tests (many named `specific_bug_<id>`), plus signal semantics (`test_row_changed`).
- The leading `dd_func(...)` line appears to be a partial/truncated boundary artifact from the chunk start.

### Dependencies
- GLib test framework (`g_test_add_func`).
- Callback functions referenced here (e.g., `specific_bug_659022_row_deleted_free_level`) must be defined earlier in the same file or linked translation unit.
- Implicit dependency on GTK model/filter test fixtures constructed in earlier code.

### Integration role
- Acts as the dispatch table from symbolic test path -> concrete test function.
- Defines the externally visible test inventory and naming used by test filtering/selective execution in CI and local runs.
- Organizes coverage into:
  - Specific model/filter edge cases.
  - Historical bug regressions.
  - Signal behavior checks.

### Risks
- Manual registration is brittle:
  - Missing registration silently drops a test from execution.
  - Path typos can break expected test selection conventions.
  - Function name mismatches fail at compile/link time.
- Bug-number-based naming is useful historically but can be opaque without linked issue context.
- Large flat registration blocks are easy to drift from actual coverage intent.

### Study notes
- Treat this block as the authoritative “test index” for this file.
- To understand intent quickly, follow each `specific_bug_*` callback definition and map it to failure mode being guarded.
- Path taxonomy (`specific` vs `signal`) indicates expected conceptual grouping and can guide targeted test runs.
