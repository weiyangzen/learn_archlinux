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
