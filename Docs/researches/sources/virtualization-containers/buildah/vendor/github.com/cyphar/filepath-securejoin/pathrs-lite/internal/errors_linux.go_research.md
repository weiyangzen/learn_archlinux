# Research: sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/errors_linux.go

Source group: `group-027665-81cce7f31946`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/errors_linux.go`

**Purpose**
- Defines Linux-specific internal error values/types for `pathrs-lite` secure path resolution logic.
- Encodes security-relevant failure states (possible attack/breakout, deleted inode/directory) in reusable errors.

**Important symbols / configuration**
- Build constraint: `//go:build linux`  
  - This file only participates in Linux builds.
- `type xdevErrorish struct { description string }`
  - `Error()` returns its description.
  - `Is(target error) bool` returns `true` when `target == unix.EXDEV`, making these errors match cross-device errors via `errors.Is`.
- Exported vars (from `internal` package scope, so only internal to module package boundaries):
  - `ErrPossibleAttack`: `"possible attack detected"` (wrapped as `xdevErrorish`)
  - `ErrPossibleBreakout`: `"possible breakout detected"` (wrapped as `xdevErrorish`)
  - `ErrInvalidDirectory`: `"wandered into deleted directory"` (`errors.New`)
  - `ErrDeletedInode`: `"cannot verify path of deleted inode"` (`errors.New`)

**Dependencies**
- Standard library: `errors`
- External syscall layer: `golang.org/x/sys/unix` (specifically `unix.EXDEV`)

**Integration role**
- Provides canonical sentinel-like errors for higher-level secure-join/path-walk code to return and classify.
- `xdevErrorish.Is` lets security errors be treated as `EXDEV` in callers that branch on `errors.Is(err, unix.EXDEV)`, likely preserving compatibility with existing cross-device handling paths while signaling stricter semantics.

**Risks / caveats**
- Overloading security conditions to match `EXDEV` can blur diagnostics if callers only check for `EXDEV` and ignore concrete error identity/message.
- Error-message string changes would affect tests/log parsing if any code relies on exact text.
- Linux-only definition implies behavior may differ on non-Linux builds (must review sibling platform files for parity).

**Study notes**
- Trace all `errors.Is(..., unix.EXDEV)` call sites in this vendored `pathrs-lite` tree to understand how attack/breakout paths are propagated.
- Compare with non-Linux variants (if present) to verify consistent security signaling across platforms.
- Check whether callers distinguish `ErrPossibleAttack` vs `ErrPossibleBreakout` for policy decisions or metrics.

