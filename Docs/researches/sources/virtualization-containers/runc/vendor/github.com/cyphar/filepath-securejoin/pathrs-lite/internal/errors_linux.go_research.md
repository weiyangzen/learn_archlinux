# Research: sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/errors_linux.go

Source group: `group-037095-9e7cc41283e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/errors_linux.go`

**Purpose**
- Defines Linux-specific internal error values/types for `pathrs-lite` path-walking/security checks.
- Encodes security-relevant failure states (possible attack/breakout, deleted inode/dir) and cross-device semantics.

**Important symbols / configuration**
- Build tag: `//go:build linux`  
  - File is compiled only on Linux.
- `type xdevErrorish struct { description string }`
  - `Error()` returns human text.
  - `Is(target error) bool` returns `target == unix.EXDEV`, so these errors compare as `EXDEV` via `errors.Is`.
- Exported vars (within `internal` package namespace):
  - `ErrPossibleAttack` (`xdevErrorish{"possible attack detected"}`)
  - `ErrPossibleBreakout` (`xdevErrorish{"possible breakout detected"}`)
  - `ErrInvalidDirectory` (`errors.New("wandered into deleted directory")`)
  - `ErrDeletedInode` (`errors.New("cannot verify path of deleted inode")`)

**Dependencies**
- Standard library: `errors`.
- External: `golang.org/x/sys/unix` for `unix.EXDEV`.

**Integration role**
- Centralizes error signaling for internal path resolution logic in vendored `filepath-securejoin/pathrs-lite`.
- `xdevErrorish.Is` lets higher-level code treat breakout/attack detections similarly to cross-device boundary violations (`EXDEV`) without exposing syscall-specific errors directly.

**Risks / edge cases**
- Conflating security detections with `EXDEV` matching may hide distinction if callers only check `errors.Is(err, unix.EXDEV)` and ignore exact sentinel values.
- Errors are package-level vars; reassignment is technically possible (though unlikely in normal use).
- Messages are terse; logs may need additional context from call sites.

**Study notes**
- Examine call sites to see whether they check:
  - specific sentinels (`ErrPossibleAttack`, `ErrPossibleBreakout`) vs
  - generic `errors.Is(..., unix.EXDEV)`.
- Verify how deleted inode/dir conditions are handled in retry/recovery paths.
- Since this is vendored under `runc`, behavior may affect container path safety checks and mount/path traversal hardening logic.

