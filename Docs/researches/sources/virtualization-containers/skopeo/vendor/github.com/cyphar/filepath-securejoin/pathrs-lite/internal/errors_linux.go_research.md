# Research: sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/errors_linux.go

Source group: `group-037277-b4116c9d7420`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/errors_linux.go`

**Purpose**
- Defines Linux-specific internal error values for `pathrs-lite` security/path-validation logic.
- Encodes security-relevant states (possible attack/breakout, deleted inode/dir) as sentinel-like errors.

**Important symbols / configuration**
- Build constraint: `//go:build linux`  
  - This file is only compiled on Linux.
- `type xdevErrorish struct { description string }`
  - `Error()` returns the description.
  - `Is(target error) bool` returns `target == unix.EXDEV`, so `errors.Is(err, unix.EXDEV)` matches this type.
- Exported (package-visible) vars:
  - `ErrPossibleAttack` (`xdevErrorish{"possible attack detected"}`)
  - `ErrPossibleBreakout` (`xdevErrorish{"possible breakout detected"}`)
  - `ErrInvalidDirectory` (`errors.New("wandered into deleted directory")`)
  - `ErrDeletedInode` (`errors.New("cannot verify path of deleted inode")`)

**Dependencies**
- Standard library: `errors`
- External: `golang.org/x/sys/unix` (for `unix.EXDEV` sentinel comparison)

**Integration role**
- Provides canonical error signals consumed by higher-level secure-join/path resolution code.
- `xdevErrorish` intentionally maps security-triggered conditions into EXDEV-compatible checks, likely allowing callers to handle “cross-device-like unsafe transition” uniformly via `errors.Is(..., unix.EXDEV)`.

**Risks / caveats**
- Because `ErrPossibleAttack` and `ErrPossibleBreakout` both satisfy `errors.Is(..., unix.EXDEV)`, EXDEV handling may blur distinct security causes unless callers also inspect exact error values/messages.
- Linux-only behavior: non-Linux builds must provide equivalent semantics elsewhere or callers may observe platform differences.
- String-only context may limit forensics unless wrapped/annotated upstream.

**Study notes**
- Review call sites for:
  - `errors.Is(err, unix.EXDEV)` vs direct equality checks.
  - Whether attack/breakout are logged distinctly before being normalized.
- Compare with non-Linux sibling files to confirm cross-platform error contract consistency.

