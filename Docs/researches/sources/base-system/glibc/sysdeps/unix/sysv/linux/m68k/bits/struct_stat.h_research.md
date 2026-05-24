# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/bits/struct_stat.h

Source group: `group-003105-0cf580d92292`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/bits/a.out.h`
- **Purpose:** m68k `a.out` bits header shim; enforces include discipline.
- **Important symbols/config:** Only a preprocessor error unless `__A_OUT_GNU_H__` is set by `<a.out.h>`.
- **Dependencies:** Depends on top-level `<a.out.h>` to define the internal guard macro.
- **Integration role:** Prevents direct inclusion of arch-private bits headers and keeps public API layering intact.
- **Risks:** Direct include in downstream code hard-fails at compile time.
- **Study notes:** This file is intentionally minimal; behavior is policy enforcement, not ABI definition.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/bits/fcntl.h`
- **Purpose:** m68k/Linux `fcntl` arch-specific constants and lock struct layout.
- **Important symbols/config:** `__O_DIRECTORY`, `__O_NOFOLLOW`, `__O_DIRECT`, `__O_LARGEFILE`; `struct flock`; optional `struct flock64` under `__USE_LARGEFILE64`; field width switches on `__USE_FILE_OFFSET64`.
- **Dependencies:** Requires `_FCNTL_H`; uses internal types (`__off_t`, `__off64_t`, `__pid_t`); includes generic `<bits/fcntl-linux.h>`.
- **Integration role:** Supplies ABI-correct record-lock structure and arch flag values before generic Linux `fcntl` additions.
- **Risks:** Wrong feature-test macros can change struct layout (`flock` offsets/sizes), causing syscall ABI mismatch.
- **Study notes:** Compare `flock`/`flock64` layouts when auditing 32-bit vs LFS builds.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/bits/poll.h`
- **Purpose:** Defines poll event bitmasks for Linux/m68k exposure via `<sys/poll.h>`.
- **Important symbols/config:** Core `POLLIN/POLLPRI/POLLOUT`; XOPEN-gated `POLLRDNORM/POLLRDBAND/POLLWRNORM/POLLWRBAND`; GNU-gated `POLLMSG/POLLREMOVE/POLLRDHUP`; always-returned `POLLERR/POLLHUP/POLLNVAL`.
- **Dependencies:** Requires `_SYS_POLL_H`; behavior gated by `__USE_XOPEN`, `__USE_XOPEN2K8`, `__USE_GNU`.
- **Integration role:** Provides constants used by `poll(2)` callers and wrappers.
- **Risks:** Feature-test macro differences alter visible API surface, which can affect portability and conditional code paths.
- **Study notes:** Distinguish “requestable” bits (`events`) vs implicit status bits (`revents`).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/bits/procfs-id.h`
- **Purpose:** Defines UID/GID field types used in procfs ELF process info on m68k.
- **Important symbols/config:** `__pr_uid_t`, `__pr_gid_t` as `unsigned short int`.
- **Dependencies:** Requires `_SYS_PROCFS_H`.
- **Integration role:** Ensures procfs-related structs in `<sys/procfs.h>` match expected kernel/core format widths.
- **Risks:** Type-width assumptions matter for core dump/proc parsing compatibility.
- **Study notes:** Not general UID/GID typedefs; scoped to procfs ELF metadata fields.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/bits/procfs.h`
- **Purpose:** m68k register type definitions for `<sys/procfs.h>`.
- **Important symbols/config:** `elf_greg_t` (`unsigned long`), `ELF_NGREG`, `elf_gregset_t` array, `elf_fpregset_t` as `struct user_m68kfp_struct`.
- **Dependencies:** Requires `_SYS_PROCFS_H`; relies on `struct user_regs_struct` and `struct user_m68kfp_struct` definitions from related headers.
- **Integration role:** Bridges architecture register layouts into procfs/ELF debugging interfaces.
- **Risks:** Any mismatch in assumed register struct definitions breaks debugger/corefile interpretation.
- **Study notes:** `ELF_NGREG` is computed, so underlying `user_regs_struct` changes propagate automatically.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/bits/sockaddr.h`
- **Purpose:** Common socket-address type pieces for Linux/m68k.
- **Important symbols/config:** `sa_family_t` (`unsigned short`), `__SOCKADDR_COMMON(sa_prefix)`, `__SOCKADDR_COMMON_SIZE`, `_SS_SIZE` (`126`).
- **Dependencies:** Internal guard `_BITS_SOCKADDR_H`; consumed by `<sys/socket.h>` family structs.
- **Integration role:** Standardizes leading `sa_family` member and storage sizing conventions across sockaddr variants.
- **Risks:** ABI-sensitive constants/macros; incorrect size assumptions can corrupt address struct handling.
- **Study notes:** `_SS_SIZE` contributes to `sockaddr_storage` layout; verify together with alignment rules in higher-level headers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/bits/struct_stat.h`
- **Purpose:** Defines m68k `struct stat`/`stat64` layouts with feature-macro-dependent ABI variants.
- **Important symbols/config:** Include gating on `_SYS_STAT_H` or `_FCNTL_H`; `struct stat`; optional `struct stat64` under `__USE_LARGEFILE64`; conditional bodies for `__USE_TIME64_REDIRECTS`, `__USE_FILE_OFFSET64`, `__USE_XOPEN2K8`; capability macros `_STATBUF_ST_BLKSIZE`, `_STATBUF_ST_RDEV`, `_STATBUF_ST_NSEC`.
- **Dependencies:** Internal scalar types (`__dev_t`, `__ino_t`, `__off_t`, etc.), `struct timespec`, and helper include `<bits/struct_stat_time64_helper.h>`.
- **Integration role:** Core filesystem metadata ABI contract for `stat` family calls on m68k.
- **Risks:** High ABI fragility: macro combinations alter field presence/order/width; mixing objects with different feature-test settings can cause silent data misinterpretation.
- **Study notes:** Key axis is 32-bit default time/off_t with opt-in redirects and large-file modes; audit call sites that assume specific `st_ino`, timestamp, or size field widths.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/bits/timesize.h`
- **Purpose:** Declares default ABI `time_t` bit width for Linux/m68k build.
- **Important symbols/config:** `__TIMESIZE 32`.
- **Dependencies:** None in-file; consumed by time-related headers and redirect logic.
- **Integration role:** Drives time32/time64 compatibility paths in glibc headers for this architecture.
- **Risks:** 32-bit default implies Y2038-sensitive interfaces unless redirected/modernized paths are used.
- **Study notes:** Interpret with `__USE_TIME64_REDIRECTS` behavior in other headers (e.g., `struct stat`).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/m68k/bits/typesizes.h`
- **Purpose:** Maps libc internal fundamental typedef macros (`*_T_TYPE`) to concrete base integer/pointer types for m68k.
- **Important symbols/config:** Extensive `__XXX_T_TYPE` mappings (e.g., `__TIME_T_TYPE`, `__OFF_T_TYPE`, `__INO64_T_TYPE`); compatibility flags `__RLIM_T_MATCHES_RLIM64_T`, `__STATFS_MATCHES_STATFS64`, `__KERNEL_OLD_TIMEVAL_MATCHES_TIMEVAL64` all `0`; `__FD_SETSIZE 1024`.
- **Dependencies:** Requires `_BITS_TYPES_H`; relies on primitive macros like `__SLONGWORD_TYPE`, `__UQUAD_TYPE`.
- **Integration role:** Central ABI sizing source used by `<bits/types.h>` and then by most libc/public headers.
- **Risks:** Any change is cross-cutting ABI break potential; especially impactful for syscall wrappers, struct layouts, and FFI boundaries.
- **Study notes:** This file is a key reference for architecture data-model auditing (32-bit long/pointer environment and explicit 64-bit companion types).

