# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/bits/environments.h

Source group: `group-003165-a0320a65abd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/bits/environments.h`

**Purpose**
Defines POSIX/XBS data-model capability macros for Linux RISC-V (`ILP32`/`LP64`, `off_t` width), used via `<unistd.h>`.

**Important symbols/config**
- Include guard enforcement: must come through `_UNISTD_H`.
- Depends on `__WORDSIZE` from `<bits/wordsize.h>`.
- For `__WORDSIZE==64`:
  - `ILP32_*` models marked unsupported (`-1`).
  - `LPBIG_OFFBIG` marked unsupported (`-1`).
  - `LP64_OFF64` marked supported (`1`) for V7/V6/XBS5 aliases.
- For `__WORDSIZE==32`:
  - Forces no `ILP32_OFF32` (RISC-V requires 64-bit `off_t`).
  - `ILP32_OFFBIG` supported (`1`).
  - `LP64_*`/`LPBIG_*` unsupported (`-1`).

**Dependencies**
- ABI width config (`__WORDSIZE`).
- POSIX feature-test macro ecosystem in libc headers.

**Integration role**
Communicates static ABI/file-offset model support to userspace feature logic and standards-conformance APIs.

**Risks**
- Wrong macro values would mislead feature probes and could cause ABI/API mismatches.
- Future ABI variants (e.g., alternate pointer/offset models) require updates.

**Study notes**
- RISC-V ILP32 here is explicitly “large file only”.
- Compatibility macro families (V6/XBS5) are maintained in lockstep with V7 values.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/bits/fcntl.h`

**Purpose**
RISC-V specialization for `fcntl` constants/record-lock structs, layered on Linux-generic `fcntl` bits.

**Important symbols/config**
- Include enforcement via `_FCNTL_H`.
- `__WORDSIZE==64`:
  - `__O_LARGEFILE` set to `0` (no extra flag needed when `off_t` is already 64-bit).
  - `F_GETLK64/F_SETLK64/F_SETLKW64` aliased to classic command numbers.
- `struct flock`:
  - Uses `__off_t` unless 32-bit with `__USE_FILE_OFFSET64`, then `__off64_t`.
- `struct flock64` exposed under `__USE_LARGEFILE64`.
- Pulls in shared Linux definitions via `<bits/fcntl-linux.h>`.

**Dependencies**
- `__WORDSIZE`, `__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`.
- Base types: `__off_t`, `__off64_t`, `__pid_t`.
- Generic Linux fcntl bit definitions.

**Integration role**
Bridges architecture ABI details with portable Linux `fcntl` API and large-file feature macros.

**Risks**
- Struct layout/type-width mistakes break file locking ABI.
- Mixed use of `_FILE_OFFSET_BITS=64` and legacy interfaces can be fragile if definitions diverge.

**Study notes**
- This header keeps arch deltas minimal; most constants live in `bits/fcntl-linux.h`.
- Comment flags potential future revisit for 128-bit environments.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/bits/procfs.h`

**Purpose**
Defines ELF register-set typedefs for RISC-V procfs-facing interfaces (`sys/procfs.h`).

**Important symbols/config**
- Include enforcement via `_SYS_PROCFS_H`.
- Includes `<sys/ucontext.h>`.
- `ELF_NGREG`/`ELF_NFPREG` mapped to `NGREG`/`NFPREG`.
- Typedefs:
  - `elf_greg_t` as `unsigned long int`.
  - `elf_gregset_t[32]` (32 general registers).
  - `elf_fpregset_t` as `union __riscv_mc_fp_state`.

**Dependencies**
- Register-count/type definitions from `ucontext` machinery.
- RISC-V machine context FP union type.

**Integration role**
Used by tooling/interfaces that interpret process register state in ELF/procfs contexts (debugging/core-dump style consumers).

**Risks**
- Type/count drift from kernel/user ABI would corrupt register interpretation.
- `unsigned long` width ties representation to ABI word size.

**Study notes**
- Very thin mapping layer: primarily aliases existing ucontext definitions.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/bits/rseq.h`

**Purpose**
Provides RISC-V restartable-sequences signature constant (`RSEQ_SIG`) for `<sys/rseq.h>`.

**Important symbols/config**
- Requires inclusion through `_SYS_RSEQ_H`.
- Includes `<bits/endian.h>`.
- On little-endian: `#define RSEQ_SIG 0xf1401073`.
- Big-endian path intentionally lacks definition (comment says unsupported).

**Dependencies**
- Endianness macros (`__BYTE_ORDER`, `__LITTLE_ENDIAN`).
- RSEQ userspace/kernel contract requiring architecture-specific abort signature.

**Integration role**
Enables libc/apps using rseq to embed/validate the expected abort-handler signature instruction encoding.

**Risks**
- Wrong signature breaks rseq abort handling correctness.
- Big-endian RISC-V currently unsupported here; accidental use there would fail or be undefined.

**Study notes**
- Selected instruction is `csrw mhartid, x0` encoding; rationale: uncommon and reliably illegal in execution context.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/bits/sigcontext.h`

**Purpose**
Defines machine-dependent signal context struct for RISC-V signal/ucontext paths.

**Important symbols/config**
- Protected by `_BITS_SIGCONTEXT_H`.
- Include gating: only via `<signal.h>` or `<sys/ucontext.h>`.
- `struct sigcontext`:
  - `gregs[32]` (`gregs[0]` is PC per comment).
  - `fpregs[66]` as `unsigned long long`, aligned to 16 bytes.

**Dependencies**
- Signal/ucontext include flow.
- Kernel/libc agreement on sigcontext memory layout.

**Integration role**
Core ABI structure for signal frame state transfer, unwinding/debugging, and context restore.

**Risks**
- Any layout/alignment mismatch is high impact (crashes/corrupt restore on signal return).
- Fixed array sizes reflect architectural assumptions; extension changes need careful ABI handling.

**Study notes**
- Explicit 16-byte alignment on FP regs indicates strict alignment expectations for FP state handling.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/riscv/bits/time64.h`

**Purpose**
Defines internal `__TIME64_T_TYPE` for RISC-V to guarantee 64-bit time representation.

**Important symbols/config**
- Must be included through `_BITS_TYPES_H` (`<sys/types.h>` path).
- If `__WORDSIZE==64`: `__TIME64_T_TYPE` aliases existing `__TIME_T_TYPE`.
- Else (32-bit): `__TIME64_T_TYPE` set to `__SQUAD_TYPE` (64-bit signed type).

**Dependencies**
- `__WORDSIZE`.
- Internal base type macros (`__TIME_T_TYPE`, `__SQUAD_TYPE`).

**Integration role**
Supports glibc’s Y2038-safe internal type plumbing and dual time-width handling across ABIs.

**Risks**
- Incorrect underlying type would break time ABI conversions and syscalls on 32-bit targets.
- Spelling/comment quality issue (`alongsize`) is harmless but indicates minor maintenance debt.

**Study notes**
- This file is internal-type glue; user-visible behavior depends on higher-level `time_t` configuration paths.

