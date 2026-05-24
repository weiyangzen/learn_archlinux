# Research: sources/desktop/qtbase/tests/auto/tools/qmake/testdata/duplicateLibraryEntries/duplib.pro

Source group: `group-016583-142abd5fe935`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/tools/qmake/testdata/duplicateLibraryEntries/duplib.pro`

**Purpose**
- Minimal qmake test fixture to verify that duplicate `LIBS` entries are preserved in-order, not deduplicated or reordered.

**Important symbols / configuration**
- `LIBS = -lqui -lqtest -lqui`
  - Intentionally repeats `-lqui` before and after `-lqtest`.
- `CONFIG -= link_prl`
  - Disables PRL-based link dependency expansion so the test isolates raw `LIBS` handling.
- `JOINEDLIBS = $$join(LIBS, "_")`
  - Converts list into a single comparable string.
- `!contains(JOINEDLIBS, -lqui_-lqtest_-lqui) { message("FAILED: duplibs") }`
  - Fails (via diagnostic message) if exact duplicate-preserving sequence is not present.

**Dependencies**
- qmake language built-ins:
  - Variable expansion/list semantics (`LIBS`, `CONFIG`)
  - Functions/tests: `join()`, `contains()`, negation `!`
  - `message()` output for test diagnostics
- No external code/library linkage is required for this fixture itself; it is parser/variable-behavior focused.

**Integration role**
- Part of QtBase qmake auto-test data under `duplicateLibraryEntries`.
- Acts as a regression guard for qmake behavior where duplicate libs may be required for link resolution in some toolchains/order-dependent linkers.

**Risks / edge cases**
- Uses `contains()` (substring/regex-style match behavior) rather than strict equality; could theoretically pass if unexpected extra tokens still include the target subsequence.
- Diagnostic-only failure pattern (`message`) depends on surrounding test harness interpretation of output.
- If qmake list normalization changes globally, this fixture will surface behavior shifts but not explain root cause.

**Study notes**
- This test is specifically about **list preservation** semantics, not link success.
- `CONFIG -= link_prl` is key to avoid hidden transformations from `.prl` processing.
- Useful reference when debugging qmake-generated linker command differences involving repeated `-l...` flags.

