# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/include/sys/syscall.h

Source group: `group-003098-4c1fa6a582a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/include/sys/mount.h`
- **Purpose:** Internal wrapper around `<sys/mount.h>` for Linux sysdeps; exposes libc-private mount/umount entry points.
- **Important symbols/config:** `#include_next <sys/mount.h>`, `_ISOMAC` gate, `__umount`, `__umount2`, `libc_hidden_proto(__umount2)`, `__THROW`.
- **Dependencies:** Public `umount`/`umount2` declarations and glibc internal visibility macros.
- **Integration role:** Lets glibc internals call hidden/internal variants while keeping public API surface unchanged.
- **Risks:** Internal/public prototype drift if kernel-facing signatures change; odd trailing comment `#endif /* sys/sysinfo.h */` is likely copy-paste noise (maintenance readability risk).
- **Study notes:** Compare with other syscall-wrapper headers to confirm hidden-symbol pattern consistency.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/include/sys/msg.h`
- **Purpose:** Internal SysV message queue wrapper and time64 dispatch point.
- **Important symbols/config:** `__libc_msgrcv`, `__libc_msgsnd`; `__TIMESIZE` split where `__msgctl64` aliases to `__msgctl` on 64-bit time, otherwise explicit `__msgctl64` prototype with `struct __msqid64_ds`.
- **Dependencies:** `<sysvipc/sys/msg.h>`, time-size configuration, hidden proto machinery.
- **Integration role:** Centralizes msgctl time-transition ABI handling for glibc internals/callers.
- **Risks:** 32-bit time builds must keep `__msqid64_ds` layout and command handling exact; mismatch causes silent ABI bugs.
- **Study notes:** Track where `__libc_msgsnd`/`__libc_msgrcv` are defined and how cancellation/restart semantics are layered.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/include/sys/sem.h`
- **Purpose:** Internal SysV semaphore wrapper with time64-aware semaphore ops.
- **Important symbols/config:** hidden `__semtimedop`; `__TIMESIZE` aliases (`__semctl64 -> __semctl`, `__semtimedop64 -> __semtimedop`) or explicit 64-bit prototypes; includes `<struct___timespec64.h>` for 32-bit time.
- **Dependencies:** `<sysvipc/sys/sem.h>`, `struct sembuf`, `struct __timespec64`, hidden visibility macros.
- **Integration role:** Provides uniform internal API for semaphore control/timed operations across 32/64-bit time ABIs.
- **Risks:** Variadic `__semctl64` is error-prone; wrong `timespec` conversion can break timeout behavior.
- **Study notes:** Validate call paths that convert user `timespec` to `__timespec64` before syscall.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/include/sys/shm.h`
- **Purpose:** Internal SysV shared-memory wrapper for `shmctl` with time64 split.
- **Important symbols/config:** `__TIMESIZE` alias (`__shmctl64 -> __shmctl`) on 64-bit time; explicit `__shmctl64` with `struct __shmid64_ds` otherwise; `_ISOMAC` guard.
- **Dependencies:** `<sysvipc/sys/shm.h>`, hidden proto support.
- **Integration role:** Keeps shm control code time-safe while preserving single internal naming convention.
- **Risks:** Struct layout mismatches on 32-bit time targets can corrupt control data exchange.
- **Study notes:** Inspect corresponding implementation for compatibility handling of IPC_STAT/IPC_SET variants.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/include/sys/syscall.h`
- **Purpose:** Linux wrapper deciding which syscall-number header to use for internal vs ISO/public builds.
- **Important symbols/config:** `_ISOMAC` branch: public path includes `sysdeps/unix/sysv/linux/sys/syscall.h`; internal path defines `_SYSCALL_H` then includes `<arch-syscall.h>`.
- **Dependencies:** Arch-generated syscall list (`arch-syscall.h`), build-mode macro `_ISOMAC`.
- **Integration role:** Ensures glibc internals use complete built-in syscall tables instead of potentially incomplete kernel asm headers.
- **Risks:** Generated syscall list staleness or arch mismatch can misnumber syscalls.
- **Study notes:** Confirm `arch-syscall.h` generation source and update pipeline per architecture.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/include/sys/sysinfo.h`
- **Purpose:** Internal wrapper for `<sys/sysinfo.h>` exposing hidden `__sysinfo`.
- **Important symbols/config:** `#include_next <sys/sysinfo.h>`, `_ISOMAC` guard, `extern __typeof(sysinfo) __sysinfo __THROW attribute_hidden`.
- **Dependencies:** public `sysinfo` prototype/type and hidden-visibility attributes.
- **Integration role:** Allows libc internals to call non-exported symbol variant while preserving external API behavior.
- **Risks:** If `sysinfo` signature changes and wrapper is not updated, type-based aliasing may break.
- **Study notes:** Check whether `__sysinfo` is used for cancellation control or direct syscall path selection.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/include/sys/timex.h`
- **Purpose:** Most substantial internal wrapper here; provides time64-compatible `timex`/NTP interfaces and conversion helpers.
- **Important symbols/config:**
  - Hidden/internal entry points: `__adjtimex`, `__clock_adjtime64`, `___adjtimex64`, `__ntp_gettime64`, `__ntp_gettimex64`.
  - `__TIMESIZE` branch: direct aliases on 64-bit time; custom `struct __timex64` and `struct __ntptimeval64` definitions on 32-bit time.
  - Inline converters: `valid_timex_to_timex64`, `valid_timex64_to_timex`, `valid_ntptimeval_to_ntptimeval64`, `valid_ntptimeval64_to_ntptimeval`.
- **Dependencies:** `<sys/timex.h>`, `<time.h>`, `<struct___timeval64.h>`, conversion helpers (`valid_timeval*_to_*`), clock types (`clockid_t`).
- **Integration role:** Core bridge for Y2038-safe time control syscalls on platforms where user-visible `time_t`/related structs are narrower.
- **Risks:** High ABI/layout sensitivity (padding/field widths); any conversion bug impacts clock discipline accuracy and can cause subtle timekeeping faults.
- **Study notes:** Verify `struct __timex64` field order/padding against kernel ABI; review call sites for strict “known valid” precondition before conversion helpers are used.

