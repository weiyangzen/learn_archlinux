# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zerrors_linux_mips64le.go

Source group: `group-028113-7a73a91d49ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zerrors_linux_amd64.go`
- **Purpose:** Generated Linux/amd64 constant surface for `golang.org/x/sys/unix` (ioctl numbers, flags, errno aliases, signals, and lookup tables).
- **Important symbols/configuration:** `//go:build amd64 && linux`; huge `const` block (`O_*`, `SO_*`, `TC*`, `TUN*`, `PTRACE_*`, `RLIMIT_*`); `WORDSIZE=0x40`, `NFDBITS=0x40`; `errorList` and `signalList`.
- **Dependencies:** Only `import "syscall"`; all typed error/signal constants wrap `syscall.Errno`/`syscall.Signal`.
- **Integration role:** Architecture-selected backend for `unix` package APIs; Buildah/vendor code compiles against these exact numeric ABIs when targeting amd64 Linux.
- **Risks:** Manual edits will be lost/regress ABI correctness; hardcoding values from another arch can break runtime ioctl/fcntl behavior.
- **Study notes:** Treat as generated kernel-header snapshot (`mkerrors.sh` + `cgo -godefs`); verify runtime issues by comparing constant values with the target arch file.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zerrors_linux_arm.go`
- **Purpose:** ARM (32-bit) Linux variant of the same generated `unix` constants/tables.
- **Important symbols/configuration:** `//go:build arm && linux`; `WORDSIZE=0x20`, `NFDBITS=0x20`; 32-bit-specific encodings (many ioctl/fcntl constants differ from amd64); ARM ptrace extras (`PTRACE_GETVFPREGS`, `PTRACE_GETWMMXREGS`, `PTRACE_SET_SYSCALL`).
- **Dependencies:** `syscall` for typed errno/signal constants and lookup table typing.
- **Integration role:** Activated only for GOARCH=arm; preserves ARM ABI correctness for syscall wrappers and callers.
- **Risks:** Portability bugs if code assumes amd64 values (example classes: `F_GETLK`, `O_DIRECT`, ioctl encodings).
- **Study notes:** For ARM bugs, diff this file against amd64/arm64 first; many semantic names are same but numbers are not.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zerrors_linux_arm64.go`
- **Purpose:** Linux/arm64 generated constants and error/signal metadata for `unix`.
- **Important symbols/configuration:** `//go:build arm64 && linux`; `WORDSIZE=0x40`; arm64-specific features/constants like `PROT_BTI`, `PROT_MTE`, `PTRACE_PEEKMTETAGS`, `PTRACE_POKEMTETAGS`, and multiple ARM state magic values (`SVE_MAGIC`, `ZA_MAGIC`, etc.).
- **Dependencies:** `syscall` only.
- **Integration role:** arm64 ABI source-of-truth for low-level operations in vendored `x/sys/unix`.
- **Risks:** Architecture-specific security/memory features (BTI/MTE) can be silently wrong if constants are mixed with other arch files.
- **Study notes:** Useful file when analyzing arm64 ptrace, memory-protection, or advanced register-state handling issues.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zerrors_linux_loong64.go`
- **Purpose:** Linux/loong64 generated constant/error/signal definitions.
- **Important symbols/configuration:** `//go:build loong64 && linux`; loong64-specific context magic constants (`FPU_CTX_MAGIC`, `LSX_CTX_MAGIC`, `LASX_CTX_MAGIC`, `LBT_CTX_MAGIC`); `WORDSIZE=0x40`.
- **Dependencies:** `syscall`.
- **Integration role:** Ensures LoongArch builds resolve the right ioctl/flag/errno numerics through the shared `unix` API.
- **Risks:** Emerging-arch support often fails via subtle constant drift; cross-arch assumptions (even when names match) are unsafe.
- **Study notes:** Prioritize this file when debugging loong64 ptrace/context or SIMD-state related syscall interactions.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zerrors_linux_mips.go`
- **Purpose:** Linux/mips (32-bit) generated ABI constants plus MIPS-specific errno/signal mappings.
- **Important symbols/configuration:** `//go:build mips && linux`; extensive MIPS-encoded ioctl values (`0x2000...` patterns), `WORDSIZE=0x20`, `NFDBITS=0x20`; socket ABI differences (`SOCK_DGRAM=1`, `SOCK_STREAM=2`, `SOL_SOCKET=0xffff`); distinct errno space (`EADDRINUSE=125`, `EDQUOT=1133`, `EINIT`, `EREMDEV`).
- **Dependencies:** `syscall`.
- **Integration role:** Critical compatibility layer for MIPS-specific kernel ABI and legacy signal/errno numbering.
- **Risks:** Highest cross-arch mismatch risk in this group; even aliases differ (`EDEADLK` vs `EDEADLOCK` are different values here).
- **Study notes:** Never reuse generic Linux errno/signal assumptions on MIPS; always reference this file directly for numeric truth.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zerrors_linux_mips64.go`
- **Purpose:** Linux/mips64 generated constants and lookup tables, aligned to MIPS-family ABI conventions.
- **Important symbols/configuration:** `//go:build mips64 && linux`; retains many MIPS-style encodings and signal numbering; `WORDSIZE=0x40`; same distinctive errno set as mips (`EINIT`, `EREMDEV`, `EDQUOT=1133`).
- **Dependencies:** `syscall`.
- **Integration role:** 64-bit MIPS target backend for all vendored `unix` low-level symbols.
- **Risks:** 64-bit word size does not imply “amd64-like” values; many numbers still follow MIPS conventions.
- **Study notes:** When triaging mips64 issues, compare against both mips and non-MIPS 64-bit files to separate word-size effects from ABI-family effects.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zerrors_linux_mips64le.go`
- **Purpose:** Linux/mips64le generated constants; little-endian variant of MIPS64 target definitions.
- **Important symbols/configuration:** `//go:build mips64le && linux`; constant set closely mirrors mips64, including MIPS-style ioctl/socket/errno model and `WORDSIZE=0x40`.
- **Dependencies:** `syscall`.
- **Integration role:** Selected for GOARCH=mips64le to guarantee endian/arch-correct numeric interfaces in `unix`.
- **Risks:** Assuming parity with amd64/arm64 will break syscall behavior; MIPS-family errno and socket semantics still apply.
- **Study notes:** For mips64le debugging, start from this file, then diff against mips64 to isolate endian-sensitive issues vs shared MIPS ABI rules.

