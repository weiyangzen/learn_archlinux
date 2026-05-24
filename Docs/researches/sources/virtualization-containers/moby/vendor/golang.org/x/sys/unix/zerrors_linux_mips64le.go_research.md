# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_linux_mips64le.go

Source group: `group-034305-87919c111f9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_linux_amd64.go`

- **Purpose:** Generated Linux/amd64 constant catalog for `golang.org/x/sys/unix`: ioctl numbers, open/mmap/socket/tty flags, errno aliases, signal aliases, and lookup tables (`errorList`, `signalList`).
- **Important symbols/config:** `//go:build amd64 && linux`; `WORDSIZE=0x40`, `NFDBITS=0x40`; amd64-specific memory flags like `MAP_32BIT`, `MAP_ABOVE4G`; many alias pairs (`O_FSYNC/O_SYNC/O_RSYNC`, `EOPNOTSUPP/ENOTSUP`).
- **Dependencies:** Only direct import is `syscall`; semantic dependency is Linux UAPI headers used by `mkerrors.sh` + `cgo -godefs`.
- **Integration role:** This file is the architecture-selected source of numeric truth for low-level wrappers and error/signal name/description mapping in the vendored `unix` package used by Moby.
- **Risks:** Do-not-edit generated file; wrong-arch constant reuse can silently break ioctl/syscall behavior; kernel-header drift across environments can change generated values between vendor updates.
- **Study notes:** Read together with sibling `zerrors_linux_*` files to see ABI variance and with x/sys generation README/scripts to understand regeneration workflow.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_linux_arm.go`

- **Purpose:** Same generated constant/error/signal table set, but for Linux 32-bit ARM.
- **Important symbols/config:** `//go:build arm && linux`; `WORDSIZE=0x20`, `NFDBITS=0x20`; ARM-specific ptrace constants (`PTRACE_GETVFPREGS`, `GETWMMX`, `GETFDPIC*`, etc.); flag values differ from amd64 (`O_DIRECT`, `O_DIRECTORY`, `F_GETLK` command numbers, `PR_SET_PTRACER_ANY=0xffffffff`).
- **Dependencies:** `syscall` plus generated-from-header dependency chain.
- **Integration role:** Ensures ARM builds use correct ABI numbers for ioctls/fcntl/socket options and errno/signal mappings.
- **Risks:** 32-bit ABI/value differences are easy to miss when porting code from amd64; hardcoded cross-arch constants can cause runtime `EINVAL`/misconfiguration.
- **Study notes:** Compare directly against amd64 to identify portability-sensitive constants (fcntl ops, open flags, ptrace).

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_linux_arm64.go`

- **Purpose:** Linux/arm64 generated constant and error/signal mapping file.
- **Important symbols/config:** `//go:build arm64 && linux`; includes arm64 state/protection extras (`PROT_BTI`, `PROT_MTE`, `PTRACE_PEEKMTETAGS`, `PTRACE_POKEMTETAGS`, and multiple arm64 context magic constants like `FPSIMD_MAGIC`, `SVE_MAGIC`, `ZA_MAGIC`, `ZT_MAGIC`).
- **Dependencies:** `syscall`; generated from arm64 Linux headers.
- **Integration role:** Supplies arm64-specific UAPI numbers required for ptrace/register-state handling and modern memory-protection features in low-level tooling.
- **Risks:** Newer kernel feature constants may compile but fail at runtime on older kernels; confusion with arm32 values can break ptrace/memory-control paths.
- **Study notes:** Treat arm64 as “amd64-like baseline + arm64 extensions,” especially around ptrace and memory tagging/branch-target controls.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_linux_loong64.go`

- **Purpose:** Linux/loong64 generated constants and errno/signal tables.
- **Important symbols/config:** `//go:build loong64 && linux`; LoongArch context magic constants (`FPU_CTX_MAGIC`, `LSX_CTX_MAGIC`, `LASX_CTX_MAGIC`, `LBT_CTX_MAGIC`); `WORDSIZE=0x40`.
- **Dependencies:** `syscall`; generated from loong64 Linux headers.
- **Integration role:** Provides LoongArch ABI-correct ioctl/open/socket/etc. values and canonical error/signal lookup data for loong64 builds.
- **Risks:** Architecture-specific context constants are easy to overlook when implementing ptrace/debug/state-dump logic; copying constants from amd64/arm64 can be subtly wrong.
- **Study notes:** Focus on LoongArch-only context identifiers and compare their placement against other arch files to understand portability boundaries.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_linux_mips.go`

- **Purpose:** Linux/mips (32-bit) generated constant/error/signal mapping file.
- **Important symbols/config:** `//go:build mips && linux`; heavy MIPS ABI divergence: different ioctl encoding patterns (`0x2000.../0x4000.../0x8000...`), socket constants (`SOCK_STREAM=0x2`, `SOCK_DGRAM=0x1`, `SOL_SOCKET=0xffff`), distinct errno numbering (`EDEADLK` vs `EDEADLOCK`, `EDQUOT=0x46d`, plus `EINIT`, `EREMDEV`), different signal numbering including `SIGEMT`.
- **Dependencies:** `syscall`; generated from MIPS Linux headers.
- **Integration role:** Critical compatibility layer for MIPS syscall/ioctl/socket semantics and error/signal decoding.
- **Risks:** Highest portability risk in this set; assuming “Linux errno/signal numbers are universal” will break behavior on MIPS.
- **Study notes:** Use this file as the reference example of why arch-specific `zerrors` files must not be normalized manually.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_linux_mips64.go`

- **Purpose:** Linux/mips64 generated constants with MIPS-family errno/signal tables.
- **Important symbols/config:** `//go:build mips64 && linux`; retains MIPS-style ioctl/socket semantics and errno numbering quirks (including `EDQUOT=1133`), but `WORDSIZE=0x40`, `NFDBITS=0x40`.
- **Dependencies:** `syscall`; generated from mips64 headers.
- **Integration role:** 64-bit MIPS runtime constant source for all low-level `unix` operations and lookup tables.
- **Risks:** Similar to mips32: cross-arch assumptions are unsafe; especially dangerous for socket option constants and ioctl command construction.
- **Study notes:** Compare with mips32 for word-size effects, and with non-MIPS 64-bit files for semantic mismatches that remain despite 64-bit width.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/zerrors_linux_mips64le.go`

- **Purpose:** Linux/mips64le generated constant/error/signal map for little-endian 64-bit MIPS.
- **Important symbols/config:** `//go:build mips64le && linux`; largely mirrors mips64 constants/errno/signal layout, with MIPS-specific socket/ioctl/errno behaviors preserved.
- **Dependencies:** `syscall`; generated from mips64le Linux headers.
- **Integration role:** Architecture+endianness selected constants for mips64le builds in vendored x/sys/unix.
- **Risks:** Even when numerically similar to mips64, this file is still distinct build-target truth; substituting another arch file can break ABI expectations.
- **Study notes:** Treat mips64/mips64le as a paired variant set; verify assumptions with build tags rather than numeric coincidence.

