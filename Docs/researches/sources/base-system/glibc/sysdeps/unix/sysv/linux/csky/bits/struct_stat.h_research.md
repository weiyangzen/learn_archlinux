# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/bits/struct_stat.h

Source group: `group-003088-5baf4794506e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/bits/procfs.h`

- **Purpose**: C-SKY architecture-specific register type/layout definitions used by `<sys/procfs.h>` for proc/core-dump interfaces.
- **Important symbols/config**:
  - Include guard enforcement: errors if included directly instead of `<sys/procfs.h>`.
  - `elf_greg_t`, `elf_fpreg_t` as `unsigned long`.
  - `ELF_NGREG` computed from `struct pt_regs` minus 2 slots.
  - `elf_gregset_t[ELF_NGREG]`, `ELF_NFPREG`, `elf_fpregset_t[ELF_NFPREG]`.
  - Comment documents fixed `elf_prstatus` sizing expectations in GDB/BFD (`elf32-csky.c`), with ABI v1/v2 size notes.
- **Dependencies**: `<asm/ptrace.h>` for `struct pt_regs` and `struct user_fp`.
- **Integration role**: Defines ABI-facing register-set sizes/types consumed by tooling and core dump parsing.
- **Risks**:
  - Tight coupling to kernel struct layouts and debugger expectations; drift can break core dump interoperability.
  - `ELF_NGREG` “minus 2” is architecture-policy-sensitive and easy to regress.
- **Study notes**: Cross-check with kernel C-SKY ptrace definitions and GDB/BFD C-SKY ELF handling when changing register structures.

---

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/bits/shmlba.h`

- **Purpose**: Defines `SHMLBA` (shared-memory low boundary multiple) for C-SKY SysV SHM users.
- **Important symbols/config**:
  - Direct-include guard: must come via `<sys/shm.h>`.
  - `SHMLBA` = `(__getpagesize() << 2)` (4x page size).
  - Declares `__getpagesize()` as const/throwing attributes.
- **Dependencies**: glibc declaration macros (`__BEGIN_DECLS`, `__END_DECLS`, `__THROW`) and runtime page-size query.
- **Integration role**: Used by SysV shared memory attach/alignment rules in user space.
- **Risks**:
  - Runtime expression (function call) rather than compile-time constant can affect assumptions in low-level code.
  - If kernel/arch alignment expectations differ, SHM attach behavior can degrade or fail.
- **Study notes**: Validate against C-SKY kernel SHM alignment requirements and generic Linux SHMLBA conventions.

---

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/bits/statfs.h`

- **Purpose**: C-SKY definition of `struct statfs` and `struct statfs64` with ABI-correct field alignment.
- **Important symbols/config**:
  - Internal `__field64(...)` macro chooses representation based on:
    - `__USE_FILE_OFFSET64`
    - endianness (`__BYTE_ORDER`)
  - `struct statfs` uses mixed-width fields with padding/alignment logic for 64-bit counters.
  - Optional `struct statfs64` under `__USE_LARGEFILE64`.
  - Feature markers: `_STATFS_F_NAMELEN`, `_STATFS_F_FRSIZE`, `_STATFS_F_FLAGS`.
- **Dependencies**: `<bits/endian.h>`, `<bits/types.h>`, `<bits/wordsize.h>`.
- **Integration role**: Stable libc/kernel filesystem-stat ABI surface for both default and large-file modes.
- **Risks**:
  - Padding/alignment mistakes are ABI breaks (silent data corruption in callers).
  - Endianness-specific layouts must stay synchronized with syscall ABI expectations.
- **Study notes**: Verify offsets/sizes across LE/BE and FILE_OFFSET64 combinations when modifying `__field64` logic.

---

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/bits/struct_stat.h`

- **Purpose**: C-SKY `struct stat`/`stat64` definitions with support for LFS and time64 redirection paths.
- **Important symbols/config**:
  - Direct-include guard requires `<sys/stat.h>` or `<fcntl.h>`.
  - `__field64(...)` macro selects native/padded/64-bit field form based on:
    - `__USE_FILE_OFFSET64`
    - `__WORDSIZE`
    - `__INO_T_MATCHES_INO64_T`, `__OFF_T_MATCHES_OFF64_T`
    - endianness
  - `struct stat`:
    - Time64 redirect path includes `<bits/struct_stat_time64_helper.h>`.
    - Non-redirect path defines device/inode/size/block/time fields with ABI padding.
    - `__USE_XOPEN2K8` controls `timespec` vs legacy sec+nsec split.
  - `struct stat64` under `__USE_LARGEFILE64`, similarly split for time64 and XOPEN modes.
  - Capability macros: `_STATBUF_ST_BLKSIZE`, `_STATBUF_ST_RDEV`, `_STATBUF_ST_NSEC`.
- **Dependencies**: `<bits/endian.h>`, `<bits/wordsize.h>`, and helper header for time64 redirects.
- **Integration role**: Core file-metadata ABI contract for libc interfaces (`stat`, `fstat`, etc.) across transitional ABI modes.
- **Risks**:
  - High ABI fragility: small padding/order changes break binary compatibility.
  - Compile-time consistency check (`ino_t` vs `off_t` matching rule) indicates strict type-coupling assumptions.
  - Dual-path time representation increases maintenance complexity.
- **Study notes**: Treat as ABI-critical; compare with kernel `stat` ABI and glibc generic time64 migration strategy before edits.

---

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/csky/bits/timesize.h`

- **Purpose**: Declares default ABI `time_t` width for Linux/C-SKY at glibc build time.
- **Important symbols/config**:
  - `#define __TIMESIZE 32`.
- **Dependencies**: None in-file; consumed by other glibc time-ABI selection logic.
- **Integration role**: Central compile-time knob indicating default 32-bit `time_t` ABI on this target.
- **Risks**:
  - Directly tied to Y2038 behavior and compatibility paths; mismatch with surrounding time64 redirects can cause ABI/runtime issues.
- **Study notes**: Read alongside C-SKY time64 redirect headers and syscall wrapper selection to understand transition behavior.

