# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/zerrors_linux_mips64le.go

Source group: `group-035029-87baff6a674c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `zerrors_linux_amd64.go`
- **Purpose**: Auto-generated Linux/amd64 constant map for `golang.org/x/sys/unix` (`ioctl`, `fcntl`, socket/file flags, errno, signal numbers, and string tables).
- **Key symbols/config**: `//go:build amd64 && linux`; large `const` block; `errorList` and `signalList`; aliases like `EDEADLOCK == EDEADLK`, `EOPNOTSUPP == ENOTSUP`; `WORDSIZE=0x40`, `NFDBITS=0x40`.
- **Dependencies**: Only `syscall` import plus generated values from kernel headers via `mkerrors.sh` + `cgo -godefs`.
- **Integration role**: Base architecture mapping used whenever vendored `unix` code compiles for Linux amd64; other files/functions rely on these numeric values being exact.
- **Risks/study notes**: Do not hand-edit; regeneration must match kernel headers/toolchain. Validate tricky areas when debugging cross-arch behavior: socket opts, `O_*` flags, `ioctl` request encodings.

## `zerrors_linux_arm.go`
- **Purpose**: Same generated error/constant surface for Linux ARM (32-bit).
- **Key symbols/config**: `//go:build arm && linux`; 32-bit traits `WORDSIZE=0x20`, `NFDBITS=0x20`, `PR_SET_PTRACER_ANY=0xffffffff`; many `ioctl` encodings differ from amd64 due to ABI size/layout.
- **Dependencies**: `syscall`; generated from ARM header set (`-I/tmp/arm/include`).
- **Integration role**: Enables correct compile/runtime syscall constants for ARM builds in vendored `x/sys/unix`.
- **Risks/study notes**: High mismatch risk if comparing against amd64 assumptions (especially `O_*`, `BLK*`, `PERF_EVENT_IOC_*`, and struct-sized ioctl numbers). Treat ARM values as authoritative for ARM only.

## `zerrors_linux_arm64.go`
- **Purpose**: Linux arm64 constant/error/signal table for `unix` package.
- **Key symbols/config**: `//go:build arm64 && linux`; includes arm64-specific register/state constants (`ESR_MAGIC`, `FPSIMD_MAGIC`, `SVE_MAGIC`, `ZA_MAGIC`, `ZT_MAGIC`, `PROT_BTI`, `PROT_MTE`, MTE ptrace ops).
- **Dependencies**: `syscall`; generated from arm64 headers (`-fsigned-char` in generation command).
- **Integration role**: Supplies arm64-specific ABI constants for ptrace, memory protection, and standard Linux interfaces.
- **Risks/study notes**: Security/debugging features (BTI/MTE/ptrace tags) are architecture-specific and easy to misuse in portable code. Cross-arch syscall tooling must branch explicitly.

## `zerrors_linux_loong64.go`
- **Purpose**: Linux loong64 constant and errno/signal definitions.
- **Key symbols/config**: `//go:build loong64 && linux`; loongarch context magic constants (`FPU_CTX_MAGIC`, `LSX_CTX_MAGIC`, `LASX_CTX_MAGIC`, `LBT_CTX_MAGIC`); otherwise structurally similar to other 64-bit Linux ports.
- **Dependencies**: `syscall`; generated from loong64 kernel headers.
- **Integration role**: Makes vendored `unix` compile and behave correctly on loong64 platforms.
- **Risks/study notes**: LoongArch-specific ptrace/FPU context values are niche and likely under-tested in mainstream CI; regressions usually show up in low-level tooling first.

## `zerrors_linux_mips.go`
- **Purpose**: Linux mips (32-bit) syscall constant map with architecture-specific errno/signal numbering.
- **Key symbols/config**: `//go:build mips && linux`; nonstandard encodings (`0x2000...` ioctl class), different socket constants (`SOL_SOCKET=0xffff`, `SO_TYPE`/`SO_STYLE` layout), distinct signal numbers (includes `SIGEMT`), unusual errno values (`EDQUOT=1133`, `EINIT`, `EREMDEV`).
- **Dependencies**: `syscall`; generated from MIPS headers.
- **Integration role**: Critical compatibility layer so generic `unix` APIs map to MIPS kernel ABI correctly.
- **Risks/study notes**: Highest portability hazard in this set. Never assume Linux errno/signal numeric parity across arches; MIPS requires explicit handling in diagnostics, tests, and constant comparisons.

## `zerrors_linux_mips64.go`
- **Purpose**: Linux mips64 equivalent of the MIPS ABI mapping.
- **Key symbols/config**: `//go:build mips64 && linux`; retains many MIPS-specific numeric conventions (socket/termios/ioctl encodings, special errno set including `EINIT`, `EREMDEV`, `EDQUOT=1133`), with 64-bit word size.
- **Dependencies**: `syscall`; generated from mips64 headers.
- **Integration role**: Ensures correct constants for mips64 builds and avoids accidental fallback to generic/amd64 assumptions.
- **Risks/study notes**: Mixed “Linux-common names, MIPS-specific numbers” can cause subtle bugs in cross-compiled binaries and tests that hardcode errno/signal integers.

## `zerrors_linux_mips64le.go`
- **Purpose**: Linux mips64le constant/error/signal table (little-endian variant).
- **Key symbols/config**: `//go:build mips64le && linux`; largely mirrors mips64 numeric set, including MIPS-style ioctl/socket/errno conventions and extended error namespace.
- **Dependencies**: `syscall`; generated from mips64le headers.
- **Integration role**: Architecture selection via build tags gives endian/ABI-correct constants for mips64le targets.
- **Risks/study notes**: Even where mips64 and mips64le values look similar, treat them as independently generated artifacts; regenerate from correct header set when updating vendor to avoid silent ABI drift.

