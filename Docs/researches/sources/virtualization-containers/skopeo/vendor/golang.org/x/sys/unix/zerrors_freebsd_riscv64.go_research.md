# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_freebsd_riscv64.go

Source group: `group-037633-8e9a159857c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_freebsd_arm64.go`

- **Purpose**: Auto-generated FreeBSD/arm64 syscall constant map for `golang.org/x/sys/unix` (`//go:build arm64 && freebsd`). It centralizes numeric ABI values (errno, signals, socket/ioctl/net/fs flags, protocol constants) so higher-level unix wrappers stay source-level portable.
- **Important symbols/configuration**:
  - Massive `const` block: `AF_*`, `SO_*`, `IPPROTO_*`, `IPV6_*`, `O_*`, `MAP_*`, `RLIMIT_*`, `SIOC*`, `BIOC*`, `TCP_*`, etc.
  - Typed errno/signal aliases: `const E* = syscall.Errno(...)`, `const SIG* = syscall.Signal(...)`.
  - Lookup tables: `errorList` and `signalList` map numbers to stable names/descriptions.
  - Generated markers: `mkerrors.sh -m64`, `cgo -godefs`; explicitly “DO NOT EDIT”.
- **Dependencies**: Only imports Go stdlib `syscall`; no local logic dependencies.
- **Integration role**: Serves as low-level data backing for unix package APIs and error/signal stringification on FreeBSD arm64 in vendored `skopeo`.
- **Risks**:
  - Manual edits will be lost/regress ABI correctness.
  - Drift risk if kernel/userland constants change but vendored `x/sys` is stale.
  - Duplicate/alias constants (`EWOULDBLOCK`/`EAGAIN`, `ENOTSUP`/`EOPNOTSUPP`) can confuse equality checks if code assumes uniqueness by name.
- **Study notes**:
  - Treat as generated ABI snapshot, not business logic.
  - For behavior changes, inspect call sites in `x/sys/unix` wrappers and FreeBSD manpages, not this file.
  - If troubleshooting platform mismatch, compare build-tag-specific sibling files.

## FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_freebsd_riscv64.go`

- **Purpose**: Same role as above, but for FreeBSD/riscv64 (`//go:build riscv64 && freebsd`), exposing architecture/OS-specific ABI constants to `unix`.
- **Important symbols/configuration**:
  - Same structural parts: large `const` set, typed `E*`/`SIG*`, plus `errorList` and `signalList`.
  - Notable newer/expanded surface vs arm64 snapshot includes symbols like `AF_HYPERV`, `MFD_*`, extra `O_*` flags (`O_PATH`, `O_DSYNC`, `O_EMPTY_PATH`), routing (`NET_RT_NHOP`, `NET_RT_NHGRP`), and broader TCP tuning constants.
  - Generated from same pipeline (`mkerrors.sh`, `cgo -godefs`), so source-of-truth is upstream generation inputs.
- **Dependencies**: `syscall` only; no runtime logic.
- **Integration role**: Platform-selected constants file enabling compile-time correct syscall/ioctl/socket option values for FreeBSD riscv64 builds.
- **Risks**:
  - Cross-arch assumptions are unsafe; constants may differ from arm64 file.
  - Vendored staleness can silently miss newer kernel knobs or mismatch ioctl values.
  - Large constant surface increases accidental misuse risk when callers pick unsupported options at runtime.
- **Study notes**:
  - Compare with arm64 file to identify FreeBSD-version or arch-snapshot drift.
  - Use this file to validate numeric values seen in traces/syscall failures on riscv64.
  - Any updates should come from regenerating/updating vendored `x/sys`, not hand-editing.

