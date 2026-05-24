# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_linux_mips64le.go

Source group: `group-037635-cf1265fad897`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_linux_amd64.go`
- **Purpose**: Auto-generated Linux/amd64 syscall constant surface for `golang.org/x/sys/unix`: ioctl numbers, file/socket flags, errno aliases, signal aliases, plus `errorList`/`signalList` name+description tables.
- **Important symbols/config**:
  - Build gating: `//go:build amd64 && linux`.
  - Generation provenance: `mkerrors.sh` + `cgo -godefs` against `/tmp/amd64/include`.
  - Architecture-specific values like `WORDSIZE=0x40`, `NFDBITS=0x40`, and amd64-only mapping flags (`MAP_32BIT`, `MAP_ABOVE4G`).
- **Dependencies**: Only imports `syscall`; numeric values come from Linux headers at generation time.
- **Integration role**: Provides the exact ABI numbers used by vendored `x/sys/unix` call wrappers so higher-level skopeo/container code can issue correct Linux syscalls on amd64.
- **Risks**:
  - Manual edits will desync from generated source of truth.
  - Kernel/header drift can make vendored constants stale.
  - Duplicate aliases (`EDEADLK`/`EDEADLOCK`, `ENOTSUP`/`EOPNOTSUPP`) can mislead naive equality/name checks.
- **Study notes**: Treat as ABI data, not logic; compare only when debugging arch-specific syscall behavior.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_linux_arm.go`
- **Purpose**: Same generated constant/error/signal table for Linux 32-bit ARM.
- **Important symbols/config**:
  - Build tag: `arm && linux`.
  - `WORDSIZE=0x20`, `NFDBITS=0x20`.
  - ARM-specific numeric differences in `F_*` lock opcodes, `O_*` flags, ioctl encodings, and `PR_SET_PTRACER_ANY=0xffffffff`.
- **Dependencies**: `syscall`; generated from `/tmp/arm/include`.
- **Integration role**: Ensures vendored syscall wrappers use ARM-correct numbers rather than amd64 defaults.
- **Risks**:
  - Subtle cross-arch incompatibility if code assumes shared numeric values.
  - 32-bit-specific truncation/bitmask assumptions can break portable syscall code.
- **Study notes**: When debugging ARM-only failures, diff this file against amd64 for the exact constant mismatch.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_linux_arm64.go`
- **Purpose**: Generated Linux/arm64 constants and errno/signal metadata.
- **Important symbols/config**:
  - Build tag: `arm64 && linux`.
  - Includes arm64-specific CPU context/memory features: `PROT_BTI`, `PROT_MTE`, `PTRACE_PEEKMTETAGS`, `PTRACE_POKEMTETAGS`, and magic tags (`SVE_MAGIC`, `ZA_MAGIC`, `ZT_MAGIC`, etc.).
  - `WORDSIZE=0x40`, `NFDBITS=0x40`.
- **Dependencies**: `syscall`; generated from `/tmp/arm64/include` (`-fsigned-char` noted in header).
- **Integration role**: Enables arm64-specific ptrace/protection/syscall operations while keeping generic unix API stable.
- **Risks**:
  - New kernel arm64 features may lag in vendored snapshots.
  - Feature constants may exist while runtime kernel support is absent; callers still need runtime capability checks.
- **Study notes**: Good reference for modern arm64 Linux feature surface and ptrace extensions.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_linux_loong64.go`
- **Purpose**: Generated Linux/loong64 syscall constants plus errno/signal mapping tables.
- **Important symbols/config**:
  - Build tag: `loong64 && linux`.
  - LoongArch-specific context constants: `FPU_CTX_MAGIC`, `LSX_CTX_MAGIC`, `LASX_CTX_MAGIC`, `LBT_CTX_MAGIC`.
  - `WORDSIZE=0x40`.
- **Dependencies**: `syscall`; generated from `/tmp/loong64/include`.
- **Integration role**: Supplies correct LoongArch ABI numbers for vendored unix calls without special-case logic in upper layers.
- **Risks**:
  - Emerging architecture: higher chance of kernel/userspace constant evolution versus mature arches.
  - Easy to misdiagnose as generic Linux issue when it is loong64 ABI-specific.
- **Study notes**: Focus on arch-only symbols when triaging loong64 breakage; most shared constants mirror arm64/amd64 patterns.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_linux_mips.go`
- **Purpose**: Generated Linux/mips constants and lookup tables; this file shows heavy ABI divergence.
- **Important symbols/config**:
  - Build tag: `mips && linux` (32-bit).
  - Major value differences: `SOL_SOCKET=0xffff`, `SO_*` numbering, `SOCK_STREAM=0x2` / `SOCK_DGRAM=0x1`, many ioctl encodings with `0x2000...` prefixes.
  - Signal numbering differs (includes `SIGEMT`; e.g., `SIGBUS=0xa`).
  - Errno space differs substantially (`EDEADLOCK` distinct from `EDEADLK`; `EDQUOT=0x46d`; includes `EINIT`, `EREMDEV`).
- **Dependencies**: `syscall`; generated from `/tmp/mips/include`.
- **Integration role**: Critical compatibility layer for MIPS N32/O32-style ABI constants inside shared unix package APIs.
- **Risks**:
  - Highest portability risk: assumptions based on “Linux == same numbers” fail here.
  - Unknown-description entries (`"unknown error 141/142"`) in `errorList` indicate incomplete semantic labels.
- **Study notes**: For MIPS bugs, trust this file’s literal values over cross-arch intuition.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_linux_mips64.go`
- **Purpose**: Generated Linux/mips64 constants/errors/signals; closely related to mips with 64-bit word sizing.
- **Important symbols/config**:
  - Build tag: `mips64 && linux`.
  - Keeps many MIPS-specific conventions (`SOL_SOCKET=0xffff`, `SO_TYPE`/`SO_STYLE` mappings, non-x86 signal ordering).
  - `WORDSIZE=0x40`, `NFDBITS=0x40`.
- **Dependencies**: `syscall`; generated from `/tmp/mips64/include`.
- **Integration role**: Provides 64-bit MIPS ABI values to keep syscall wrappers accurate for that target.
- **Risks**:
  - Easy confusion between mips and mips64 constants where some values match and others do not.
  - MIPS-specific errno oddities still apply (e.g., `EDQUOT` high numeric code).
- **Study notes**: Compare directly against mips file when diagnosing 32/64-bit target differences.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zerrors_linux_mips64le.go`
- **Purpose**: Generated Linux/mips64le variant of the same ABI constant/error/signal dataset.
- **Important symbols/config**:
  - Build tag: `mips64le && linux`.
  - Content is effectively the little-endian 64-bit MIPS counterpart; numeric syscall constants generally mirror mips64 here.
  - Maintains same MIPS-specific socket/signal/errno model (`SOL_SOCKET=0xffff`, `SIGEMT`, high-value `EDQUOT`).
- **Dependencies**: `syscall`; generated from `/tmp/mips64le/include`.
- **Integration role**: Lets vendored unix code compile/run correctly on little-endian MIPS64 targets without runtime conditionals.
- **Risks**:
  - Endianness-specific runtime bugs can be misattributed since constants appear similar to mips64.
  - Same stale-generation risk as all `zerrors_*` files.
- **Study notes**: Treat mips64 and mips64le as separate ABI targets in CI/repro, even when this file looks near-identical.

