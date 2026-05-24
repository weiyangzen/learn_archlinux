# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/ttydefaults.h

Source group: `group-003200-f04b52f1bb00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/acct.h`
- **Purpose:** User-space API for Linux process accounting (`acct(2)`) and accounting record layouts.
- **Important symbols/config:** `ACCT_COMM`, `comp_t`, `struct acct`, `struct acct_v3`, flags `AFORK/ASU/ACORE/AXSIG/AGROUP`, `ACCT_BYTEORDER`, `AHZ`, `acct()`.
- **Dependencies:** `sys/types.h`, `stdint.h`, endianness/time type headers.
- **Integration role:** Lets tools parse kernel accounting files with glibc-defined ABI-compatible structs.
- **Risks:** `comp_t` is compact/encoded (not linear); `acct` vs `acct_v3` format mismatch can corrupt parsing.
- **Study notes:** Track kernel `linux/kernel/acct.c` encoding and versioned record selection logic.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/epoll.h`
- **Purpose:** Public epoll interface and constants for scalable FD event multiplexing.
- **Important symbols/config:** `EPOLL*` event bits, `EPOLL_CTL_*`, `epoll_data_t`, packed `struct epoll_event`, `epoll_params` + `EPIOCS/CGPARAMS`, `epoll_create*`, `epoll_ctl`, `epoll_wait`, `epoll_pwait`, `epoll_pwait2`.
- **Dependencies:** `bits/epoll.h`, `sigset_t`, `timespec`, ioctl macros.
- **Integration role:** Core async I/O primitive used by event loops/runtimes.
- **Risks:** Edge-triggered/oneshot misuse can starve events; time64 redirect paths change symbol binding on 32-bit ABIs.
- **Study notes:** Verify architecture-specific `__EPOLL_PACKED`/layout and cancellation-point behavior in wait APIs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/eventfd.h`
- **Purpose:** Event counter FD API for kernel/userspace signaling.
- **Important symbols/config:** `eventfd_t` (`uint64_t`), `eventfd()`, helper wrappers `eventfd_read()`/`eventfd_write()`, flags from `bits/eventfd.h`.
- **Dependencies:** `stdint.h`, platform flag header.
- **Integration role:** Common for lock-free wakeups and epoll-integrated notifications.
- **Risks:** Counter semantics (blocking/overflow) are subtle; callers must use 8-byte reads/writes.
- **Study notes:** Review `EFD_SEMAPHORE`, nonblocking behavior, and pairing with epoll.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/fanotify.h`
- **Purpose:** Wrapper for fanotify initialization and mark management.
- **Important symbols/config:** `fanotify_init()`, `fanotify_mark()`; kernel flags/types come from `<linux/fanotify.h>`.
- **Dependencies:** `stdint.h`, Linux UAPI header.
- **Integration role:** Filesystem event/permission monitoring API surface in glibc.
- **Risks:** Heavy reliance on kernel header version; permission events require careful privilege handling.
- **Study notes:** Track FAN_* flag evolution in kernel UAPI for compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/fsuid.h`
- **Purpose:** File-system UID/GID override controls for permission checks.
- **Important symbols/config:** `setfsuid(__uid_t)`, `setfsgid(__gid_t)`.
- **Dependencies:** `features.h`, `sys/types.h`.
- **Integration role:** Used by privileged daemons to alter FS access identity without fully switching credentials.
- **Risks:** Easy to misunderstand vs real/effective UID/GID; security-sensitive.
- **Study notes:** Confirm return-value semantics and interaction with capabilities.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/inotify.h`
- **Purpose:** Inotify watch/event API definitions.
- **Important symbols/config:** `struct inotify_event`, `IN_*` masks, `IN_ALL_EVENTS`, `inotify_init/init1/add_watch/rm_watch`.
- **Dependencies:** `stdint.h`, `bits/inotify.h`.
- **Integration role:** FS change notifications for desktop tooling, sync daemons, rebuild watchers.
- **Risks:** Queue overflow (`IN_Q_OVERFLOW`), racey rename handling without cookies, duplicate macro definitions (`IN_CLOSE`, `IN_MOVE`) can confuse readers.
- **Study notes:** Focus on robust event-loop parsing for variable-length `name`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/kd.h`
- **Purpose:** Exposes Linux keyboard/display ioctl constants.
- **Important symbols/config:** Includes `<linux/kd.h>` with temporary `_LINUX_TYPES_H` guard manipulation.
- **Dependencies:** Linux UAPI `kd.h`.
- **Integration role:** Compatibility bridge preventing problematic `linux/types.h` inclusion interactions.
- **Risks:** Header-order fragility due to guard macro trick.
- **Study notes:** Check whether current kernel headers still require this workaround.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/klog.h`
- **Purpose:** Declares `klogctl()` wrapper for kernel `syslog` syscall.
- **Important symbols/config:** `klogctl(int type, char *bufp, int len)`.
- **Dependencies:** `features.h`.
- **Integration role:** Access kernel log ring buffer/control from user-space tools.
- **Risks:** Name intentionally differs from user-space `syslog`; privilege restrictions apply.
- **Study notes:** Map `type` values to kernel `SYSLOG_ACTION_*` constants in related headers/docs.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/mount.h`
- **Purpose:** Large mount/umount + modern mount API header and related flags/ioctls.
- **Important symbols/config:** Legacy `MS_*`, remount mask, magic flags, block ioctls `BLK*`, `MNT_*`; new mount API pieces (`fsopen`, `fsconfig`, `fsmount`, `move_mount`, `open_tree`, `fspick`, `mount_setattr`, `struct mount_attr`, `MOUNT_ATTR_*`, `OPEN_TREE_*`, `FSCONFIG_*`).
- **Dependencies:** `features.h`, `sys/ioctl.h`, optional `<linux/mount.h>`, `bits/cloexec.h`.
- **Integration role:** Central VFS control contract for libc callers across old and new mount APIs.
- **Risks:** Very broad compatibility surface; mixed legacy/new interfaces increase misuse risk.
- **Study notes:** Separate “classic mount(2)” vs “file-descriptor-based mount API” when documenting.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/pci.h`
- **Purpose:** Pass-through include for PCI constants.
- **Important symbols/config:** Solely includes `<linux/pci.h>`.
- **Dependencies:** Linux PCI UAPI.
- **Integration role:** Lets user programs consume kernel PCI definitions via `sys/`.
- **Risks:** Tight coupling to kernel header availability/version.
- **Study notes:** No glibc-specific logic here.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/personality.h`
- **Purpose:** Personality/ABI emulation flags and `personality(2)` declaration.
- **Important symbols/config:** bug-emulation flags (`UNAME26`, `ADDR_NO_RANDOMIZE`, etc.), persona values (`PER_*`), `PER_MASK`, `personality()`.
- **Dependencies:** `features.h`.
- **Integration role:** ABI mode toggling for compatibility runtimes and niche tooling.
- **Risks:** Many values are legacy; behavior depends on architecture/kernel support.
- **Study notes:** Distinguish low-byte persona type vs high-byte behavior flags.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/pidfd.h`
- **Purpose:** API and constants for process file descriptors (pidfd) and related ioctls.
- **Important symbols/config:** `PIDFD_NONBLOCK`, `PIDFD_THREAD`, signaling flags, namespace ioctls, sentinel self constants, `struct pidfd_info` + `PIDFD_GET_INFO`, functions `pidfd_open/getfd/send_signal/getpid`.
- **Dependencies:** `fcntl.h`, `siginfo_t`, `sys/ioctl.h`.
- **Integration role:** Race-resistant process management primitive (PID reuse-safe).
- **Risks:** Header guard appears incomplete (`#ifndef _PIDFD_H` without immediate define), so multiple-inclusion protection may be unreliable in this snapshot.
- **Study notes:** Verify kernel support matrix for each ioctl and `pidfd_getpid`.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/prctl.h`
- **Purpose:** `prctl(2)` declaration and supplemental MTE constants.
- **Important symbols/config:** includes `<linux/prctl.h>`, defines `PR_MTE_*` fallback macros, variadic `prctl`.
- **Dependencies:** `features.h`, Linux prctl UAPI.
- **Integration role:** Process/thread control entry point for many kernel features.
- **Risks:** Time64 redirect block contains suspicious text (`__option,d ...`) and `#define ioctl __prctl_time64`, likely a broken/typo snapshot and high-risk for consumers.
- **Study notes:** Cross-check against upstream glibc header before relying on this copy.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/procfs.h`
- **Purpose:** Core-dump note structures and proc_service/libthread_db compatibility types.
- **Important symbols/config:** `elf_siginfo`, `elf_prstatus`, `elf_prpsinfo`, `ELF_PRARGSZ`, typedefs `psaddr_t`, `prgregset_t`, `prfpregset_t`, `lwpid_t`.
- **Dependencies:** `sys/user.h`, architecture `bits/procfs*.h`.
- **Integration role:** Primarily debugger-facing ABI (explicitly warns “for GDB”).
- **Risks:** Highly arch-dependent; misuse outside debugger/core tooling is discouraged.
- **Study notes:** Understand split between generic structs and arch-provided register set types.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/ptrace.h`
- **Purpose:** Ptrace request enum and aliases for debugger control APIs.
- **Important symbols/config:** `enum __ptrace_request` with classic and modern requests (`PTRACE_SEIZE`, `PTRACE_GET_SYSCALL_INFO`, etc.), `PT_*` aliases, include `bits/ptrace-shared.h`.
- **Dependencies:** `features.h`, `bits/types.h`, shared ptrace bits header.
- **Integration role:** Base constants used by tracing/debugging/sandbox tools.
- **Risks:** Request availability varies by kernel; many operations security-policy constrained.
- **Study notes:** Keep syscall-level semantics separate from architecture-specific register layouts.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/quota.h`
- **Purpose:** User-space quota structures/helpers plus `quotactl`.
- **Important symbols/config:** conversion macros (`dbtob`, `btodb`, `fs_to_dq_blocks`), grace constants, `struct dqblk`, `struct dqinfo`, shorthand field macros, `dqoff`, `quotactl()`.
- **Dependencies:** `sys/types.h`, `<linux/quota.h>`.
- **Integration role:** Bridges historical BSD-ish quota APIs to Linux quota control syscall.
- **Risks:** Legacy naming and macro indirection can hide actual struct fields/types.
- **Study notes:** Confirm command encoding and struct versions expected by kernel quota subsystem.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/raw.h`
- **Purpose:** Raw block-device binding ioctl definitions.
- **Important symbols/config:** `RAW_MAJOR`, `RAW_SETBIND`, `RAW_GETBIND`, `struct raw_config_request`.
- **Dependencies:** `stdint.h`, `sys/ioctl.h`.
- **Integration role:** Legacy raw device configuration interface exposure.
- **Risks:** Raw device interface is niche/legacy; may be absent/deprecated on modern setups.
- **Study notes:** Validate runtime support before use.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/reboot.h`
- **Purpose:** Reboot/halt command constants and `reboot()` prototype.
- **Important symbols/config:** `RB_AUTOBOOT`, `RB_HALT_SYSTEM`, `RB_ENABLE_CAD`, `RB_DISABLE_CAD`, `RB_POWER_OFF`, `RB_SW_SUSPEND`, `RB_KEXEC`, `reboot(int)`.
- **Dependencies:** `features.h`.
- **Integration role:** System lifecycle control from privileged user-space.
- **Risks:** High-impact privileged syscall; wrong constant can trigger unintended shutdown/reboot behavior.
- **Study notes:** Match constants to kernel `LINUX_REBOOT_CMD_*` semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/rseq.h`
- **Purpose:** Restartable sequences (rseq) user ABI exposure and glibc registration metadata.
- **Important symbols/config:** includes arch `bits/rseq.h`; conditional kernel-header reuse vs fallback copy of `struct rseq`/`struct rseq_cs`; exported `__rseq_offset`, `__rseq_size`, `__rseq_flags`.
- **Dependencies:** optional `<linux/rseq.h>`, feature detection macros, stdint/stddef.
- **Integration role:** Enables per-CPU fast paths in user-space libraries/runtimes.
- **Risks:** Extremely layout-sensitive; ABI mismatch across kernel headers can break correctness.
- **Study notes:** Verify alignment/field offsets and when fallback definitions are selected.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/signalfd.h`
- **Purpose:** Signal delivery via file descriptor interface.
- **Important symbols/config:** `struct signalfd_siginfo`, `signalfd(int fd, const sigset_t *mask, int flags)`, platform flags via `bits/signalfd.h`.
- **Dependencies:** `sigset_t`, `stdint.h`.
- **Integration role:** Integrates signal handling into poll/epoll loops.
- **Risks:** Requires correct signal mask management to avoid dual delivery paths.
- **Study notes:** Treat `signalfd_siginfo` layout as ABI-fixed binary payload.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/soundcard.h`
- **Purpose:** Thin compatibility include for OSS soundcard API.
- **Important symbols/config:** only `#include <linux/soundcard.h>`.
- **Dependencies:** Linux OSS UAPI.
- **Integration role:** Legacy audio ioctl/API exposure.
- **Risks:** OSS is legacy compared with ALSA/Pulse/PipeWire stacks.
- **Study notes:** No glibc-owned symbols here.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/swap.h`
- **Purpose:** Swap management flags and syscall declarations.
- **Important symbols/config:** `SWAP_FLAG_*` priority/discard bits, `swapon()`, `swapoff()`.
- **Dependencies:** `features.h`.
- **Integration role:** User-space VM swap control entry points.
- **Risks:** Privileged operations with system-wide memory impact.
- **Study notes:** Understand priority encoding (`PRIO_SHIFT/MASK`) before composing flags.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/syscall.h`
- **Purpose:** System call number exposure (`__NR_*`) and compatibility `SYS_*` aliases.
- **Important symbols/config:** includes `<asm/unistd.h>` and `<bits/syscall.h>`.
- **Dependencies:** architecture kernel syscall-number header.
- **Integration role:** Foundation for low-level `syscall()` direct invocations.
- **Risks:** Arch-specific and kernel-version-specific numbering; portability pitfalls.
- **Study notes:** Prefer libc wrappers where available; use `SYS_*` only when necessary.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/sysinfo.h`
- **Purpose:** System statistics and CPU/page-count helper API.
- **Important symbols/config:** `sysinfo(struct sysinfo*)`, `get_nprocs_conf`, `get_nprocs`, `get_phys_pages`, `get_avphys_pages`.
- **Dependencies:** `<linux/kernel.h>` for `struct sysinfo`.
- **Integration role:** Lightweight host-capacity/uptime/memory introspection.
- **Risks:** Values are snapshots and can change immediately; container/cgroup context may differ from host expectations.
- **Study notes:** Distinguish configured vs currently available processor counts.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/timerfd.h`
- **Purpose:** Timer file-descriptor API and flags.
- **Important symbols/config:** `TFD_TIMER_ABSTIME`, `TFD_TIMER_CANCEL_ON_SET`, `timerfd_create/settime/gettime`, time64 redirect logic.
- **Dependencies:** `time.h`, `struct itimerspec`, `bits/timerfd.h`.
- **Integration role:** Event-loop-friendly timers without signal handlers.
- **Risks:** Absolute vs relative timing confusion; time64 redirects affect ABI on 32-bit.
- **Study notes:** Pair with `read(8 bytes)` expiration-count semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/timex.h`
- **Purpose:** NTP/clock discipline API (`adjtimex` family) and status definitions.
- **Important symbols/config:** `NTP_API`, `struct ntptimeval`, `TIME_*` states, `MAXTC`, `adjtimex`, `ntp_gettime/ntp_gettimex`, `ntp_adjtime`, time64 redirects.
- **Dependencies:** `sys/time.h`, `bits/timex.h`.
- **Integration role:** Precise kernel time synchronization and monitoring controls.
- **Risks:** Privileged/accuracy-sensitive interface; wrong tuning can destabilize clock discipline.
- **Study notes:** Track 32/64-bit redirect symbol mapping in builds.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/ttydefaults.h`
- **Purpose:** BSD-derived default terminal modes/control characters.
- **Important symbols/config:** `TTYDEF_IFLAG/OFLAG/LFLAG/CFLAG/SPEED`, `CTRL(x)`, default control-char macros, optional `TTYDEFCHARS` array block.
- **Dependencies:** Assumes termios symbols (`BRKINT`, `ECHO`, `cc_t`, `NCCS`, etc.) are visible from includer context.
- **Integration role:** Shared defaults for tty initialization behavior.
- **Risks:** Optional global definition block (`ttydefchars`) can introduce definitions depending on inclusion macro usage.
- **Study notes:** Inclusion order matters if `TTYDEFCHARS` is defined.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/user.h`
- **Purpose:** Placeholder/error stub for unsupported machine-specific `sys/user.h`.
- **Important symbols/config:** `#error "This file is machine-dependent and not provided for this machine."`
- **Dependencies:** None.
- **Integration role:** Explicitly blocks generic inclusion when no arch implementation exists.
- **Risks:** Any consumer expecting `sys/user.h` here will fail at compile time.
- **Study notes:** Must use architecture-specific variant from the proper sysdeps path.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/sys/vt.h`
- **Purpose:** Thin include wrapper for virtual terminal constants/ioctls.
- **Important symbols/config:** only `#include <linux/vt.h>`.
- **Dependencies:** Linux VT UAPI header.
- **Integration role:** Console/VT control interface exposure through `sys/`.
- **Risks:** Kernel-header coupling and tty/console privilege requirements.
- **Study notes:** No glibc-added declarations; behavior defined by Linux UAPI.

