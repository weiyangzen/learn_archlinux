# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/bits/pthread_stack_min.h

Source group: `group-003100-95f760de88fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/bits/fcntl.h`

- **Purpose**: LoongArch Linux ABI-specific `fcntl` bits/types layer used by public `<fcntl.h>`, mainly lock struct layout and 64-bit behavior.
- **Important symbols/config**:
  - Include guard enforcement: errors if included directly (`_FCNTL_H` must be set by `<fcntl.h>`).
  - `#if __WORDSIZE == 64`: `__O_LARGEFILE = 0`; `F_GETLK64/F_SETLK64/F_SETLKW64` aliased numerically to legacy lock cmds (5/6/7).
  - `struct flock` switches `l_start/l_len` type via `__USE_FILE_OFFSET64` (`__off_t` vs `__off64_t`).
  - Optional `struct flock64` under `__USE_LARGEFILE64`.
  - Pulls common Linux constants from `<bits/fcntl-linux.h>`.
- **Dependencies**: `<bits/wordsize.h>`, glibc internal typedefs/macros (`__off_t`, `__pid_t`, feature-test macros), generic Linux fcntl bits header.
- **Integration role**: Architecture override layer ensuring LoongArch ABI-correct record-lock structs/command constants while reusing generic Linux definitions.
- **Risks**:
  - ABI break risk if field types/order/alignment change.
  - Comment notes future 128-bit revision need; current assumptions are 64-bit-centric.
  - Feature macro mismatches (`__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`) can cause type-size surprises in consumers.
- **Study notes**: Compare with kernel `fcntl` ABI expectations and other arch variants to track where LoongArch diverges vs pure generic Linux.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/bits/hwcap.h`

- **Purpose**: Defines LoongArch `AT_HWCAP` bit flags exposed via `<sys/auxv.h>`.
- **Important symbols/config**:
  - Direct-include guard requires `_SYS_AUXV_H`.
  - `HWCAP_LOONGARCH_*` bits 0..14: CPUCFG, LAM, UAL, FPU, LSX, LASX, CRC32, COMPLEX, CRYPTO, LVZ, LBT_{X86,ARM,MIPS}, PTW, LSPW.
  - Explicit requirement to match kernel `<asm/hwcap.h>`.
- **Dependencies**: Kernel/userspace contract for auxv HWCAP bitmap; `<sys/auxv.h>` inclusion path.
- **Integration role**: Enables runtime feature detection in libc/apps through `getauxval(AT_HWCAP)` bit tests.
- **Risks**:
  - Kernel/glibc desync would mis-detect CPU capabilities.
  - New kernel bits require synchronized header updates.
- **Study notes**: Verify meaning of less-obvious flags (e.g., LAM/PTW/LSPW) against kernel docs when auditing feature dispatch code.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/bits/procfs.h`

- **Purpose**: Defines LoongArch ELF register set types for `<sys/procfs.h>`/debugging-corefile interfaces.
- **Important symbols/config**:
  - Direct-include guard requires `_SYS_PROCFS_H`.
  - `elf_greg_t = __uint64_t`.
  - `ELF_NGREG` computed from `sizeof(struct user_regs_struct)/sizeof(elf_greg_t)`.
  - `elf_gregset_t` array of `ELF_NGREG`.
  - FP/vector sets:
    - `ELF_NFPREG 34` with comment explaining composition.
    - `elf_fpreg_t` union (`double`/`float`), `elf_fpregset_t[ELF_NFPREG]`.
    - `elf_lsxregset_t[32]` aligned 16 bytes.
    - `elf_lasxregset_t[32]` aligned 32 bytes.
- **Dependencies**: `struct user_regs_struct` definition from surrounding procfs/uapi context; compiler support for `__attribute__((aligned))`.
- **Integration role**: ABI glue for ptrace/procfs/core-dump register representation and tooling interoperability (debuggers, unwinders).
- **Risks**:
  - Any mismatch with kernel register structs/counts/alignment can break debugging/core parsing.
  - Alignment-sensitive vector types may fail on non-conforming toolchains.
- **Study notes**: Cross-check with LoongArch kernel ptrace/uapi register definitions when validating crash-dump or debugger issues.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/bits/pthread_stack_min.h`

- **Purpose**: Sets architecture-specific `PTHREAD_STACK_MIN`.
- **Important symbols/config**:
  - `#define PTHREAD_STACK_MIN 131072` (128 KiB), justified as at least two 64 KiB pages.
- **Dependencies**: Consumed by pthread APIs and any stack-size validation logic.
- **Integration role**: Lower bound for thread stack allocation defaults/validation on LoongArch Linux.
- **Risks**:
  - If platform/runtime needs exceed this minimum, too-small custom stacks may still pass compile-time checks but fail at runtime.
- **Study notes**: Review with guard size and TLS footprint expectations in NPTL paths for practical minimums beyond macro constant.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/bits/rseq.h`

- **Purpose**: LoongArch restartable sequences architecture constants for `<sys/rseq.h>`.
- **Important symbols/config**:
  - Direct-include guard requires `_SYS_RSEQ_H`.
  - `RSEQ_SIG 0x002a0010`, documented as LoongArch `break 0x10` instruction encoding.
- **Dependencies**: Linux rseq ABI and userspace/kernel agreement on abort-signature encoding.
- **Integration role**: Required marker before rseq abort handlers so kernel/userspace/tools recognize rseq critical-section abort points.
- **Risks**:
  - Wrong signature breaks rseq correctness.
  - Instruction choice can affect tooling decode behavior/speculation concerns (explicitly noted in comments).
- **Study notes**: When investigating rseq failures, verify emitted abort signature matches this constant in built binaries.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/loongarch/bits/sigstack.h`

- **Purpose**: Defines signal alternate-stack size constants for LoongArch.
- **Important symbols/config**:
  - Internal guard `_BITS_SIGSTACK_H`.
  - Inclusion restricted to `<signal.h>`/`<sys/ucontext.h>` paths.
  - `MINSIGSTKSZ 4096`, `SIGSTKSZ 16384`.
- **Dependencies**: Signal subsystem headers and runtime signal-handler stack usage.
- **Integration role**: Provides baseline sizes for `sigaltstack` setup and related libc/public macros.
- **Risks**:
  - Constants may be insufficient for heavy handlers or large context features unless callers provision larger alt stacks.
- **Study notes**: Practical deployments should treat these as minima/defaults; audit applications with deep handlers or sanitizer-heavy stacks.

