# Research: sources/base-system/util-linux/sys-utils/setpriv-landlock.c

Source group: `group-009294-564e1a93218d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/sys-utils/mount.c`
- **Purpose:** Implements `mount(8)` CLI front-end over libmount: list mounts, single mount, `-a` batch mount/remount, namespace/idmap/propagation operations.
- **Important symbols/config:** `main()`, `mount_all()`, `remount_all()`, `mk_exit_code()`, `suid_drop()`, `sanitize_paths()`, `append_option()`, `usage()`; large `getopt_long` table maps almost all mount flags; `MNT_EX_*` exit codes.
- **Dependencies:** Heavy `libmount` API; util-linux helpers (`optutils`, `env`, `strutils`, `canonicalize`, `xalloc`); optional SELinux (`selinux_warning`) and systemd hint (`USE_SYSTEMD`).
- **Integration role:** Core system utility coordinating fstab/mtab parsing, helper invocation policy, privilege transitions, and compatibility messaging for scripts/admin workflows.
- **Risks/study notes:** Security-critical path handling for restricted users and SUID drop/restore behavior; option-interaction complexity (`-a`, `-t`, `--source/--target`, remount/move); error normalization via `mk_exit_code()` is central for script compatibility.

### `sources/base-system/util-linux/sys-utils/mountpoint.1.adoc`
- **Purpose:** User documentation for `mountpoint(1)` semantics and exit codes.
- **Important symbols/config:** Documents `-d`, `-q`, `--nofollow`, `-x`, `--show`; explicitly states `statmount(2)` use on Linux ≥6.8 and fallback to `/proc/self/mountinfo`.
- **Dependencies:** Refers to kernel support level and libmount debug env (`LIBMOUNT_DEBUG`).
- **Integration role:** Contract for CLI behavior and scripting (notably status `0/1/32`).
- **Risks/study notes:** `--show` availability is kernel-dependent; scripts must handle older-kernel failure mode.

### `sources/base-system/util-linux/sys-utils/mountpoint.c`
- **Purpose:** Checks whether a path/device is a mountpoint or prints device numbers.
- **Important symbols/config:** `struct mountpoint_control`; `dir_to_device_statmount()` (new path); `dir_to_device()` fallback chain; `print_devno()`; `MOUNTPOINT_EXIT_NOMNT=32`.
- **Dependencies:** libmount table/cache APIs, optional `HAVE_STATMOUNT_API`, `/proc/self/mountinfo`, `stat/lstat`.
- **Integration role:** Lightweight probe utility used in shell logic and diagnostics.
- **Risks/study notes:** Behavior differs by kernel capability (`--show` hard-fails on fallback path); bind-mount detection quality differs across fallback methods; `--nofollow` symlink handling is intentionally strict.

### `sources/base-system/util-linux/sys-utils/nsenter.1.adoc`
- **Purpose:** Manual for entering namespaces and launching commands in target contexts.
- **Important symbols/config:** Documents namespace selectors (`-m/-u/-i/-n/-p/-U/-C/-T`), `--all`, `--target PID[:inode]`, `--net-socket`, `--user-parent`, credential options, `--wd` vs `--wdns`, `--join-cgroup`.
- **Dependencies:** Kernel namespace APIs (`setns`, pidfd/nsid support), SELinux option when compiled.
- **Integration role:** Defines operator-facing behavior for container/debug workflows.
- **Risks/study notes:** Kernel-version gates (`--user-parent`, nsid syntax) and PID-namespace fork semantics are key for correct expectations.

### `sources/base-system/util-linux/sys-utils/nsenter.c`
- **Purpose:** Full `nsenter(1)` implementation: open namespace fds, setns transitions, optional chroot/cwd/env/cgroup/uid-gid handling, then exec.
- **Important symbols/config:** `namespace_files[]` ordering logic, `enable_namespace()`, `open_namespaces()`, `enter_namespaces()`, `open_parent_user_ns_fd()`, `open_target_sk_netns()`, `continue_as_child()`.
- **Dependencies:** `setns(2)`, pidfd/ioctl APIs (`PIDFD_GET_*`, `NS_GET_USERNS`, `SIOCGSKNS`), optional nsid support (`open_by_handle_at` path), SELinux integration.
- **Integration role:** Critical low-level namespace transition engine used directly by admins and automation.
- **Risks/study notes:** Two-pass user-namespace entry ordering is subtle and security-sensitive; mixed pidfd/fallback paths vary with kernel version; many fd lifetimes and mode combinations make regression testing important.

### `sources/base-system/util-linux/sys-utils/pivot_root.8.adoc`
- **Purpose:** Manual for `pivot_root(8)` wrapper around `pivot_root(2)`.
- **Important symbols/config:** Emphasizes post-pivot `chroot`/`exec` sequence and fd redirection caveats.
- **Dependencies:** Kernel syscall semantics and userland tools (`chroot`, `mount`, `umount`).
- **Integration role:** Operational guidance for initramfs/boot/container rootfs switching.
- **Risks/study notes:** Correct sequence is essential; old-root busy references (stdio/process image) can prevent unmount.

### `sources/base-system/util-linux/sys-utils/pivot_root.c`
- **Purpose:** Minimal CLI wrapper invoking `SYS_pivot_root`.
- **Important symbols/config:** Macro `pivot_root(new_root, put_old) syscall(...)`; only `-h/-V` plus strict `argc==3`.
- **Dependencies:** Raw syscall, util-linux i18n/usage helpers.
- **Integration role:** Thin utility exposing kernel primitive with standard util-linux UX.
- **Risks/study notes:** Very little validation in userspace; failures rely on kernel errno/reporting.

### `sources/base-system/util-linux/sys-utils/prlimit.1.adoc`
- **Purpose:** Documents querying/setting rlimits and optional command execution.
- **Important symbols/config:** Range syntax (`soft:hard`, `:hard`, etc.), resource flags, output formatting options, `--pid PID[:inode]`.
- **Dependencies:** `prlimit(2)` availability and smartcols output environment.
- **Integration role:** Scriptable interface for runtime resource governance.
- **Risks/study notes:** Clarifies soft<=hard constraints and kernel support baseline.

### `sources/base-system/util-linux/sys-utils/prlimit.c`
- **Purpose:** Implements rlimit read/modify + tabular output.
- **Important symbols/config:** `prlimit_desc[]` resource metadata; parsing via `get_range()/parse_prlim()`; `do_prlimit()` applies changes; smartcols column system.
- **Dependencies:** `prlimit` syscall (or fallback syscall wrapper), libsmartcols, pidfd inode parsing helpers.
- **Integration role:** Canonical util-linux tool for per-process limits with machine-parseable output options.
- **Risks/study notes:** Validation for `RLIMIT_NOFILE` vs `/proc/sys/fs/nr_open` is important; parsing supports many edge forms; mutation path removes entries from display list (intentional behavior split).

### `sources/base-system/util-linux/sys-utils/readprofile.8.adoc`
- **Purpose:** Manual for reading kernel profiling histogram from `/proc/profile`.
- **Important symbols/config:** Options for mapfile/profile file, reset/multiplier, bins/counters/verbose output.
- **Dependencies:** Requires kernel profiling support and appropriate `System.map`.
- **Integration role:** Legacy diagnostic/performance analysis utility.
- **Risks/study notes:** Obsolete in many environments; output validity strongly depends on matching kernel/mapfile.

### `sources/base-system/util-linux/sys-utils/readprofile.c`
- **Purpose:** Reads binary profile buffer, correlates with `System.map`, prints per-symbol load.
- **Important symbols/config:** `myopen()` supports `.gz` map via `zcat`; byte-order heuristic (`-n` disables); `_stext` anchor and `_etext` termination logic.
- **Dependencies:** `/proc/profile`, kernel symbol map format, filesystem utilities.
- **Integration role:** Converts raw kernel profile ticks into symbol-level reports.
- **Risks/study notes:** Uses external command for gzip maps (`popen zcat`); strict map parsing can fail hard; heuristic endian detection may misclassify uncommon data.

### `sources/base-system/util-linux/sys-utils/renice.1.adoc`
- **Purpose:** Manual for changing nice values of processes/groups/users.
- **Important symbols/config:** `--priority` (absolute), `--relative`, legacy `-n` behavior tied to `POSIXLY_CORRECT`.
- **Dependencies:** `getpriority/setpriority` semantics and permission rules.
- **Integration role:** Defines user-visible compatibility behavior, especially historical `-n` semantics.
- **Risks/study notes:** `-n` meaning changes by environment variable; scripts should prefer explicit `--priority`/`--relative`.

### `sources/base-system/util-linux/sys-utils/renice.c`
- **Purpose:** Implements nice-value adjustments across PID/PGID/UID targets.
- **Important symbols/config:** `donice()` does absolute or relative math; `ul_getuserpw_str` for username→uid; option parsing is manual, not `getopt`.
- **Dependencies:** libc priority APIs and passwd/group lookup helpers.
- **Integration role:** Compatibility-preserving scheduler priority utility.
- **Risks/study notes:** Manual argv parsing is simple but brittle for unusual ordering; behavior intentionally preserves historical non-POSIX default for `-n`.

### `sources/base-system/util-linux/sys-utils/rfkill.8.adoc`
- **Purpose:** Documentation for listing and toggling rfkill states.
- **Important symbols/config:** Commands (`list/event/block/unblock/toggle`), new table output guidance, JSON/raw/noheadings.
- **Dependencies:** Kernel rfkill subsystem and sysfs.
- **Integration role:** Operator contract for wireless radio enable/disable workflows.
- **Risks/study notes:** Legacy `list` format is deprecated; scripts should pin columns with `--output`.

### `sources/base-system/util-linux/sys-utils/rfkill.c`
- **Purpose:** `/dev/rfkill` userspace tool implementing list/event/block/toggle flows.
- **Important symbols/config:** Action enum, type aliases table, smartcols columns, `rfkill_read_event()`, `rfkill_list_*`, `__rfkill_block()`.
- **Dependencies:** `/dev/rfkill`, `/sys/class/rfkill`, libsmartcols, poll/read/write syscalls, syslog for state-change logging.
- **Integration role:** Primary util-linux front-end for rfkill subsystem control and monitoring.
- **Risks/study notes:** Event-driven model depends on kernel event semantics (`RFKILL_OP_ADD` filtering); identifier parsing differs for type vs numeric index; old/new output modes can surprise automation.

### `sources/base-system/util-linux/sys-utils/rtcwake.8.adoc`
- **Purpose:** Manual for setting RTC alarms and optionally suspending until wake.
- **Important symbols/config:** time input variants (`--seconds`, `--time`, `--date`), multiple suspend modes (`mem`, `disk`, `off`, `no`, `on`, `disable`, `show`), UTC/local/auto clock mode.
- **Dependencies:** RTC driver/alarm support, `/sys/power/state`, system shutdown tools for `off` mode.
- **Integration role:** Power-management orchestration tool for timed wake/suspend.
- **Risks/study notes:** Hardware/driver limitations (alarm horizon/support) and timezone interpretation are major operational pitfalls.

### `sources/base-system/util-linux/sys-utils/rtcwake.c`
- **Purpose:** Implements alarm scheduling and suspend flow with RTC+sysfs.
- **Important symbols/config:** `rtcwake_control`, `get_basetimes()`, `setup_alarm()`, `suspend_system()`, `read_clock_mode()`, `print_alarm()`, mode parser `get_rtc_mode()`.
- **Dependencies:** `/dev/rtc*` ioctls (`RTC_RD_TIME`, `RTC_WKALM_SET/RD`), `/sys/power/state`, adjtime file, timestamp parser.
- **Integration role:** Bridges wall-clock/user input to RTC hardware alarm and platform sleep transitions.
- **Risks/study notes:** UTC/local conversion math and alarm normalization are subtle; `off` mode depends on external binaries; stdin-settle logic mitigates accidental wake blockers.

### `sources/base-system/util-linux/sys-utils/setarch.8.adoc`
- **Purpose:** Manual for changing execution domain/personality flags and showing current settings.
- **Important symbols/config:** `--list`, `--show[=personality]`, `--pid` with `--show`, and many flag toggles (`ADDR_NO_RANDOMIZE`, `UNAME26`, etc.).
- **Dependencies:** `personality(2)`, `/proc/<pid>/personality`.
- **Integration role:** Compatibility/debug utility for legacy ABI/personality behavior.
- **Risks/study notes:** Architecture argument optional since newer versions; some options are no-ops or arch-dependent.

### `sources/base-system/util-linux/sys-utils/setarch.c`
- **Purpose:** Parses arch aliases + personality flags, applies via `personality()`, executes command/shell.
- **Important symbols/config:** `init_arch_domains()` transition table; `verify_arch_domain()`; `show_personality()` decoding `PER_*` and option bits; support for wrapper symlink mode.
- **Dependencies:** kernel personality syscall, utsname/sysfs/procfs helpers.
- **Integration role:** User-facing adapter around kernel personality with broad architecture alias mapping.
- **Risks/study notes:** Arch mapping is compile-time/host-arch sensitive; verification logic has special-case allowances (`i386`, `arm`) and can fail on unexpected uname strings.

### `sources/base-system/util-linux/sys-utils/setpgid.1.adoc`
- **Purpose:** Manual for launching a command in a new process group.
- **Important symbols/config:** `--foreground` to set new process group as controlling terminal foreground group.
- **Dependencies:** `setpgid(2)` and terminal job-control behavior.
- **Integration role:** Small process-control helper for shell/session orchestration.
- **Risks/study notes:** Foreground behavior depends on controlling TTY availability/permissions.

### `sources/base-system/util-linux/sys-utils/setpgid.c`
- **Purpose:** Implements `setpgid(1)` wrapper and optional foreground transfer.
- **Important symbols/config:** calls `setpgid(0,0)`; for `-f` opens `/dev/tty`, blocks `SIGTTOU`, calls `tcsetpgrp`.
- **Dependencies:** process group + signal APIs, TTY control.
- **Integration role:** Practical wrapper for group/session-aware launcher scripts.
- **Risks/study notes:** No fallback if no TTY for `-f`; errors are fatal when TTY path is present but operations fail.

### `sources/base-system/util-linux/sys-utils/setpriv-landlock.c`
- **Purpose:** Landlock-specific parser/executor used by `setpriv`.
- **Important symbols/config:** syscall fallbacks for `landlock_*`; access-right table `landlock_access_fs[]`; `parse_landlock_access()`, `parse_landlock_rule()`, `do_landlock()`.
- **Dependencies:** `linux/landlock.h`, `prctl(PR_SET_NO_NEW_PRIVS)`, list/string helper utilities.
- **Integration role:** Extends `setpriv` with fine-grained filesystem sandboxing.
- **Risks/study notes:** Rule parsing syntax is strict; rules require opening path fds; rights set is kernel-version dependent via `#ifdef` rights.

### `sources/base-system/util-linux/sys-utils/setpriv-landlock.h`
- **Purpose:** Header abstraction for Landlock support, with stubbed no-support behavior.
- **Important symbols/config:** `struct setpriv_landlock_opts` and function declarations; no-landlock branch emits `errx("no support for landlock")`.
- **Dependencies:** Compile-time `HAVE_LINUX_LANDLOCK_H`.
- **Integration role:** Keeps `setpriv` build/runtime behavior consistent across kernels/toolchains.
- **Risks/study notes:** Runtime UX differs sharply by build config; callers must expect hard failure when option used without support.

### `sources/base-system/util-linux/sys-utils/setpriv.1.adoc`
- **Purpose:** Comprehensive manual for privilege/capability/LSM/seccomp/env controls before `execve`.
- **Important symbols/config:** capability set modifiers, uid/gid/group controls, `--nnp`, securebits, pdeathsig, ptracer, SELinux/AppArmor/Landlock/seccomp, `--dump`, `--reset-env`.
- **Dependencies:** Linux-specific privilege model and multiple LSM/capability subsystems.
- **Integration role:** Contract for a general-purpose privilege-dropping launcher.
- **Risks/study notes:** Explicitly warns about security consequences; option interactions (especially with `no_new_privs`, LSM transitions) are non-trivial.

### `sources/base-system/util-linux/sys-utils/setpriv.c`
- **Purpose:** Implements complex privilege transition pipeline then exec.
- **Important symbols/config:** `struct privctx`; parsers (`parse_groups`, `parse_securebits`, `parse_ptracer`, capability parsers); action stages (`do_setresuid/gid`, `do_caps`, LSM label setters, seccomp, landlock).
- **Dependencies:** libcap-ng, `prctl`, passwd/group DB, seccomp helper, landlock module, util-linux env/logindefs helpers.
- **Integration role:** Security-sensitive execution wrapper used to drop/shape privilege context without PAM/setuid helpers.
- **Risks/study notes:** Ordering is critical (keepcaps, uid/gid changes, capability apply, LSM/seccomp/landlock); many mutually exclusive/required option relations enforced at parse time; failures exit with `127` on privilege-setup issues.

### `sources/base-system/util-linux/sys-utils/setsid.1.adoc`
- **Purpose:** Manual for launching a command in a new session.
- **Important symbols/config:** `--fork`, `--wait`, `--ctty`.
- **Dependencies:** `setsid(2)` and job-control semantics.
- **Integration role:** Standard session detachment/creation tool for scripts.
- **Risks/study notes:** Behavior differs when caller already process-group leader; `--wait` changes parent lifecycle/exit code behavior.

### `sources/base-system/util-linux/sys-utils/setsid.c`
- **Purpose:** Implements new-session execution with optional forced fork, wait, and controlling-terminal assignment.
- **Important symbols/config:** `forcefork` logic (`getpgrp()==getpid()`); `setsid()` call; optional `ioctl(TIOCSCTTY)`; wait-status forwarding.
- **Dependencies:** fork/wait/session/tty ioctls.
- **Integration role:** Thin but common process supervision primitive in shell/service glue.
- **Risks/study notes:** Parent returns success immediately unless `--wait`; abnormal child termination path reports error; `--ctty` requires valid tty on stdin.

