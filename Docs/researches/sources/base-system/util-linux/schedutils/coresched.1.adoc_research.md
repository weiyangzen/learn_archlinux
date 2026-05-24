# Research: sources/base-system/util-linux/schedutils/coresched.1.adoc

Source group: `group-009289-bffe009786d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/schedutils/Makemodule.am`
- **Purpose:** Automake module wiring for schedutils binaries and manpages, conditionally built via `BUILD_*` flags.
- **Important symbols/configuration:** `BUILD_CHRT`, `BUILD_IONICE`, `BUILD_TASKSET`, `BUILD_UCLAMPSET`, `BUILD_CORESCHED`; per-tool `*_SOURCES`, `*_LDADD`, `MANPAGES`, `dist_noinst_DATA`.
- **Dependencies:** All listed tools link `libcommon.la` plus global `$(LDADD)`.
- **Integration role:** Controls which schedutils programs/docs are compiled and distributed in Autotools builds.
- **Risks:** Build feature toggles can diverge from Meson feature coverage if not kept aligned.
- **Study notes:** `chrt` and `uclampset` explicitly include `sched_attr.h`, signaling newer scheduler API usage.

## FILE: `sources/base-system/util-linux/schedutils/chrt.1.adoc`
- **Purpose:** User-facing contract for `chrt` (set/get scheduling policy/priority, including PID or command mode).
- **Important symbols/configuration:** Policies include `SCHED_OTHER/FIFO/RR/BATCH/IDLE/DEADLINE/EXT`; options `-T/-P/-D`, `-G`, `-O`, `-R`, `-a`, `-p`.
- **Dependencies:** References kernel capabilities and config for `SCHED_EXT`; references `sched(7)`, `sched_setscheduler(2)`, `getino(1)`.
- **Integration role:** Documents behavior implemented in `chrt.c`, including newer optional-priority semantics for non-RT policies.
- **Risks:** Kernel-version-sensitive statements can age quickly; requires synchronization with implementation and release behavior.
- **Study notes:** Explicit PID identity format `PID[:inode]` indicates pidfd inode validation support in codepath.

## FILE: `sources/base-system/util-linux/schedutils/chrt.c`
- **Purpose:** CLI implementation to read/modify scheduler policy, priority, runtime/deadline params, and optionally exec a command under new settings.
- **Important symbols/configuration:** `struct chrt_ctl`; `set_sched_one()` with `sched_setattr` fallback; `supports_runtime_param()`; PID parsing with optional inode/pidfd; `all_tasks` thread iteration through procfs.
- **Dependencies:** libc scheduling APIs/syscalls, util-linux helpers (`procfs`, `pidutils`, `pidfd-utils`, `strutils`, i18n), local `sched_attr.h`.
- **Integration role:** Core schedutils control plane for per-task scheduler tuning; supports both legacy and modern kernel interfaces.
- **Risks:** Heavy compile-time feature gating (`#ifdef`) yields behavior differences across libc/kernel headers; argument parsing around priority vs command is subtle and easy to regress.
- **Study notes:** Uses direct `SYS_sched_setscheduler` on Linux to avoid musl `ENOSYS` wrapper behavior; validates policy-specific option combinations before applying.

## FILE: `sources/base-system/util-linux/schedutils/coresched.1.adoc`
- **Purpose:** Documents `coresched` for managing core-scheduling cookies (`get/new/copy`) on PIDs or spawned commands.
- **Important symbols/configuration:** Functions `get/new/copy`; options `--source`, `--dest`, `--dest-type` (`pid|tgid|pgid`), `--verbose`.
- **Dependencies:** Requires kernel core scheduling support (`CONFIG_SCHED_CORE`) and ptrace access mode (`PTRACE_MODE_READ_REALCREDS`).
- **Integration role:** Defines operational model for cookie retrieval/creation/sharing exposed by `coresched.c`.
- **Risks:** Behavior depends on SMT availability and kernel support; permission model may surprise users.
- **Study notes:** Cookie values are opaque/random from kernel API; tool intentionally does not allow manual cookie value selection.

## FILE: `sources/base-system/util-linux/schedutils/coresched.c`
- **Purpose:** Implements core-scheduling cookie operations via `prctl(PR_SCHED_CORE, ...)`.
- **Important symbols/configuration:** Local fallback `#define`s for `PR_SCHED_CORE*`; `struct args`; command enum `GET/NEW/COPY`; scope parsing (`pid/tgid/pgid`).
- **Dependencies:** `prctl`, util-linux CLI/i18n/parse helpers.
- **Integration role:** Adds scheduler-isolation tooling complementary to `chrt/taskset`.
- **Risks:** Manual constants must track kernel ABI; command parsing allows “function” token outside getopt which is slightly nonstandard; verbose path in `core_sched_get_and_print_cookie()` message text is generic (“set cookie”) even in copy-from mode.
- **Study notes:** `is_core_sched_supported()` treats `EINVAL`/`ENODEV` as unsupported environment checks (kernel feature/SMT state).

## FILE: `sources/base-system/util-linux/schedutils/ionice.1.adoc`
- **Purpose:** Documents I/O scheduling class/priority inspection and mutation for process/group/user or spawned command.
- **Important symbols/configuration:** Classes `none/realtime/best-effort/idle`; classdata `0..7`; selectors `-p/-P/-u`; tolerant mode `-t`.
- **Dependencies:** Linux I/O priority syscalls and scheduler behavior assumptions (historical CFQ notes).
- **Integration role:** Specifies user contract implemented by `ionice.c`.
- **Risks:** Notes about scheduler/class derivation are kernel-era specific; relevance depends on active I/O scheduler.
- **Study notes:** Default command mode is best-effort class with level 4 unless overridden.

## FILE: `sources/base-system/util-linux/schedutils/ionice.c`
- **Purpose:** Implements `ionice` by invoking `SYS_ioprio_set/get` directly.
- **Important symbols/configuration:** Priority packing macros (`IOPRIO_PRIO_*`); class string table `to_prio`; tolerant flag `tolerant`; target domain `PROCESS/PGRP/USER`.
- **Dependencies:** syscall interface, util-linux parsing/error/i18n helpers.
- **Integration role:** Provides I/O scheduling control in schedutils suite with query/set/exec modes.
- **Risks:** Only one of `-p/-P/-u` accepted at once; class/data semantics can be silently adjusted (e.g., idle forces data=7); tolerant mode may hide failed policy application before exec.
- **Study notes:** Supports multiple IDs by parsing trailing argv after first selector argument.

## FILE: `sources/base-system/util-linux/schedutils/meson.build`
- **Purpose:** Meson-side declaration of schedutils manpage AsciiDoc sources.
- **Important symbols/configuration:** `schedutils_manadocs = files(...)` listing `chrt/coresched/ionice/taskset/uclampset`.
- **Dependencies:** Meson build pipeline that consumes this file list.
- **Integration role:** Documentation packaging parity for Meson builds.
- **Risks:** Only manpage list shown here; binary target definitions are elsewhere, so cross-build-system drift is possible.
- **Study notes:** Includes `coresched` and `uclampset`, confirming these are first-class documented tools in this tree.

## FILE: `sources/base-system/util-linux/schedutils/sched_attr.h`
- **Purpose:** Compatibility shim for scheduler constants, flags, syscall numbers, and `sched_attr` struct/syscall wrappers.
- **Important symbols/configuration:** Fallback defines for `SCHED_BATCH/IDLE/DEADLINE/EXT`, `SCHED_FLAG_*`, `SCHED_RESET_ON_FORK`; `HAVE_SCHED_SETATTR` detection; inline `sched_setattr/getattr`.
- **Dependencies:** Linux syscall numbers/macros (`__NR_*`, `SYS_*`), `<sys/syscall.h>`.
- **Integration role:** Enables `chrt`/`uclampset` advanced scheduler features on systems with older libc headers.
- **Risks:** ABI drift risk if kernel interface evolves; fallback constants assume Linux values remain stable.
- **Study notes:** Gate for enabling deadline/uclamp features in userland even when libc is behind kernel headers.

## FILE: `sources/base-system/util-linux/schedutils/taskset.1.adoc`
- **Purpose:** Documents CPU affinity get/set behavior for existing tasks or launched commands.
- **Important symbols/configuration:** Affinity mask and CPU-list modes; `-p`, `-c`, `-a`; list range stride syntax `start-end:step`.
- **Dependencies:** `sched_getaffinity(2)` / `sched_setaffinity(2)` semantics.
- **Integration role:** User contract for `taskset.c` parsing and output formats.
- **Risks:** Users may misinterpret “success” as immediate CPU migration; doc correctly clarifies this.
- **Study notes:** Includes practical failure/success examples, especially kernel-thread edge behavior.

## FILE: `sources/base-system/util-linux/schedutils/taskset.c`
- **Purpose:** Implements affinity inspection/update across single PID, all threads of PID, or command exec mode.
- **Important symbols/configuration:** `struct taskset`; `cpuset_alloc/cpumask_parse/cpulist_parse`; `do_taskset()` read-set-reread cycle; `PF_NO_SETAFFINITY` diagnostic.
- **Dependencies:** libc affinity APIs, util-linux `cpuset`, `procfs`, parse/memory/i18n helpers.
- **Integration role:** Scheduler placement control utility in suite, with robust formatting for list/mask output.
- **Risks:** CLI parsing uses last argv as PID in `-p` mode, so argument ordering assumptions are strict; behavior differs between get-only vs set paths based on arg count.
- **Study notes:** Proactively checks kernel thread `PF_NO_SETAFFINITY` to improve error messaging beyond raw `EPERM/EINVAL`.

## FILE: `sources/base-system/util-linux/schedutils/uclampset.1.adoc`
- **Purpose:** Documents util-clamp (`uclamp_min/max`) management for task/system and command execution.
- **Important symbols/configuration:** `-m`, `-M`, `-p`, `-s`, `-a`, `-R`, `-v`; value range `[0:1024]` and special `-1` reset.
- **Dependencies:** Linux util-clamp scheduler support (introduced kernel 5.3), sysfs/system knobs.
- **Integration role:** Defines intended UX for `uclampset.c` around process and system-wide constraints.
- **Risks:** System-level effects are broad and can unintentionally cap/boost workload behavior.
- **Study notes:** Emphasizes scheduler hint nature and interaction with CPUfreq governors (not all governors equally responsive).

## FILE: `sources/base-system/util-linux/schedutils/uclampset.c`
- **Purpose:** Implements per-task and system-wide utilization clamping via `sched_getattr/setattr` and proc/sysfs writes.
- **Important symbols/configuration:** `struct uclampset`; `NOT_SET` sentinel; `set_uclamp_one()` uses `SCHED_FLAG_KEEP_POLICY|KEEP_PARAMS|UTIL_CLAMP_*`; optional `RESET_ON_FORK`.
- **Dependencies:** local `sched_attr.h`, util-linux `path/pathnames/procfs/strutils`, scheduler syscalls.
- **Integration role:** Advanced scheduler tuning tool bridging task attributes and global clamp bounds.
- **Risks:** Manpage says special `-1` reset, but code parses into unsigned fields; reset behavior relies on kernel interpretation of passed numeric value and should be verified carefully; system mode enforces `util_min <= util_max` but still writes two independent files.
- **Study notes:** Query-only mode is triggered when neither `-m` nor `-M` is set; `--all-tasks` requires explicit `--pid`.

