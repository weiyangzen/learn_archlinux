# Research: sources/virtualization-containers/moby/pkg/longpath/longpath_test.go

Source group: `group-032790-d4e637670f24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/pkg/longpath/longpath.go`

**Purpose**
- Provides Windows long-path normalization helpers, mainly adding the `\\?\` prefix required for extended-length path handling.
- Wraps temporary directory creation so Windows callers get long-path formatted output automatically.

**Important symbols / configuration**
- `const longPathPrefix = "\\\\?\\"`: canonical extended-length prefix.
- `AddPrefix(path string) string`:
  - No-op if already prefixed.
  - UNC path (`\\server\share...`) is rewritten to `\\?\UNC\server\share...`.
  - Non-UNC path becomes `\\?\<path>`.
- `MkdirTemp(dir, prefix string) (string, error)`:
  - Calls `os.MkdirTemp`.
  - Returns raw path on non-Windows.
  - Returns `AddPrefix(tempDir)` on Windows (`runtime.GOOS == "windows"`).

**Dependencies**
- `os` for temp dir creation.
- `runtime` for OS branching.
- `strings` for prefix detection.

**Integration role**
- Acts as a low-level utility package for filesystem code that must be robust against Windows MAX_PATH limitations.
- `MkdirTemp` offers drop-in behavior for cross-platform code while preserving Windows correctness.

**Risks / edge cases**
- String-prefix logic is purely lexical; it does not validate whether resulting paths are semantically valid Windows paths.
- If callers pass unusual Windows namespaces or mixed slash styles, transformation may be incomplete.
- Long-path prefix compatibility can depend on downstream APIs; not all tools/processes accept `\\?\` paths.

**Study notes**
- Key Windows rule encoded here: UNC long path uses `\\?\UNC\...`, not `\\?\\...`.
- Design favors minimal mutation and idempotence (`AddPrefix` safe to call repeatedly).

---

## `sources/virtualization-containers/moby/pkg/longpath/longpath_test.go`

**Purpose**
- Verifies `AddPrefix` behavior for standard drive-letter paths and UNC paths.

**Important symbols / configuration**
- `TestStandardLongPath`: expects `C:\simple\path` -> `\\?\C:\simple\path`.
- `TestUNCLongPath`: expects `\\server\share\path` -> `\\?\UNC\server\share\path`.
- Uses `strings.EqualFold` for case-insensitive comparison (Windows-friendly).

**Dependencies**
- `testing` framework.
- `strings` for equality checks.

**Integration role**
- Guards core path-rewrite contract, especially UNC rewriting detail that is easy to break in refactors.

**Risks / gaps**
- No test for idempotence (already-prefixed input).
- No test coverage for `MkdirTemp` platform branching.
- No malformed/edge-path tests (empty string, forward slashes, namespace paths).

**Study notes**
- Tests encode expected canonical outputs directly, making intended transformation rules explicit and easy to audit.

