# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qapplication/tmp/README

Source group: `group-016758-6b6e8ac4e52e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qapplication/tmp/README`

**Purpose**
- Documents why this `tmp/` directory must exist in the test tree.
- Supports a `QApplication::libraryPaths()` autotest path-resolution scenario using `QDir(...).canonicalPath()`.

**Important symbols / configuration**
- `QApplication::libraryPaths()`
- `applicationDirPath + "/tmp/.."` (path under test)
- `QDir::canonicalPath()`
- Behavior detail: `canonicalPath()` triggers filesystem `stat()` on the target path.

**Dependencies**
- Depends on real filesystem state (directory presence), not just string/path logic.
- Implicit dependency on QtCore path APIs (`QDir`) and runtime app-dir resolution (`applicationDirPath`).

**Integration role**
- This directory is a test fixture artifact for `qtbase` widget/kernel autotests.
- Ensures deterministic success of canonicalization-based checks in the `qapplication` test area.

**Risks**
- If `tmp/` is removed/ignored by tooling, test may fail for environmental reasons rather than product regressions.
- Fragile to cleanup scripts or packaging that drop “empty” directories.
- Can mask intent if fixture requirement is not mirrored in test setup code.

**Study notes**
- This is an infrastructure/fixture README, not product behavior documentation.
- Key takeaway: some Qt path tests require actual directory existence because canonicalization touches FS metadata.
- When porting or sandboxing tests, preserve this directory or create it during test setup.

