# Research: sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/errors_linux.go

Source group: `group-035201-1fcc6d615bc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/errors_linux.go`

**Purpose**
- Defines Linux-specific internal error values/types for `pathrs-lite` secure path resolution logic.
- Encodes security-relevant failure states (possible attack/breakout, deleted inode scenarios) in a way callers can classify.

**Important symbols / configuration**
- Build tag: `//go:build linux`  
  - File is compiled only on Linux.
- `type xdevErrorish struct { description string }`
  - `Error()` returns a human-readable description.
  - `Is(target error) bool` returns `target == unix.EXDEV`, so these errors behave as `EXDEV` for `errors.Is`.
- Exported vars (from `internal` package perspective, visible within module package boundaries):
  - `ErrPossibleAttack` (`xdevErrorish{"possible attack detected"}`)
  - `ErrPossibleBreakout` (`xdevErrorish{"possible breakout detected"}`)
  - `ErrInvalidDirectory` (`errors.New("wandered into deleted directory")`)
  - `ErrDeletedInode` (`errors.New("cannot verify path of deleted inode")`)

**Dependencies**
- Standard library: `errors`
- External: `golang.org/x/sys/unix` (for `unix.EXDEV` sentinel comparison target)

**Integration role**
- Provides normalized error signaling for path-walk/hardening code in `pathrs-lite/internal`.
- `xdevErrorish` lets security-detected conditions map to `EXDEV` semantics, likely allowing higher layers to treat suspected cross-device/breakout-like situations with existing `EXDEV` handling paths via `errors.Is`.

**Risks / edge cases**
- `Is` matches only exact `unix.EXDEV`; behavior depends on callers using `errors.Is`.
- Error text is concise and generic; debugging may require additional wrapped context elsewhere.
- Linux-only file implies cross-platform builds need parallel definitions to preserve semantics.

**Study notes**
- Key design pattern: custom error type that intentionally aliases to a syscall sentinel (`EXDEV`) while preserving domain-specific messages.
- Distinction between attack/breakout vs deleted inode/directory suggests two classes of failures: security anomaly vs filesystem race/unlinked object state.

