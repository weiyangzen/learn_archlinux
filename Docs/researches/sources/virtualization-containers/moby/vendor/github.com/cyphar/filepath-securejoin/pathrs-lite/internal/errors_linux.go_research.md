# Research: sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/errors_linux.go

Source group: `group-033273-4a1bd255ffe3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/errors_linux.go`

### Purpose
Defines Linux-specific internal error values for `pathrs-lite` path resolution/safety logic, including security-condition sentinels and deleted-inode/directory conditions.

### Important symbols / configuration
- Build constraint: `//go:build linux`
  - This file only compiles on Linux.
- `type xdevErrorish struct { description string }`
  - `Error()` returns its description.
  - `Is(target error) bool` returns `target == unix.EXDEV`.
  - Effect: `errors.Is(err, unix.EXDEV)` can match these custom security errors.
- `ErrPossibleAttack` (`xdevErrorish`)
  - Message: `"possible attack detected"`.
- `ErrPossibleBreakout` (`xdevErrorish`)
  - Message: `"possible breakout detected"`.
- `ErrInvalidDirectory` (`errors.New`)
  - Message: `"wandered into deleted directory"`.
- `ErrDeletedInode` (`errors.New`)
  - Message: `"cannot verify path of deleted inode"`.

### Dependencies
- Stdlib: `errors`
- External: `golang.org/x/sys/unix` (for `unix.EXDEV` sentinel comparison)

### Integration role
- Provides sentinel-like internal errors for higher-level path-walk / secure-join code.
- The `Is` behavior intentionally aligns some security failures with `EXDEV`-style handling, likely allowing shared handling paths where crossing boundaries / unsafe traversal is treated similarly.

### Risks / caveats
- `xdevErrorish.Is` only checks equality to `unix.EXDEV`; callers using string checks may miss intended semantics.
- Mapping security-detection conditions to `EXDEV` can blur operational causes if callers do not distinguish original error values.
- Linux-only behavior means cross-platform builds rely on alternate files; behavior parity should be verified elsewhere.

### Study notes
- Inspect call sites of these four vars to understand exact control-flow consequences (retry/abort/report behavior).
- Verify whether caller logic uses `errors.Is(..., unix.EXDEV)` versus direct comparison to preserve intended matching semantics.
- Confirm non-Linux equivalents define compatible sentinel behavior.

