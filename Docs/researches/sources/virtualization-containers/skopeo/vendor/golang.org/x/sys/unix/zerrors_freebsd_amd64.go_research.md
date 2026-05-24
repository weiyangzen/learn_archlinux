# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_freebsd_amd64.go

Source group: `group-037632-3072f294d370`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_freebsd_386.go`
- **Purpose:** Auto-generated FreeBSD/i386 syscall surface for `golang.org/x/sys/unix`; defines numeric constants, `syscall.Errno`/`syscall.Signal` mappings, and name/description tables.
- **Important symbols/config:** `//go:build 386 && freebsd`, generated via `mkerrors.sh -m32` and `cgo -godefs -- -m32 _const.go`; major groups include socket/protocol constants (`AF_*`, `IPPROTO_*`, `SO_*`), ioctl/request codes (`BIOC*`, `SIOC*`, `TIOC*`), VM/mmap flags, kqueue flags, ptrace ops, TCP tunables, and capability rights (`CAP_*`).
- **Dependencies:** Only imports stdlib `syscall`; semantically depends on FreeBSD kernel headers used at generation time.
- **Integration role:** Vendor ABI layer used by higher-level Unix wrappers in `x/sys/unix`; provides compile-time constants and runtime error/signal name lookup for FreeBSD 32-bit builds.
- **Architecture-specific notes:** 32-bit traits like `BPF_ALIGNMENT=0x4`, `NFDBITS=0x20`, `CAP_IOCTLS_ALL=0x7fffffff`; includes i386-specific ptrace entries such as `PT_GETXMMREGS`/`PT_SETXMMREGS`.
- **Risks:** Manual edits are unsafe (regenerated/overwritten); numeric ioctl and struct-size-sensitive constants are arch-specific, so copying values across GOARCH can cause runtime breakage.
- **Study notes:** Prioritize families most likely used by callers: file/socket flags (`O_*`, `SO_*`), ioctl sets (`SIOC*`, `TIOC*`, `BIOC*`), `CAP_*` rights, and `errorList`/`signalList` behavior.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_freebsd_amd64.go`
- **Purpose:** Same role as above, but for FreeBSD/amd64 ABI.
- **Important symbols/config:** `//go:build amd64 && freebsd`, generated via `mkerrors.sh -m64` and `cgo -godefs -- -m64 _const.go`; same constant/error/signal/table structure as other FreeBSD variants.
- **Dependencies:** Stdlib `syscall` only; values derived from amd64 FreeBSD headers.
- **Integration role:** Selected at build time for FreeBSD amd64 targets, ensuring low-level wrappers use correct amd64 numeric ABI.
- **Architecture-specific notes:** 64-bit traits such as `BPF_ALIGNMENT=0x8`, `NFDBITS=0x40`, `CAP_IOCTLS_ALL=0x7fffffffffffffff`; includes amd64-specific options like `MAP_32BIT`; many ioctl constants differ from 32-bit files due to encoded argument sizes.
- **Risks:** Cross-arch assumption is hazardous (especially ioctl/ptrace); stale vendored generation can drift from newer FreeBSD kernel interfaces.
- **Study notes:** When debugging FreeBSD amd64 syscall issues, diff this file against 386/arm to isolate ABI-size effects rather than logical API changes.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_freebsd_arm.go`
- **Purpose:** FreeBSD/arm generated constants and errno/signal metadata for `x/sys/unix`.
- **Important symbols/config:** `//go:build arm && freebsd`, generated via `mkerrors.sh` and `cgo -godefs -- _const.go`; same large constant namespace plus `errorList`/`signalList`.
- **Dependencies:** Stdlib `syscall`; generated from ARM FreeBSD headers/layout.
- **Integration role:** Enables correct compile-time and runtime syscall/error behavior when building vendored code for FreeBSD ARM.
- **Architecture-specific notes:** Mostly 32-bit-like widths (`BPF_ALIGNMENT=0x4`, `NFDBITS=0x20`, `CAP_IOCTLS_ALL=0x7fffffff`); ptrace set is ARM-specific (`PT_GETVFPREGS`/`PT_SETVFPREGS`) instead of x86 FS/GS/XMM variants.
- **Risks:** ABI-sensitive constants (ioctl encodings, ptrace ops) are not interchangeable with amd64/i386; regeneration mismatches can silently skew behavior.
- **Study notes:** For ARM issues, focus on ptrace and ioctl deltas first, then confirm shared error/signal tables (which are largely consistent across these FreeBSD arch files).

