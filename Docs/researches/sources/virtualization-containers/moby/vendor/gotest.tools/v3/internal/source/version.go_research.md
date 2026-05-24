# Research: sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/source/version.go

Source group: `group-034540-73b46cd937f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/source/bazel.go`
- **Purpose:** Handles source-file path resolution when tests run under Bazel, where `runtime.Caller` paths may be relative due to sandboxed/reproducible builds.
- **Important symbols/config:** `inBazelTest` (`BAZEL_TEST=="1"`), `bazelTestTarget` (`TEST_TARGET`), `bazelTestSrcdir` (`TEST_SRCDIR`), `bazelTestWorkspace` (`TEST_WORKSPACE`), `bazelSourcePath()`, `bazelMissingSourceMsg`.
- **Dependencies:** `os` for env/stat checks, `filepath.Join` for runfiles path assembly, `fmt` for actionable errors.
- **Integration role:** Called by `CallExprArgs` (in `source.go`) when running under Bazel and caller filename is non-absolute; provides corrected path or explicit guidance.
- **Risks:** Depends on Bazel env vars being present/correct; only checks existence (not readability); assumes workspace/runfiles layout; error message suggests `data = glob(["*_test.go"])`, which may be incomplete for non-test helper files.
- **Study notes:** This is a portability shim for test introspection logic; key behavior is “opt-in by env + relative path check”.

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/source/defers.go`
- **Purpose:** Supports locating deferred call expressions when source lookup by line lands on/near defer-related syntax.
- **Important symbols:** `scanToDeferLine()` finds `*ast.FuncLit` ending at a target line; `collectDefers()` gathers `*ast.DeferStmt`; `guessDefer()` resolves zero/one/multiple defer ambiguity.
- **Dependencies:** Go AST/token packages; internal `debug()` tracing from `source.go`.
- **Integration role:** Used by `getNodeAtLine` fallback path in `source.go` after direct line scan fails.
- **Risks:** `scanToDeferLine` matches by `node.End().Line`, which can be brittle for multiline constructs; `guessDefer` errors when multiple defers exist in the scanned block.
- **Study notes:** Defer handling is heuristic, not full control-flow analysis; ambiguity is explicitly surfaced as error.

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/source/source.go`
- **Purpose:** Core AST-based runtime source introspection: find the call at a stack frame and extract/format its argument expressions.
- **Important symbols/config:** `FormattedCallExprArg`, `CallExprArgs`, `getNodeAtLine`, `scanToLine`, `getCallExprArgs`, `callExprVisitor`, `FormatNode`; debug gating via `GOTESTTOOLS_DEBUG`.
- **Dependencies:** `runtime.Caller` for file/line, `go/parser` + `go/ast` + `go/token` for source parsing/walking, `go/format` for stable string output, Bazel resolver (`bazelSourcePath`).
- **Integration role:** Foundation utility consumed by update logic (`update.go`) and likely assertion helpers in gotest.tools that need expression text from call sites.
- **Risks:** Line-based node matching can misidentify nodes in dense/multiline code; first `*ast.CallExpr` encountered in walked node may not always be intended target; source must be available on disk at runtime; Bazel path rewrite only applies for relative filenames.
- **Study notes:** The design prioritizes pragmatic extraction over full semantic resolution; debug hooks are useful when call-site mapping fails.

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/source/update.go`
- **Purpose:** Implements golden-value update flow by rewriting source variables referenced in test calls, controlled by `-update`.
- **Important symbols/config:** `IsUpdate()`, global `Update` shim, `init()` flag registration/compat checks, `ErrNotFound`, `UpdateExpectedValue`, `UpdateVariable`, `getIdentForExpectedValueArg`.
- **Dependencies:** `flag` package integration; AST parse/modify/format pipeline; filesystem write/sync; shared `getCallExprArgs` and `debug`.
- **Integration role:** Enables tests to auto-update expected string literals when user opts in (`-update`), likely for golden-test maintenance in gotest.tools workflows.
- **Risks:** Assumes specific call signature shape (needs at least 3 args, only checks arg positions 1/2 for `expected*` identifiers); only supports string values; writes raw string literal using backticks (fails if value contains backtick); rewrites entire file and may alter formatting/comments layout via formatter.
- **Study notes:** Safety is intentionally conservative (`ErrNotFound` on many cases); AST object linkage (`ident.Obj`) is required, so non-package-level or indirect expressions won’t update.

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/source/version.go`
- **Purpose:** Lightweight Go runtime version comparison helper (`runtime.Version()` vs target `major.minor`).
- **Important symbols:** `GoVersionLessThan(major, minor int64) bool`.
- **Dependencies:** `runtime`, `strings`, `strconv`.
- **Integration role:** Likely used for conditional behavior across Go toolchain versions within this internal package or adjacent gotest.tools code.
- **Risks:** Handles only `goX.Y...` prefixed release-like strings; returns false on parse failure/non-release formats (conservative but may mask unsupported versions); ignores patch/prerelease semantics beyond major/minor.
- **Study notes:** Simple guard utility, intentionally non-strict parser; behavior for `devel`/custom runtime strings is “not less-than” by default.

