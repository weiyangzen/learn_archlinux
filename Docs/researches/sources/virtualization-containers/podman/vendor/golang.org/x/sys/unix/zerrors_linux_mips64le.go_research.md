# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zerrors_linux_mips64le.go

Source group: `group-035852-1f916e4c5778`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zerrors_linux_amd64.go`
- **Purpose**: Generated Linux/amd64 constant/error/signal bindings for `golang.org/x/sys/unix`; canonical numeric ABI map for this arch.
- **Important symbols/config**: `//go:build amd64 && linux`; large `const` block (ioctl/open/socket/tty/etc.), `Errors` constants (`syscall.Errno`), `Signals` constants (`syscall.Signal`), `errorList`, `signalList`.
- **Architecture markers**: `WORDSIZE=0x40`, `NFDBITS=0x40`, x86-leaning flags like `MAP_32BIT`, `MAP_ABOVE4G`; 64-bit sentinel `PR_SET_PTRACER_ANY=0xffffffffffffffff`.
- **Dependencies**: Only `import "syscall"`; consumed by other `unix` package code for strerror/signal-string paths and syscall wrappers.
- **Integration role**: Vendor-pinned ABI contract for Podman’s transitive Go syscall usage on amd64 Linux.
- **Risks / study notes**: Generated file (`mkerrors.sh` + `cgo -godefs`), so manual edits are fragile; verify behavior via matching build tag file, not by cross-arch constant assumptions.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zerrors_linux_arm.go`
- **Purpose**: Same binding layer for Linux/32-bit ARM.
- **Important symbols/config**: `//go:build arm && linux`; full constant/error/signal sets plus `errorList`/`signalList`.
- **Architecture markers**: `WORDSIZE=0x20`, `NFDBITS=0x20`; `PR_SET_PTRACER_ANY=0xffffffff`; ARM-specific ptrace constants (`PTRACE_GETVFPREGS`, `PTRACE_GETWMMXREGS`, `PTRACE_GETFDPIC`, etc.).
- **Dependencies**: `syscall` only; data consumed by `unix` package APIs and error/signal formatting.
- **Integration role**: Ensures Podman’s vendored `x/sys/unix` resolves correct ARM syscall numerics at compile time.
- **Risks / study notes**: Many values differ from amd64 (fcntl/open/ioctl sizes); portability bugs happen if code hardcodes numeric literals instead of these symbols.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zerrors_linux_arm64.go`
- **Purpose**: Linux/arm64 generated ABI map.
- **Important symbols/config**: Build tag `arm64 && linux`; same structure (const/errors/signals/tables).
- **Architecture markers**: 64-bit base (`WORDSIZE=0x40`, `NFDBITS=0x40`) plus arm64 feature constants: `PROT_BTI`, `PROT_MTE`, `PTRACE_PEEKMTETAGS`, `PTRACE_POKEMTETAGS`, and many context magic IDs (`SVE_MAGIC`, `FPSIMD_MAGIC`, `ZA_MAGIC`, `ZT_MAGIC`, etc.).
- **Dependencies**: `syscall` import; table data supports runtime name/description mapping.
- **Integration role**: Enables arm64-specific kernel feature plumbing without per-call numeric branching.
- **Risks / study notes**: Newer arm64 features can drift with kernel headers; regeneration is required when upgrading `x/sys` or targeting newer kernel ABIs.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zerrors_linux_loong64.go`
- **Purpose**: Linux/loong64 generated constants and errno/signal mappings.
- **Important symbols/config**: `//go:build loong64 && linux`; standard const/errors/signals/table layout.
- **Architecture markers**: `WORDSIZE=0x40`; LoongArch-specific context magic constants (`FPU_CTX_MAGIC`, `LSX_CTX_MAGIC`, `LASX_CTX_MAGIC`, `LBT_CTX_MAGIC`).
- **Dependencies**: `syscall` only.
- **Integration role**: Supplies correct LoongArch ABI values to shared `unix` code used by vendored Podman dependencies.
- **Risks / study notes**: Less-common arch path; test coverage can be thinner, so incorrect assumptions from amd64 are higher risk.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zerrors_linux_mips.go`
- **Purpose**: Linux/mips (32-bit) ABI binding file.
- **Important symbols/config**: `//go:build mips && linux`; same generated structure with large constant maps plus error/signal tables.
- **Architecture markers**: Strong ABI divergence: `WORDSIZE=0x20`, `NFDBITS=0x20`, `SOCK_DGRAM=0x1`/`SOCK_STREAM=0x2`, `SOL_SOCKET=0xffff`, `O_NONBLOCK=0x80`; many ioctl encodings carry `0x2000...`.
- **Error/signal quirks**: errno numbering differs from mainstream Linux arches; has `EINIT`, `EREMDEV`; `EDQUOT=0x46d` (1133) and separate `EDEADLK`/`EDEADLOCK`; includes `SIGEMT`, different signal numbers.
- **Dependencies/integration**: `syscall`; required for correct MIPS syscall/error interpretation in `unix`.
- **Risks / study notes**: Highest portability hazard in this set; never assume errno/signal numbers are uniform across arches.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zerrors_linux_mips64.go`
- **Purpose**: Linux/mips64 ABI constants/errors/signals.
- **Important symbols/config**: Build tag `mips64 && linux`; generated from headers, same layout.
- **Architecture markers**: Keeps many MIPS semantic differences (`SOL_SOCKET=0xffff`, MIPS-style ioctl/socket/open values), but `WORDSIZE=0x40`.
- **Error/signal quirks**: Matches MIPS-family remapped errno model (including `EINIT`, `EREMDEV`, `EDQUOT=1133`) and MIPS signal numbering (`SIGEMT` present).
- **Dependencies**: `syscall`.
- **Integration role**: 64-bit MIPS-specific source selected by Go build tags to preserve ABI correctness.
- **Risks / study notes**: Easy to conflate with mips64le or generic 64-bit Linux; value patterns remain MIPS-specific despite 64-bit word size.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zerrors_linux_mips64le.go`
- **Purpose**: Linux/mips64 little-endian variant of the generated ABI map.
- **Important symbols/config**: `//go:build mips64le && linux`; same constant/error/signal/table structure.
- **Architecture markers**: Numerically very close to `mips64` file; `WORDSIZE=0x40`; same MIPS-style socket/ioctl/open encodings and signal layout.
- **Error/signal quirks**: Same MIPS-family errno scheme (`EINIT`, `EREMDEV`, `EDQUOT=1133`, nonstandard numeric placements).
- **Dependencies/integration**: `syscall`; selected strictly by build tag for LE MIPS64 binaries.
- **Risks / study notes**: Endianness split is build-tag-driven; when auditing behavior, pair this file with `mips64` and verify consumers avoid implicit native-endian assumptions.

