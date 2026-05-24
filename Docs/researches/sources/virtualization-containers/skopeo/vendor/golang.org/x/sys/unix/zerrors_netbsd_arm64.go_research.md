# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_netbsd_arm64.go

Source group: `group-037638-621add9a4ec6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_netbsd_arm.go`
- **Purpose:** Generated NetBSD/ARM syscall constant catalog for `golang.org/x/sys/unix`; defines numeric ABI values for socket, ioctl, tty, file, mount, routing, errno, and signal domains.
- **Important symbols/configuration:** `//go:build arm && netbsd`; very large `const` block; typed errno/signal constants (`syscall.Errno`, `syscall.Signal`); `errorList` and `signalList` lookup tables used for name/description mapping.
- **Dependencies:** Only imports `syscall`; otherwise self-contained generated data.
- **Integration role:** Backend data file that lets higher-level `unix` wrappers return correct values/messages on NetBSD ARM in vendored builds (here under Skopeo’s vendor tree).
- **Risks:** Generated file (“DO NOT EDIT”) will be overwritten; cross-arch reuse is unsafe because ioctl/layout-sensitive values differ by word size; alias constants share values (for example `EWOULDBLOCK == EAGAIN`, `EPROTO == ELAST`) and can confuse naive equality/name assumptions.
- **Study notes:** Treat as ABI snapshot from kernel headers via `mkerrors.sh` + `cgo -godefs`; verify suspicious runtime behavior against NetBSD ARM headers rather than editing this file.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_netbsd_arm64.go`
- **Purpose:** Same function as above, but for NetBSD/ARM64; architecture-specific generated syscall/error/signal constant set.
- **Important symbols/configuration:** `//go:build arm64 && netbsd`; includes all major constant families plus `errorList`/`signalList`. Notable ARM64-specific numeric differences in ioctl encodings and alignment-related constants (for example `BPF_ALIGNMENT = 0x8` vs ARM 32-bit `0x4`).
- **Dependencies:** Only `syscall`.
- **Integration role:** Ensures `x/sys/unix` uses correct NetBSD ARM64 ABI values when compiled for that target.
- **Risks:** Mixing ARM and ARM64 files can break ioctl/syscall interactions silently; generated provenance means manual fixes are non-durable; table-driven errno/signal text must stay consistent with numeric assignments.
- **Study notes:** When debugging target-specific failures, diff this file against `zerrors_netbsd_arm.go` to catch pointer-width/encoding changes (for example `BIOC*`, `SIOC*`, `TIOC*` request codes).

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_openbsd_386.go`
- **Purpose:** Generated OpenBSD/i386 syscall constant map for `x/sys/unix`, including many OpenBSD-specific networking/firewall/bridge/routing definitions.
- **Important symbols/configuration:** `//go:build 386 && openbsd`; large constant set includes PF ioctls (`DIOC*`), bridge/vnet/pwe3 ioctls (`SIOCBRDG*`, `SIOC*VNET*`), OpenBSD-specific socket/protocol options (`SO_RTABLE`, `IP_RTABLE`, `IP_PIPEX`), plus errno/signal constants and lookup tables.
- **Dependencies:** Only `syscall`.
- **Integration role:** Supplies OpenBSD 32-bit ABI constants required by vendored `unix` package consumers (directly or transitively) for correct syscall/ioctl behavior and error text.
- **Risks:** OpenBSD-specific surface is broad and volatile across kernel versions; incorrect vendored snapshot can misencode ioctl numbers; signal table includes nonstandard entry (`SIGSTKSZ` numeric artifact) that should not be treated as normal runtime signal semantics.
- **Study notes:** For OpenBSD networking/firewall issues, this file is a key reference for request codes and flags; always confirm against matching OpenBSD release headers when behavior and constants diverge.

