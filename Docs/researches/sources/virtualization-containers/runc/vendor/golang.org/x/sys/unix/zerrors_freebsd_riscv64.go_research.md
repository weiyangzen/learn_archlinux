# Research: sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_freebsd_riscv64.go

Source group: `group-037146-38d64d922c0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_freebsd_arm64.go`

- **Purpose**: Auto-generated FreeBSD/arm64 syscall constant map for `golang.org/x/sys/unix`. It binds Go code to kernel ABI values (socket families, ioctl numbers, flags, errno, signals).
- **Important symbols/configuration**:
  - Build gate: `//go:build arm64 && freebsd`.
  - Huge constant surface: `AF_*`, `SO_*`, `O_*`, `MAP_*`, `RLIMIT_*`, `IP*`/`IPV6_*`, `TCP_*`, `BPF_*`, `DIO*`, `SIOC*`, etc.
  - Error/signal definitions: typed `syscall.Errno` and `syscall.Signal` constants.
  - Lookup tables: `errorList` and `signalList` map numeric values to names/descriptions.
- **Dependencies**:
  - Direct Go dependency: `import "syscall"`.
  - Generation pipeline dependency: FreeBSD headers via `mkerrors.sh` + `cgo -godefs`.
- **Integration role**:
  - Used by higher-level `unix` package calls so runc (through vendored `x/sys`) can perform correct FreeBSD arm64 syscalls and decode errors/signals consistently.
  - Acts as architecture/OS ABI contract; no runtime logic, but foundational for many wrappers.
- **Risks**:
  - Generated file; manual edits are lost and unsafe.
  - Vendor drift risk if constants lag target FreeBSD kernel/userland headers.
  - Silent behavioral bugs possible if ioctl/flag numbers differ across FreeBSD releases.
  - Alias/duplicate semantics (`EWOULDBLOCK`=`EAGAIN`, `ENOTSUP`=`EOPNOTSUPP`) can mask portability assumptions.
- **Study notes**:
  - Treat as reference data, not business logic.
  - For debugging syscall issues, verify build tag selection first, then confirm constant value against target FreeBSD headers.
  - Compare with sibling arch files to spot OS-version skew.

## `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_freebsd_riscv64.go`

- **Purpose**: Auto-generated FreeBSD/riscv64 variant of the same syscall constant/error/signal catalog for `golang.org/x/sys/unix`.
- **Important symbols/configuration**:
  - Build gate: `//go:build riscv64 && freebsd`.
  - Same structural groups as arm64 (`AF_*`, network/socket/ioctl/fs/mmap/tcp/bpf constants, errno/signal constants, `errorList`, `signalList`).
  - Notable expanded/newer surface in this file includes symbols like `AF_HYPERV`, `O_PATH`, `O_DSYNC`, `MFD_*`, `F_ADD_SEALS/F_GET_SEALS`, extra `TCP_*` tuning knobs, `NET_RT_NHOP/NET_RT_NHGRP`.
- **Dependencies**:
  - `syscall` for typed errno/signal values.
  - Generated from platform headers via `mkerrors.sh`/`cgo -godefs`.
- **Integration role**:
  - Supplies exact FreeBSD riscv64 ABI constants to vendored `unix` wrappers consumed by runc’s FreeBSD build path.
  - Ensures error/signal stringification tables stay aligned with riscv64 numeric values.
- **Risks**:
  - Architecture file appears to expose newer/different kernel header set than arm64; cross-arch feature parity assumptions are unsafe.
  - Constants added here may tempt generic code to use options unavailable on other FreeBSD arches.
  - Same regeneration/overwrite and vendor-staleness risks as other `zerrors_*` files.
- **Study notes**:
  - When adding FreeBSD features, check availability per arch-specific `zerrors_freebsd_*.go`, not just one file.
  - If a syscall option works on riscv64 but fails elsewhere, inspect this file for missing symbol/value first.
  - Keep this synchronized with upstream `x/sys` updates to reduce ABI skew.

