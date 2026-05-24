# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/bits/pthread_stack_min.h

Source group: `group-003065-1c1de13be0ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/bits/fcntl.h`

- **Purpose**: AArch64 Linux ABI-specific `fcntl` bits and lock structs used by public `<fcntl.h>`.
- **Important symbols/config**:
  - Open flags: `__O_DIRECTORY`, `__O_NOFOLLOW`, `__O_DIRECT`, `__O_LARGEFILE` (`0` on this ABI).
  - 64-bit lock commands: `F_GETLK64`, `F_SETLK64`, `F_SETLKW64`.
  - Structs: `struct flock`; optional `struct flock64` under `__USE_LARGEFILE64`.
- **Dependencies**:
  - Include-guard contract requires `_FCNTL_H` (must come through `<fcntl.h>`).
  - Uses internal types `__off_t`, `__off64_t`, `__pid_t`.
  - Pulls generic Linux definitions via `<bits/fcntl-linux.h>`.
- **Integration role**: Provides architecture-correct constants/layouts so user-space `open`/`fcntl` behavior matches kernel ABI.
- **Risks**:
  - Any mismatch in struct layout or flag values breaks file-locking/open semantics.
  - `__O_LARGEFILE == 0` can surprise readers expecting a real bit.
- **Study notes**: Compare with kernel UAPI and generic `bits/fcntl-linux.h` to see what is arch-specific vs shared.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/bits/hwcap.h`

- **Purpose**: Defines AArch64 `AT_HWCAP`, `AT_HWCAP2`, `AT_HWCAP3` feature bits exposed via `<sys/auxv.h>`.
- **Important symbols/config**:
  - Large feature bitmap set (`HWCAP_*`, `HWCAP2_*`, `HWCAP3_*`) covering SIMD/crypto/SVE/SME/MTE/BTI and newer extensions.
  - Uses `1UL << n` for higher-order bits (width-sensitive).
- **Dependencies**:
  - Must be included only through `<sys/auxv.h>` (`_SYS_AUXV_H` check).
  - Commented coupling with kernel `<asm/hwcap.h>` and glibc `dl-procinfo.c`.
- **Integration role**: Central feature-detection constants for runtime dispatch, IFUNC selection, and capability checks.
- **Risks**:
  - Drift from kernel bit assignments causes wrong CPU feature detection.
  - Type-width/sign mistakes at high bit positions can corrupt checks.
- **Study notes**: Verify bit-for-bit alignment with kernel headers and inspect `dl-procinfo.c` synchronization points.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/bits/mman.h`

- **Purpose**: AArch64 additions for memory mapping/protection APIs under `<sys/mman.h>`.
- **Important symbols/config**:
  - Protection flags: `PROT_BTI`, `PROT_MTE`.
  - GNU-only pkey permission bits: `PKEY_UNRESTRICTED`, `PKEY_DISABLE_*` under `__USE_GNU`.
- **Dependencies**:
  - Must come through `<sys/mman.h>` (`_SYS_MMAN_H` check).
  - Includes shared map flags and Linux declarations via `<bits/mman-map-flags-generic.h>` and `<bits/mman-linux.h>`.
- **Integration role**: Exposes arch security/memory-tagging controls to user-space `mmap`/`mprotect` APIs.
- **Risks**:
  - Incorrect sync with kernel `asm/mman.h` can produce invalid protection behavior.
  - GNU-gated pkey macros may be unavailable unless feature-test macros are set.
- **Study notes**: Track where `PROT_BTI`/`PROT_MTE` are consumed in loaders, JITs, and hardened runtimes.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/bits/procfs.h`

- **Purpose**: AArch64 procfs register type mappings for `<sys/procfs.h>`.
- **Important symbols/config**:
  - `typedef __uint64_t elf_greg_t`.
  - `ELF_NGREG` derived from `sizeof(struct user_regs_struct)`.
  - `elf_gregset_t` as array form; `elf_fpregset_t` mapped to `struct user_fpsimd_struct`.
- **Dependencies**:
  - Must be included through `<sys/procfs.h>` (`_SYS_PROCFS_H` check).
  - Depends on kernel-visible structs `user_regs_struct` and `user_fpsimd_struct`.
- **Integration role**: Supports debugger/core-dump/proc tooling expectations for register set representation.
- **Risks**:
  - ABI/tooling break if kernel struct definitions or expected array semantics drift.
- **Study notes**: Review consumers in ptrace/core-note paths to confirm compatibility assumptions.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/bits/pthread_stack_min.h`

- **Purpose**: Defines minimum pthread stack size for Linux/AArch64.
- **Important symbols/config**:
  - `PTHREAD_STACK_MIN 131072` (128 KiB), with note about accommodating 64 KiB page systems.
- **Dependencies**: None in-file; consumed by pthread APIs and limits logic.
- **Integration role**: Baseline lower bound for thread stack allocation checks.
- **Risks**:
  - Too-low values risk runtime failure; too-high values increase memory footprint.
- **Study notes**: Tie this to guard-size defaults and actual page-size-dependent runtime behavior.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/bits/rseq.h`

- **Purpose**: AArch64 restartable sequences signature constants for `<sys/rseq.h>`.
- **Important symbols/config**:
  - `RSEQ_SIG_CODE 0xd428bc00` (AArch64 `BRK #0x45E0` encoding).
  - Endianness split: `RSEQ_SIG_DATA` differs for `__AARCH64EB__`.
  - Public value: `RSEQ_SIG`.
- **Dependencies**:
  - Must come via `<sys/rseq.h>` (`_SYS_RSEQ_H` check).
  - Depends on architecture endianness macro.
- **Integration role**: Signature marker used before abort handlers so kernel/userspace rseq protocol is recognized correctly.
- **Risks**:
  - Wrong signature or endianness handling breaks rseq abort path recognition.
- **Study notes**: Validate code-vs-data endianness rationale; this is a subtle AArch64 big-endian edge case.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/aarch64/bits/sigstack.h`

- **Purpose**: Defines signal alternate-stack size constants for AArch64 signal handling.
- **Important symbols/config**:
  - `MINSIGSTKSZ 5120`
  - `SIGSTKSZ 16384`
- **Dependencies**:
  - Header intended via `<signal.h>`/`<sys/ucontext.h>`; guarded by `_SIGNAL_H` or `_SYS_UCONTEXT_H`.
- **Integration role**: Provides default/minimum sizing inputs for `sigaltstack` and signal-handler stack planning.
- **Risks**:
  - Under-sized alt stack can cause handler overflow in complex handlers.
  - Constants may become conservative/insufficient as architectural state grows.
- **Study notes**: Compare with other arch values and with modern handler requirements (e.g., extended context save areas).

