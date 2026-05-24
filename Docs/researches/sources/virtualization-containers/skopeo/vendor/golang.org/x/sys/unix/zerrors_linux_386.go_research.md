# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_linux_386.go

Source group: `group-037634-bed18744db7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_linux.go`

- **Purpose:** Generated Linux-wide constant/error/signal catalog for `golang.org/x/sys/unix` (`//go:build linux`), serving as numeric bindings to kernel/userspace ABI values.
- **Important symbols/configuration:** Very large `const` block covering filesystem magics, socket families/protocols, ioctl numbers, mount/mmap flags, netlink/route enums, capability/prctl/seccomp constants, ELF note/types, etc. Includes generated metadata like `DM_VERSION_EXTRA = "-ioctl (2025-04-28)"`. Defines a **base** errno/signal subset (`E*`, `SIG*`) mapped to `syscall.Errno`/`syscall.Signal`.
- **Dependencies:** Only imports `syscall`; everything else is compile-time constants.
- **Integration role:** Central source of Linux ABI numbers consumed throughout other `unix` package files and downstream callers (here, vendored under Skopeo). Keeps Go code aligned with kernel header values without hand-maintained literals.
- **Risks:** Generated file is huge and easy to misuse; aliases/duplicates (`EAGAIN`/`EWOULDBLOCK`, `AF_*`/`PF_*`) can hide semantic differences. Manual edits will be overwritten. Header/version drift across kernel/toolchain generations can cause subtle incompatibility.
- **Study notes:** Treat as reference data, not business logic. For behavior questions, trace where specific constants are consumed in syscall wrappers or netlink/ioctl call paths.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_linux_386.go`

- **Purpose:** Generated 32-bit x86 Linux specialization (`//go:build 386 && linux`) adding arch-specific constants and full errno/signal name/description tables.
- **Important symbols/configuration:** 386-specific values for terminal flags, `ioctl` request codes (block, RTC, TUN/TAP, UBI, PPP, PTP, etc.), open/mmap/socket flags, and resource limits. Adds extended errno/signal constants not in the base file plus `errorList` and `signalList` arrays (`num`, `name`, `desc`) for lookup/formatting.
- **Dependencies:** Imports `syscall`; generated via `mkerrors.sh` and `cgo -godefs` against 32-bit headers (`-m32` include path), so values are ABI-accurate for 386.
- **Integration role:** Overrides/complements Linux-generic constants for 386 builds and supplies structured errno/signal metadata used by package-level error/signal stringification logic.
- **Risks:** Architecture coupling is strict: reusing these numeric values on non-386 would be wrong. Generated from a specific header snapshot, so stale vendor copies can diverge from newer kernels/libcs.
- **Study notes:** When debugging architecture-specific syscall/ioctl behavior, check this file first for 386 numeric definitions, then compare with generic `zerrors_linux.go` to see what is shared vs overridden.

