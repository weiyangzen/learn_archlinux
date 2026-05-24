# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/bits/struct_stat.h

Source group: `group-003081-2ff3c831084f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/bits/fcntl.h`
- **Purpose:** ARM/Linux `fcntl` ABI details: open flag bits and `struct flock` layout.
- **Important symbols/config:** `__O_DIRECTORY`, `__O_NOFOLLOW`, `__O_DIRECT`, `__O_LARGEFILE`; `struct flock` switches `l_start/l_len` between `__off_t` and `__off64_t` via `__USE_FILE_OFFSET64`; optional `struct flock64` under `__USE_LARGEFILE64`.
- **Dependencies:** Must be included via `<fcntl.h>` (`_FCNTL_H` guard). Pulls shared Linux definitions from `<bits/fcntl-linux.h>`. Uses libc internal scalar types (`__off_t`, `__pid_t`).
- **Integration role:** Ensures userspace lock/open structs and flag values match kernel ABI for ARM.
- **Risks:** Any mismatch in field sizes/ordering breaks `fcntl(F_SETLK*)` behavior. Feature-test macro combinations can change struct ABI seen by callers.
- **Study notes:** Track how `__USE_FILE_OFFSET64` and `__USE_LARGEFILE64` interact across 32-bit ARM builds.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/bits/hwcap.h`
- **Purpose:** Defines ARM `AT_HWCAP`/`AT_HWCAP2` bit masks used with auxv capability probing.
- **Important symbols/config:** `HWCAP_ARM_*` (e.g., `NEON`, `VFPv4`, `LPAE`) and `HWCAP2_*` (`AES`, `SHA2`, `CRC32`, etc.); comment requires kernel `<asm/hwcap.h>` parity.
- **Dependencies:** Include path constrained to `<sys/auxv.h>` or internal ARM sysdep header (`_SYS_AUXV_H`/`_LINUX_ARM_SYSDEP_H`).
- **Integration role:** Runtime CPU-feature detection gate for optimized code paths/ifunc dispatch.
- **Risks:** Stale or incorrect bit assignments cause wrong feature detection and possible illegal-instruction faults.
- **Study notes:** Verify against kernel ARM hwcap headers when rebasing glibc/kernel.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/bits/procfs-id.h`
- **Purpose:** Defines procfs ID field types for ARM ELF process info structures.
- **Important symbols/config:** `__pr_uid_t` and `__pr_gid_t` are `unsigned short int`.
- **Dependencies:** Must come through `<sys/procfs.h>` (`_SYS_PROCFS_H` guard).
- **Integration role:** Keeps core-dump/procfs struct layouts compatible with expected ARM ABI.
- **Risks:** Type-width drift would corrupt binary compatibility for tooling reading `elf_prpsinfo`.
- **Study notes:** Small but ABI-critical; check consistency with kernel/userland procfs consumers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/bits/procfs.h`
- **Purpose:** ARM register-set typedefs for `<sys/procfs.h>`.
- **Important symbols/config:** `elf_greg_t` (`unsigned long`), `ELF_NGREG` derived from `struct user_regs`, `elf_gregset_t` as array, `elf_fpregset_t` as `struct user_fpregs`.
- **Dependencies:** Requires `<sys/procfs.h>` include path; depends on `struct user_regs`/`user_fpregs` availability from Linux user headers.
- **Integration role:** Supplies debugger/corefile interfaces with architecture-correct register container types.
- **Risks:** If `struct user_regs` changes unexpectedly, `ELF_NGREG` and downstream tooling assumptions can break.
- **Study notes:** Array typedef choice is intentional for historical procfs semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/bits/rseq.h`
- **Purpose:** ARM definition of `RSEQ_SIG` for restartable sequences abort-site validation.
- **Important symbols/config:** `RSEQ_SIG` is endianness-dependent: `0xe7f5def3` (default) vs `0xf3def5e7` (`__ARMEB__`).
- **Dependencies:** Must be included via `<sys/rseq.h>` (`_SYS_RSEQ_H` guard).
- **Integration role:** Used by userspace/kernel rseq machinery to recognize valid abort-handler signatures.
- **Risks:** Wrong signature/endianness can break rseq safety guarantees or cause control-flow issues on abort.
- **Study notes:** Comments document BE8 vs BE32 nuance; this is a subtle ABI/security-sensitive constant.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/bits/shmlba.h`
- **Purpose:** Defines ARM shared-memory low-boundary alignment (`SHMLBA`).
- **Important symbols/config:** `SHMLBA` = `(__getpagesize() << 2)`; declares `__getpagesize()` as `const` function.
- **Dependencies:** Must be included via `<sys/shm.h>` (`_SYS_SHM_H` guard); uses `__BEGIN_DECLS/__END_DECLS`.
- **Integration role:** Guides `shmat` alignment constraints for SysV SHM mappings on ARM.
- **Risks:** Runtime page-size dependency means alignment assumptions must not be hardcoded elsewhere.
- **Study notes:** ARM uses 4×page-size alignment here, not just page size.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/bits/struct_stat.h`
- **Purpose:** ARM/Linux definition of `struct stat` and optional `struct stat64`.
- **Important symbols/config:** Heavy feature-macro branching: `__USE_TIME64_REDIRECTS`, `__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`, `__USE_XOPEN2K8`; exposes nanosecond times (`st_atim/st_mtim/st_ctim`) and compatibility macros (`st_atime` etc.); exports `_STATBUF_ST_*` capability macros.
- **Dependencies:** Include via `<sys/stat.h>` or `<fcntl.h>`; includes `<bits/endian.h>`, `<bits/wordsize.h>`, and possibly `<bits/struct_stat_time64_helper.h>`.
- **Integration role:** Core filesystem metadata ABI surface; layout must match kernel/stat syscalls and libc redirect strategy.
- **Risks:** This is high ABI fragility territory: field order/size differences across macro modes can cause silent binary or source incompatibilities; time64 transitions are especially sensitive.
- **Study notes:** Map each macro combination to actual struct layout when debugging cross-build issues.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/bits/timesize.h`
- **Purpose:** Declares default ABI `time_t` width for Linux ARM build.
- **Important symbols/config:** `__TIMESIZE 32`.
- **Dependencies:** Consumed by libc time ABI selection logic.
- **Integration role:** Baseline for deciding when time64 redirects/dual interfaces are needed on 32-bit ARM.
- **Risks:** 32-bit default implies Y2038 pressure unless redirected APIs are used.
- **Study notes:** Read alongside `__USE_TIME64_REDIRECTS` behavior in related headers (`struct_stat` etc.).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/arm/bits/typesizes.h`
- **Purpose:** ARM mapping of internal fundamental typedef macros (`__*_T_TYPE`) used by `<bits/types.h>`.
- **Important symbols/config:** Defines underlying widths/signedness for core types (`__TIME_T_TYPE`, `__OFF_T_TYPE`, `__INO_T_TYPE`, syscall long types, etc.); compatibility flags like `__RLIM_T_MATCHES_RLIM64_T 0`, `__STATFS_MATCHES_STATFS64 0`, and `__KERNEL_OLD_TIMEVAL_MATCHES_TIMEVAL64 0`; `__FD_SETSIZE 1024`.
- **Dependencies:** Must be included through `<sys/types.h>` (`_BITS_TYPES_H` guard); relies on primitive macros like `__U32_TYPE`, `__SLONGWORD_TYPE`.
- **Integration role:** Central type contract feeding nearly all libc/public ABI structs and function signatures.
- **Risks:** Any change ripples across ABI and syscall wrappers; mismatch with kernel expectations can produce truncation/sign bugs.
- **Study notes:** Treat as architecture ABI source of truth for type widths; cross-check with `wordsize` and largefile/time64 policy.

