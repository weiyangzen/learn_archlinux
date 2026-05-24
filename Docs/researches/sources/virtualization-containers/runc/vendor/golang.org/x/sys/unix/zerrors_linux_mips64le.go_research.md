# Research: sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_linux_mips64le.go

Source group: `group-037148-a167af806010`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_linux_amd64.go`
- **Purpose:** Generated Linux/amd64 constant and errno/signal map for `golang.org/x/sys/unix`; provides compile-time syscall/ioctl/flag values plus runtime name/description tables (`errorList`, `signalList`).
- **Important symbols/config:** `//go:build amd64 && linux`; large `const` block (ioctl, socket, tty, mmap, ptrace, rlimit); x86-specific items like `MAP_32BIT`, `MAP_ABOVE4G`, `PTRACE_ARCH_PRCTL`, `FP_XSTATE_MAGIC2`; `WORDSIZE=0x40`, `NFDBITS=0x40`.
- **Dependencies:** Only imports `syscall`; values come from generated `cgo -godefs` against Linux headers.
- **Integration role:** Foundation for higher-level `unix` wrappers used by runc/vendor code when issuing syscalls/ioctls and decoding errno/signal names.
- **Risks:** Regeneration drift vs kernel headers/toolchain can silently change constants; manual edits are unsafe (overwritten); wrong-arch build selection would cause incorrect ioctl/flag encoding.
- **Study notes:** This file is reference data, not logic; focus review on architecture-specific deltas and consumers that assume specific numeric values.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_linux_arm.go`
- **Purpose:** Linux/32-bit ARM generated syscall constant catalog and errno/signal tables.
- **Important symbols/config:** `//go:build arm && linux`; `WORDSIZE=0x20`, `NFDBITS=0x20`; ARM-specific ptrace constants (`PTRACE_GETWMMXREGS`, `PTRACE_GETVFPREGS`, `PTRACE_SET_SYSCALL`, FDPIC-related constants); `PR_SET_PTRACER_ANY=0xffffffff`.
- **Dependencies:** `syscall` only; generated from ARM kernel headers.
- **Integration role:** Supplies ARM ABI-correct numbers for runc’s transitive `unix` calls, especially ioctl structs/sizes on 32-bit.
- **Risks:** 32-bit ioctl size/layout differences are easy to misuse across shared code; numeric divergence from amd64 (e.g., `O_*`, `F_*`, ioctl encodings) can break portability if assumptions leak.
- **Study notes:** Compare with amd64 for ABI-sensitive areas (`O_DIRECT`, `F_GETLK`, `_IOC`-encoded ops) when debugging ARM-only failures.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_linux_arm64.go`
- **Purpose:** Linux/arm64 generated constants + errno/signal metadata.
- **Important symbols/config:** `//go:build arm64 && linux`; arm64 feature constants like `PROT_BTI`, `PROT_MTE`, `PTRACE_PEEKMTETAGS`, `PTRACE_POKEMTETAGS`, and register-context magic values (`SVE_MAGIC`, `ZA_MAGIC`, `ZT_MAGIC`, `FPSIMD_MAGIC`, etc.); `WORDSIZE=0x40`.
- **Dependencies:** `syscall`; generated via `godefs` against arm64 headers.
- **Integration role:** Enables arm64-specific syscall/protection/debug features through stable Go constants used by `unix` consumers.
- **Risks:** Kernel feature gating matters: constants may exist while runtime kernel lacks support; consumers must handle `ENOSYS`/`EINVAL` gracefully.
- **Study notes:** Good file to inspect when tracing arm64-only failures around memory tagging, BTI, or ptrace register access.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_linux_loong64.go`
- **Purpose:** Linux/loong64 generated syscall/errno/signal mapping.
- **Important symbols/config:** `//go:build loong64 && linux`; includes LoongArch register-context magics (`FPU_CTX_MAGIC`, `LSX_CTX_MAGIC`, `LASX_CTX_MAGIC`, `LBT_CTX_MAGIC`); `WORDSIZE=0x40`, `NFDBITS=0x40`.
- **Dependencies:** `syscall`; generated from loong64 kernel headers.
- **Integration role:** Provides loong64 ABI constants required by generic `unix` call sites in vendored runc dependencies.
- **Risks:** Newer architecture support can lag in downstream code paths/tests; consumers may incorrectly assume x86/arm semantics where loong64 values differ.
- **Study notes:** Prioritize cross-arch assumptions in ptrace/FPU context handling and ioctl call assembly.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_linux_mips.go`
- **Purpose:** Linux/32-bit MIPS generated constants and errno/signal tables.
- **Important symbols/config:** `//go:build mips && linux`; many `_IOC` values use MIPS-specific encodings (`0x2000...`/`0x8000...` patterns); notable semantic differences (`SOCK_DGRAM=1`, `SOCK_STREAM=2`, `SOL_SOCKET=0xffff`); error space includes `EINIT`, `EREMDEV`, and `EDQUOT=1133`; signal numbering differs and includes `SIGEMT`.
- **Dependencies:** `syscall`; generated from MIPS headers.
- **Integration role:** Critical ABI translation layer so Go `unix` callers emit valid MIPS syscall/ioctl/socket parameters.
- **Risks:** Highest portability risk among these files: assuming Linux “common” numeric values breaks badly on MIPS (socket types/options, errno numbers, tty/ioctl values).
- **Study notes:** When debugging MIPS issues, verify raw numeric constants first; do not infer behavior from amd64 tables.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_linux_mips64.go`
- **Purpose:** Linux/mips64 generated constant/error/signal mapping (N64 ABI).
- **Important symbols/config:** `//go:build mips64 && linux`; retains MIPS-style ioctl/socket encoding differences, but with 64-bit traits (`WORDSIZE=0x40`, `NFDBITS=0x40`); errno/signals align with MIPS family custom numbering.
- **Dependencies:** `syscall`; generated from mips64 headers.
- **Integration role:** Ensures 64-bit MIPS builds of `unix` consumers use correct ABI constants for syscall and ioctl interactions.
- **Risks:** Mixed assumptions between mips32/mips64 and mainstream Linux ABIs can cause subtle runtime breakage; especially dangerous in shared socket/tty code paths.
- **Study notes:** Treat as MIPS-specialized, not “just 64-bit Linux”; cross-check constants against mips (endianness/ABI) during incident analysis.

### `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/zerrors_linux_mips64le.go`
- **Purpose:** Linux/mips64le generated constants + errno/signal metadata for little-endian MIPS64.
- **Important symbols/config:** `//go:build mips64le && linux`; structurally close to `mips64` with MIPS-specific socket/ioctl/error numbering; endian/ABI-specific literal differences (e.g., some IPV6 and ioctl encodings).
- **Dependencies:** `syscall`; generated from mips64le kernel headers.
- **Integration role:** Supplies ABI-correct constants for little-endian MIPS64 targets used by vendored `unix` code in runc dependency graph.
- **Risks:** Assuming `mips64 == mips64le` numerically can fail for bitmask/ioctl details; endian-sensitive `_IOC` values are especially fragile.
- **Study notes:** For cross-endian bugs, diff this file directly against `zerrors_linux_mips64.go`; focus on bitmask and ioctl constants first.

