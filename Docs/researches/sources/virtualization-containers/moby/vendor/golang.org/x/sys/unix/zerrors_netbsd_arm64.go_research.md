# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_netbsd_arm64.go

Source group: `group-034308-ea0eff525c5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_netbsd_arm.go`

- **Purpose**: Generated NetBSD/ARM constant and errno/signal binding file for `golang.org/x/sys/unix`; supplies numeric ABI values Go code cannot hardcode portably.
- **Build/config**: Guarded by `//go:build arm && netbsd`; generated via `mkerrors.sh -marm` and `cgo -godefs -- -marm _const.go`.
- **Important symbols**: Huge `const` block (socket families, ioctls, BPF, termios, mmap, mount, routing, TCP/IP, file flags), errno constants (`E*`), signal constants (`SIG*`), and lookup tables `errorList`/`signalList`.
- **Dependencies**: Only `import "syscall"`; all typed errno/signal values are wrappers over `syscall.Errno` and `syscall.Signal`.
- **Integration role**: Base data layer for higher-level helpers in `unix` package (socket options, ioctl wrappers, error/string conversion) used by Moby’s vendored syscall paths when targeting NetBSD ARM.
- **Risks**:  
  - Manual edits are unsafe (regeneration overwrites).  
  - ABI-sensitive values (especially `SIOC*`, `BIOC*`, struct-size-encoded ioctls) must match exact arch layout.  
  - Alias/overlap semantics can surprise callers (`EWOULDBLOCK == EAGAIN`, `ELAST` and `EPROTO` both mapped to `0x60` in this file).

- **Study notes**: NetBSD kqueue filter constants are non-negative here; this differs from OpenBSD style. Error and signal tables are the canonical source for `Errno.Error()` / signal name mapping behavior in this target.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_netbsd_arm64.go`

- **Purpose**: Same role as above, but for NetBSD/ARM64 ABI.
- **Build/config**: `//go:build arm64 && netbsd`; generated via `mkerrors.sh -m64` and `cgo -godefs -- -m64 _const.go`.
- **Important symbols**: Same families (`AF_*`, `SOCK_*`, `O_*`, `IP*`, `SIOC*`, `RT*`, etc.), plus arch-exposed extras like `CLONE_*`, `MCL_CURRENT/FUTURE`, `S_LOGIN_SET`; includes `errorList` and `signalList`.
- **Dependencies**: Only `syscall`.
- **Integration role**: Provides ARM64-specific numeric contract for `unix` package APIs and Moby vendored code paths on NetBSD ARM64.
- **Risks**:  
  - Struct-size/ioctl encodings differ from ARM variant (`BIOCGDLTLIST`, `BIOCSETF`, many `SIOC*`, `TIOC*`).  
  - Alignment-dependent constants differ (`BPF_ALIGNMENT` is `0x8` here vs `0x4` on ARM).  
  - Assuming cross-arch equality can break ioctl calls at runtime.

- **Study notes**: Compare with `zerrors_netbsd_arm.go` when debugging cross-arch issues; this file is mostly parallel but with critical width/alignment deltas.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_openbsd_386.go`

- **Purpose**: Generated OpenBSD/386 constants and errno/signal tables for `unix` package.
- **Build/config**: `//go:build 386 && openbsd`; generated via `mkerrors.sh -m32` and `cgo -godefs -- -m32 _const.go`.
- **Important symbols**: Broad OpenBSD-specific surface: PF firewall ioctls (`DIOC*`), bridge/ioctl controls (`SIOCBRDG*`), routing extensions (`RTAX_*`, `RTF_*`, `RTM_*` variants), OpenBSD socket opts (`SO_RTABLE`, `SO_BINDANY`, `SO_SPLICE`), plus errno/signal constants and tables.
- **Dependencies**: Only `syscall`.
- **Integration role**: Supplies OpenBSD 32-bit ABI numbers consumed by `unix` wrappers and any vendored Moby code that compiles for OpenBSD/386.
- **Risks**:  
  - OpenBSD has many platform-unique controls; portability assumptions from Linux/NetBSD will fail.  
  - kqueue filter IDs are negative (`EVFILT_*`), unlike NetBSD file style.  
  - Error set differs (`EIPSEC`, `ENOMEDIUM`, `EOWNERDEAD`, `ENOTRECOVERABLE`) and numbering diverges from NetBSD.
- **Study notes**: This file is much more policy/network-control heavy than NetBSD variants (PF/bridge/pflow/pwe3 constants), so it is a key reference when tracing OpenBSD-only networking behavior.

