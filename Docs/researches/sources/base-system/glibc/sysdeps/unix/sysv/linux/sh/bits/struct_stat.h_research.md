# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/bits/struct_stat.h

Source group: `group-003181-264a087fce28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/bits/fcntl.h`
- **Purpose:** SH-architecture glibc `bits` header supplying `struct flock`/`struct flock64` layout used by `<fcntl.h>` file-locking APIs.
- **Important symbols/configuration:** `struct flock`, optional `struct flock64` under `__USE_LARGEFILE64`, field width switching via `__USE_FILE_OFFSET64`, include guard enforcement via `_FCNTL_H`.
- **Dependencies:** Internal scalar types (`__off_t`, `__off64_t`, `__pid_t`) from glibc type machinery; pulls generic Linux flag/command definitions from `<bits/fcntl-linux.h>`.
- **Integration role:** Architecture-specific ABI layer: keeps SH struct layout aligned with Linux kernel expectations while reusing generic Linux `O_*`/`F_*` constants.
- **Risks:** Any field/order/type mismatch would break `fcntl` lock syscalls ABI-compatibly; dual 32/64 offset modes can cause subtle build/runtime mismatches in mixed-LFS code.
- **Study notes:** Compare with other arch `bits/fcntl.h` to see where SH diverges only in struct ABI vs shared constant space.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/bits/procfs-id.h`
- **Purpose:** Defines SH-specific typedef widths for `pr_uid`/`pr_gid` in procfs ELF process info structures.
- **Important symbols/configuration:** `__pr_uid_t` and `__pr_gid_t` as `unsigned short int`; compile-time include restriction on `_SYS_PROCFS_H`.
- **Dependencies:** Consumed by `<sys/procfs.h>` composition path.
- **Integration role:** Locks down procfs/core-dump metadata ABI for SH when parsing `elf_prpsinfo`.
- **Risks:** 16-bit UID/GID representation can truncate modern 32-bit IDs if assumptions drift between tools and kernel formats.
- **Study notes:** Validate against kernel UAPI/core-note format docs when debugging cross-tool core parsing issues.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/bits/procfs.h`
- **Purpose:** SH procfs register-type shim for `<sys/procfs.h>`.
- **Important symbols/configuration:** No types defined directly; explicit statement that `elf_gregset_t` and `elf_fpregset_t` come from `sys/user.h`.
- **Dependencies:** `_SYS_PROCFS_H` gate; relies on `sys/user.h` for actual register set typedefs.
- **Integration role:** Prevents duplicate/conflicting register typedef ownership; delegates ABI truth to `sys/user.h`.
- **Risks:** If `sys/user.h` and procfs expectations diverge, failures appear far from this file because this file is intentionally minimal.
- **Study notes:** Trace procfs typedef resolution chain through `sys/procfs.h` + `sys/user.h` when investigating missing-type build errors.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/bits/shmlba.h`
- **Purpose:** Defines SH shared-memory attach alignment constant.
- **Important symbols/configuration:** `SHMLBA` fixed at `0x4000`; include restriction on `_SYS_SHM_H`.
- **Dependencies:** Included via `<sys/shm.h>` path.
- **Integration role:** Used by SysV SHM code paths to validate/adjust attach addresses to architecture-required low-boundary multiple.
- **Risks:** Wrong value can cause `shmat` failures or nonportable alignment assumptions in user code.
- **Study notes:** `0x4000` implies 16 KiB alignment; check against SH MMU/page constraints when analyzing SHM attach behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/bits/struct_stat.h`
- **Purpose:** Defines SH/Linux `struct stat` and optional `struct stat64` ABI layouts for `<sys/stat.h>`/`<fcntl.h>`.
- **Important symbols/configuration:** 
- `struct stat`, `struct stat64` (`__USE_LARGEFILE64`).
- Layout switching via `__USE_TIME64_REDIRECTS`, `__USE_FILE_OFFSET64`, `__USE_XOPEN2K8`.
- Timestamp representation either `struct timespec` triplet (`st_atim/st_mtim/st_ctim`) or legacy sec+nsec scalar fields.
- Feature macros `_STATBUF_ST_BLKSIZE`, `_STATBUF_ST_RDEV`, `_STATBUF_ST_NSEC`.
- **Dependencies:** `<bits/endian.h>`, `<bits/wordsize.h>`, optional `<bits/struct_stat_time64_helper.h>`, and glibc internal typedefs.
- **Integration role:** Central ABI contract between userland and kernel stat-family wrappers on SH, including LFS/time64 transition handling.
- **Risks:** Highest ABI sensitivity in this group; padding, field order, and macro mode combinations must stay exact. Time64 redirect path complexity increases risk of silent ODR/layout mismatches across translation units with inconsistent feature macros.
- **Study notes:** Build a matrix of macro combinations (`FILE_OFFSET64`, `LARGEFILE64`, `XOPEN2K8`, time64 redirects) to reason about which struct/layout is active in each build mode.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/bits/timesize.h`
- **Purpose:** Declares default ABI `time_t` width for Linux/SH glibc build.
- **Important symbols/configuration:** `__TIMESIZE 32`.
- **Dependencies:** Used by glibc time ABI selection logic.
- **Integration role:** Signals that baseline SH ABI is 32-bit `time_t`, informing redirect/compat paths for Y2038-safe interfaces.
- **Risks:** 32-bit `time_t` default carries Y2038 boundary risk if code does not use redirected/time64-safe APIs.
- **Study notes:** Read alongside `__USE_TIME64_REDIRECTS` usage sites to understand how glibc mitigates 32-bit default limits.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sh/bits/typesizes.h`
- **Purpose:** SH mapping table from abstract glibc internal base-type macros to concrete underlying C types for public `*_t` typedef generation.
- **Important symbols/configuration:** Extensive `__FOO_T_TYPE` macro set (`__DEV_T_TYPE`, `__OFF_T_TYPE`, `__TIME_T_TYPE`, etc.), ABI relation flags (`__RLIM_T_MATCHES_RLIM64_T`, `__STATFS_MATCHES_STATFS64`, `__KERNEL_OLD_TIMEVAL_MATCHES_TIMEVAL64` all `0`), and `__FD_SETSIZE 1024`.
- **Dependencies:** Requires `_BITS_TYPES_H`; consumed by `<bits/types.h>` and downstream headers (`sys/types.h`, stat, resource, time, fs APIs).
- **Integration role:** Foundational ABI definition hub: all higher-level libc/kernel interface types on SH derive from this mapping.
- **Risks:** Small macro changes cascade widely into ABI breaks, syscall wrapper mismatches, structure size drift, and cross-library incompatibilities.
- **Study notes:** Treat this as a root ABI file; when debugging SH type-size anomalies, start here before inspecting individual API headers.

