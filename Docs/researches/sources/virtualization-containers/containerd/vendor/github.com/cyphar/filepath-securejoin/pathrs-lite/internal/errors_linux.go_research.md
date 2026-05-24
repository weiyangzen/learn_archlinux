# Research: sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/errors_linux.go

Source group: `group-028836-511790d389dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/errors_linux.go`

**Purpose**
Defines Linux-specific internal error types/sentinels for `pathrs-lite` path-walking/security checks, including attack/breakout detection and deleted inode/directory states.

**Important symbols / configuration**
- `//go:build linux`: file is only compiled on Linux.
- `type xdevErrorish struct { description string }`:
  - `Error()` returns message text.
  - `Is(target error) bool` returns `target == unix.EXDEV`, making these errors match cross-device (`EXDEV`) checks via `errors.Is`.
- `ErrPossibleAttack`: sentinel (`xdevErrorish`) for detected suspicious behavior.
- `ErrPossibleBreakout`: sentinel (`xdevErrorish`) for detected potential path breakout.
- `ErrInvalidDirectory`: `errors.New("wandered into deleted directory")`.
- `ErrDeletedInode`: `errors.New("cannot verify path of deleted inode")`.

**Dependencies**
- Standard library: `errors`.
- External: `golang.org/x/sys/unix` for `unix.EXDEV`.

**Integration role**
- Provides canonical internal error values used by secure path resolution logic to classify failure modes.
- `xdevErrorish.Is` allows internal security errors to be treated as `EXDEV` by callers using `errors.Is`, which likely aligns them with existing “cross-boundary / unsafe transition” handling paths.

**Risks / caveats**
- Conflating security-triggered conditions with `EXDEV` can simplify handling but may obscure root cause if callers only branch on `EXDEV`.
- String-only sentinel descriptions are stable for humans but should not be used for programmatic matching.
- Linux-only behavior means cross-platform parity depends on sibling files for other OSes.

**Study notes**
- Track where `ErrPossibleAttack` / `ErrPossibleBreakout` are returned to understand exact detection conditions.
- Audit call sites for `errors.Is(err, unix.EXDEV)` to confirm whether they intentionally include these security sentinels.
- Compare with non-Linux error definitions to identify semantic differences in breakout/attack signaling.

