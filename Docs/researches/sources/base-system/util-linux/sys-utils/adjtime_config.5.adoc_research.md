# Research: sources/base-system/util-linux/sys-utils/adjtime_config.5.adoc

Source group: `group-009290-3b5699ad1fb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/sys-utils/.gitignore`
- **Purpose:** Ignores generated artifacts in `sys-utils` (notably generated manpage link files like `i386.8`, `sparc64.8`, `hwclock.8`, `rtcwake.8`, plus `fstrim.service` and generated parser source `hwclock-parse-date.c`).
- **Important config/symbols:** Entries mirror build-time/generated outputs from `setarch` man symlink generation and `hwclock` parser generation.
- **Integration role:** Keeps VCS clean when Autotools/manpage generation emits files into source tree paths.
- **Risks:** If build output names change and ignore list is stale, repo can accumulate accidental tracked build files.
- **Study notes:** Cross-check with `CLEANFILES`/generated targets in `Makemodule.am` to understand artifact lifecycle.

## `sources/base-system/util-linux/sys-utils/Makemodule.am`
- **Purpose:** Central Automake module defining which `sys-utils` binaries/manpages are built, with feature-gated blocks (`if BUILD_*`, `if HAVE_*`).
- **Important config/symbols:** `*_SOURCES`, `*_LDADD`, `*_CFLAGS`, `MANPAGES`, `dist_noinst_DATA`; architecture-dependent `SETARCH_LINKS`; install hooks for `setarch` symlinks and SUID handling for `mount/umount`.
- **Dependencies:** Internal libs (`libcommon.la`, `libsmartcols.la`, `libmount.la`, `libblkid.la`), optional system libs (`slang`, `ncurses`, `SELINUX_LIBS`, `SYSTEMD_LIBS`, `AUDIT_LIBS`, `REALTIME_LIBS`).
- **Integration role:** Build graph and packaging contract for nearly all `sys-utils` tools in this group; also ties in systemd unit installation (`fstrim.service/timer`).
- **Risks:** Misconfigured feature flags can silently drop utilities; install hooks (setuid/chown/symlink loops) are security-sensitive and distro-policy sensitive.
- **Study notes:** Read alongside `configure.ac` feature tests to map when each tool is compiled and with which ABI surface.

## `sources/base-system/util-linux/sys-utils/adjtime_config.5.adoc`
- **Purpose:** Manpage documenting `/etc/adjtime` format used by `hwclock` and read by `rtcwake`.
- **Important config/symbols:** Three-line format: drift factor/last adjust/status, last calibration, clock mode (`UTC`/`LOCAL`); default mode is UTC if missing.
- **Dependencies:** Documentation references `hwclock(8)`, `rtcwake(8)`.
- **Integration role:** User-facing spec for persistent RTC drift/mode metadata consumed by sys-utils time tools.
- **Risks:** Misinterpreting “seconds since 1969 UTC” and clock mode can cause RTC/system time skew.
- **Study notes:** Pair with `hwclock(8)` “Adjust Function” details for operational semantics.

## `sources/base-system/util-linux/sys-utils/blkdiscard.8.adoc`
- **Purpose:** Manpage for sector discard/zero operations on block devices.
- **Important config/symbols:** Options `--offset/--length/--step`, `--secure`, `--zeroout`, `--force`; documents `O_EXCL` default behavior and exit code `2` for unsupported discard.
- **Dependencies:** Kernel discard/zeroout ioctl support; references `fstrim(8)`.
- **Integration role:** Defines CLI/behavioral contract implemented by `blkdiscard.c`.
- **Risks:** Explicit destructive warning; force mode bypasses safety checks.
- **Study notes:** Note distinction vs `fstrim` (filesystem-level vs raw block device).

## `sources/base-system/util-linux/sys-utils/blkdiscard.c`
- **Purpose:** Implements raw block discard/secure discard/zeroout over byte ranges.
- **Important symbols/config:** `ACT_DISCARD/ACT_ZEROOUT/ACT_SECURE`; range parsing via `strtosize_or_err`; alignment checks with `BLKSSZGET`; ioctls `BLKDISCARD`, `BLKSECDISCARD`, `BLKZEROOUT`; optional signature probing under `HAVE_LIBBLKID`.
- **Dependencies:** Linux block ioctls (`linux/fs.h`), util-linux helpers (`blkdev.h`, `monotonic.h`, `exitcodes.h`), optional `libblkid`.
- **Integration role:** `BUILD_BLKDISCARD` target in `Makemodule.am`; CLI behavior matches `blkdiscard.8.adoc`.
- **Risks:** Destructive by design; integer/range edge handling is careful but still hardware/driver dependent; forced mode can override exclusivity and signature safety.
- **Study notes:** Progress reporting path (`--step --verbose`) uses monotonic timing and incremental stats prints.

## `sources/base-system/util-linux/sys-utils/blkpr.8.adoc`
- **Purpose:** Manpage for persistent reservations (PR) commands on block devices.
- **Important config/symbols:** Command enum exposed to users (`register`, `reserve`, `release`, `preempt`, `clear`, optional `read-*`); key/oldkey/type/flag arguments.
- **Dependencies:** Kernel PR support; references external standards/docs and `sg_persist(8)`.
- **Integration role:** External interface for `blkpr.c`.
- **Risks:** Incorrect keys/types can disrupt shared-storage access semantics.
- **Study notes:** Useful for cluster/SAN environments; semantics come from SPC/NVMe-oF/iSCSI models.

## `sources/base-system/util-linux/sys-utils/blkpr.c`
- **Purpose:** Executes PR ioctls and query commands against a block device.
- **Important symbols/config:** `pr_type[]`, `pr_command[]`, `pr_flag[]` lookup tables; parsers (`parse_pr_*`); handlers `do_pr_read_keys`, `do_pr_read_reservation`; core dispatch `do_pr()`.
- **Dependencies:** `<linux/pr.h>` structs/ioctls (`IOC_PR_*`), util-linux parsing/i18n/xalloc helpers.
- **Integration role:** Built as `blkpr`; directly maps CLI strings to PR ioctl operations.
- **Risks:** Minimal argument cross-validation beyond enum parsing; semantic misuse can revoke/steal reservations in multi-initiator systems.
- **Study notes:** Conditional compile blocks (`#ifdef IOC_PR_READ_KEYS/RESERVATION`) indicate kernel-header capability gating.

## `sources/base-system/util-linux/sys-utils/blkzone.8.adoc`
- **Purpose:** Manpage for zoned block device commands (`report`, `capacity`, `reset`, `open`, `close`, `finish`).
- **Important config/symbols:** Zone range controls via `--offset`, `--length`, `--count`; `--force`, `--verbose`; describes report columns and zone condition abbreviations.
- **Dependencies:** Zoned block device support (ZBC/ZAC) in kernel/device.
- **Integration role:** User contract for `blkzone.c`.
- **Risks:** State-changing commands can alter zone write pointers and availability.
- **Study notes:** Distinguish `capacity` summary mode from full `report` listing.

## `sources/base-system/util-linux/sys-utils/blkzone.c`
- **Purpose:** Implements zoned block query and state-changing operations.
- **Important symbols/config:** `struct blkzone_command` table dispatch; sysfs-based zone size lookup (`queue/chunk_sectors`); ioctl usage (`BLKREPORTZONE`, `BLKRESETZONE`, plus compat defines for open/close/finish); mutually exclusive `--count/--length`.
- **Dependencies:** Kernel headers `<linux/blkzoned.h>`, util-linux `sysfs`/`blkdev`/`optutils`.
- **Integration role:** Runtime bridge between CLI subcommands and zone ioctls; prints human-readable zone metadata.
- **Risks:** Relies on sysfs chunk size discovery; alignment/range validation is strict but any forceful action on live devices is high impact.
- **Study notes:** Backward-compat macro guards show support for older kernel headers while using newer ioctl numbers.

## `sources/base-system/util-linux/sys-utils/chcpu.8.adoc`
- **Purpose:** Manpage for CPU online/offline/configure/deconfigure/rescan/dispatch operations.
- **Important config/symbols:** CPU list grammar, dispatch modes `horizontal|vertical`, partial-success exit `64`.
- **Dependencies:** Sysfs CPU hotplug and architecture/hypervisor support (notably s390/zVM nuances).
- **Integration role:** CLI contract for `chcpu.c`.
- **Risks:** Disabling/deconfiguring CPUs can reduce availability; unsupported operations are platform-specific.
- **Study notes:** Understand distinction between kernel online/offline and hypervisor configure/deconfigure.

## `sources/base-system/util-linux/sys-utils/chcpu.c`
- **Purpose:** Performs CPU state transitions via `/sys/devices/system/cpu`.
- **Important symbols/config:** Commands `CMD_CPU_*`; helpers `cpu_enable`, `cpu_configure`, `cpu_rescan`, `cpu_set_dispatch`; cpuset parsing with `cpulist_parse`; mutual exclusion via `err_exclusive_options`.
- **Dependencies:** util-linux path/cpuset utilities; sysfs files `cpuN/online`, `cpuN/configure`, `dispatching`, `rescan`.
- **Integration role:** Operational CPU hotplug management binary with partial-success semantics.
- **Risks:** Must preserve at least one online CPU; per-CPU failures produce mixed outcomes (`64`) that callers must handle.
- **Study notes:** Uses dynamic CPU set sizing from `get_max_number_of_cpus()`, not fixed NR_CPUS constants.

## `sources/base-system/util-linux/sys-utils/chmem.8.adoc`
- **Purpose:** Manpage for memory block online/offline/configure/deconfigure operations by size/range/block.
- **Important config/symbols:** `--blocks`, `--zone`, `--memmap-on-memory`, size/range alignment requirements, partial-success exit `64`.
- **Dependencies:** Sysfs memory hotplug interfaces and architecture support (`/sys/devices/system/memory`, optional `/sys/firmware/memory`).
- **Integration role:** Contract for `chmem.c`.
- **Risks:** Zone or memmap policy mismatch can make offline/deconfigure difficult; operations can partially succeed.
- **Study notes:** Default preference for `Movable` zone on online is explicit and operationally important.

## `sources/base-system/util-linux/sys-utils/chmem.c`
- **Purpose:** Implements memory hotplug control with size/range/block parsing and optional memmap-on-memory policy.
- **Important symbols/config:** `struct chmem_desc`; zone mapping `zone_names[]`; core ops `chmem_onoff_size/range`, `chmem_config_*`; scans `memory*` directories and block size from sysfs.
- **Dependencies:** util-linux `path`, `strv`, `optutils`; sysfs at `_PATH_SYS_MEMORY` and optional `_PATH_SYS_MEMCONFIG`.
- **Integration role:** Handles both kernel online/offline (`state`) and hypervisor-oriented configure/deconfigure (`config`) workflows.
- **Risks:** Complex branching around configured/deconfigured/online states can yield partial actions; alignment and zone checks are critical to avoid failures.
- **Study notes:** `--memmap-on-memory` only applies in deconfigured state and only with configure path; code enforces this.

## `sources/base-system/util-linux/sys-utils/choom.1.adoc`
- **Purpose:** Manpage for viewing/changing OOM killer score adjust values.
- **Important config/symbols:** Modes: query `-p PID`, set `-p PID -n`, or set then exec command with `-n`.
- **Dependencies:** Linux `/proc` OOM interfaces; references `proc(5)`.
- **Integration role:** Documents semantics and badness heuristic background for `choom.c`.
- **Risks:** Aggressive negative/positive `oom_score_adj` changes can destabilize system kill behavior.
- **Study notes:** Useful for service protection or sacrificial process tuning.

## `sources/base-system/util-linux/sys-utils/choom.c`
- **Purpose:** Reads/writes `/proc/<pid>/oom_score` and `/proc/<pid>/oom_score_adj`; optionally executes a command with adjusted score.
- **Important symbols/config:** `get_score`, `get_score_adj`, `set_score_adj`; argument validation ensures command mode requires `-n`.
- **Dependencies:** util-linux path and numeric parsers; `execvp` for command execution mode.
- **Integration role:** Thin, direct procfs wrapper with three operational modes.
- **Risks:** Uses current process path for command mode before `execvp`; misuse can unintentionally change caller OOM policy.
- **Study notes:** Output strings always mention PID; ensure PID is set when querying (current code defaults `pid=0` unless provided).

## `sources/base-system/util-linux/sys-utils/ctrlaltdel.8.adoc`
- **Purpose:** Manpage for switching Ctrl-Alt-Del behavior between immediate reboot (`hard`) and SIGINT-to-init (`soft`), plus read mode with no args.
- **Important config/symbols:** Operational modes and historic `/etc/rc.local` usage note.
- **Dependencies:** Kernel CAD behavior and init implementation.
- **Integration role:** Documents `ctrlaltdel.c` behavior.
- **Risks:** `hard` can bypass orderly shutdown/sync.
- **Study notes:** No-argument readback mode is part of UX, not just set operation.

## `sources/base-system/util-linux/sys-utils/ctrlaltdel.c`
- **Purpose:** Gets current CAD mode from procfs or sets via `reboot()` command constants.
- **Important symbols/config:** `LINUX_REBOOT_CMD_CAD_ON/OFF`; `get_cad()` reads `_PATH_PROC_CTRL_ALT_DEL`; `set_cad()` maps `hard|soft`.
- **Dependencies:** `<sys/reboot.h>`, util-linux pathnames/path helpers.
- **Integration role:** Minimal control utility for kernel CAD switch.
- **Risks:** Requires privileges; unexpected proc value handling marks failure (`implicit hard` warning path).
- **Study notes:** Uses proc read for status, not reboot syscall query.

## `sources/base-system/util-linux/sys-utils/dmesg.1.adoc`
- **Purpose:** Comprehensive manpage for kernel ring buffer display/control.
- **Important config/symbols:** Large option surface (formatting, filtering, source selection, clear/control actions, JSON, follow, time bounds).
- **Dependencies:** Kernel interfaces `/dev/kmsg`, `syslog(2)`; color/pager behavior.
- **Integration role:** Specification for the very feature-rich `dmesg.c`.
- **Risks:** Timestamp caveats around suspend/resume and unsafe raw/noescape output are explicitly documented.
- **Study notes:** Option interactions and exclusions are central (many mutually exclusive modes).

## `sources/base-system/util-linux/sys-utils/dmesg.c`
- **Purpose:** Full implementation of `dmesg` with multiple input backends, filters, time formatting, coloring, JSON output, and control actions.
- **Important symbols/config:** `struct dmesg_control`; methods `DMESG_METHOD_{KMSG,SYSLOG,MMAP}`; time format engine (`include/exclude/replace_*`); record parsers for syslog and kmsg; `klogctl` actions.
- **Dependencies:** many util-linux libs (`colors`, `pager`, `jsonwrt`, `timeutils`, `mangle`, `optutils`, etc.) plus kernel headers/syscalls.
- **Integration role:** Core observability/control utility in `sys-utils`; includes `test_dmesg` build target in `Makemodule.am`.
- **Risks:** Complex option matrix and parser paths are regression-prone; raw/noescape can emit terminal-control bytes; filtering semantics differ by backend.
- **Study notes:** `force-prefix` only supported with kmsg path; JSON mode forcibly disables some formatting behaviors.

## `sources/base-system/util-linux/sys-utils/eject.1.adoc`
- **Purpose:** Manpage for ejecting removable media and controlling CD tray/device-specific features.
- **Important config/symbols:** Multiple methods (`cdrom/scsi/floppy/tape`), unmount strategy, force/no-unmount/no-partitions-unmount, changer slot, speed control.
- **Dependencies:** Device/kernel support diversity, mount table state, required privileges.
- **Integration role:** Operational contract for `eject.c`.
- **Risks:** Forced operations can yield false positives; unmount/device-in-use handling is safety-critical.
- **Study notes:** Defaults to trying multiple ejection methods in sequence.

## `sources/base-system/util-linux/sys-utils/eject.c`
- **Purpose:** Implements device resolution, optional unmounting, and multiple ejection/control ioctl paths.
- **Important symbols/config:** `struct eject_control` option state; `open_device` with conditional `O_EXCL`; methods `eject_cdrom`, `eject_scsi`, `eject_floppy`, `eject_tape`; sysfs helpers for whole-disk/partition logic.
- **Dependencies:** libmount, sysfs helpers, Linux CDROM/floppy/tape/SCSI interfaces (`SG_IO`, `CDROMEJECT`, `FDEJECT`, `MTIOCTOP`).
- **Integration role:** High-compatibility media ejection front-end across legacy and modern devices.
- **Risks:** Broad hardware matrix + ioctl fallbacks can produce ambiguous success/failure; fork/exec `umount` path depends on external `/bin/umount`.
- **Study notes:** Partition unmount policy (`-M` behavior) and hotplug/removable checks are key for safe automation.

## `sources/base-system/util-linux/sys-utils/fallocate.1.adoc`
- **Purpose:** Manpage for preallocation/deallocation/zeroing/hole operations on files.
- **Important config/symbols:** Mutually exclusive operation flags (`-c/-d/-r/-p/-z/-w/-x`), range semantics, filesystem/kernel support notes per mode.
- **Dependencies:** `fallocate(2)`/`posix_fallocate(3)` support and FS capabilities.
- **Integration role:** User-facing contract for `fallocate.c`.
- **Risks:** Some operations alter file layout/size destructively; alignment constraints differ per filesystem.
- **Study notes:** `--report-holes` is read-only estimation path useful before `--dig-holes`.

## `sources/base-system/util-linux/sys-utils/fallocate.c`
- **Purpose:** Executes allocation, punch/collapse/insert/zero/write-zeroes, and hole-digging/report workflows.
- **Important symbols/config:** mode flags (`FALLOC_FL_*` with fallback defines), `xfallocate`/`xposix_fallocate`, `dig_holes()` using `SEEK_DATA/SEEK_HOLE` + zero-buffer detection `is_nul()`, hole statistics summaries.
- **Dependencies:** kernel fallocate support, util-linux parsing/option helpers, optional `posix_fadvise` optimizations.
- **Integration role:** General-purpose file space management tool used in storage workflows.
- **Risks:** FS-dependent behavior; hole digging can partially act and report conversions; range overflow and alignment are guarded but still critical.
- **Study notes:** Open mode adds `O_CREAT` only for default allocation-like paths, intentionally avoiding creation in destructive/report paths.

## `sources/base-system/util-linux/sys-utils/flock.1.adoc`
- **Purpose:** Manpage for shell-friendly advisory locking wrapper.
- **Important config/symbols:** lock modes (`shared/exclusive/unlock`), wait policies (`-n`, `-w`, `-E`), command execution models (`-c`, `-F`, `-o`), OFD lock mode (`--fcntl`, `--start`, `--length`).
- **Dependencies:** `flock(2)`/`fcntl(2)` semantics and filesystem locking support.
- **Integration role:** Documents lock orchestration behavior implemented by `flock.c`.
- **Risks:** Deadlock detection absent; network FS semantics may break expectations.
- **Study notes:** Exit code behavior intentionally uses sysexits except lock-conflict timeout overrides.

## `sources/base-system/util-linux/sys-utils/flock.c`
- **Purpose:** Implements locking on file path or FD, optional timeout/conflict exit codes, and command execution under lock.
- **Important symbols/config:** APIs `API_FLOCK` vs `API_FCNTL_OFD`; `do_lock()` dispatcher; timer-based timeout with signal handler; shell command path via `ul_default_shell`.
- **Dependencies:** util-linux `timer`, `monotonic`, `strutils`; kernel support for OFD lock commands (`F_OFD_SETLK/W`).
- **Integration role:** Core scripting primitive for process synchronization across util-linux environments.
- **Risks:** Subtle semantics with `--no-fork`, inherited FDs, and FS-specific lock behavior; timeout uses signals and retry loop.
- **Study notes:** Exclusive OFD lock path intentionally opens file writable; includes fallback reopen logic for NFS-like behaviors.

## `sources/base-system/util-linux/sys-utils/fsfreeze.8.adoc`
- **Purpose:** Manpage for freezing/unfreezing mounted filesystems for snapshot consistency.
- **Important config/symbols:** `--freeze`/`--unfreeze` mutually exclusive; requires mountpoint path.
- **Dependencies:** Kernel filesystem freeze support (`FIFREEZE`/`FITHAW`) and FS capabilities.
- **Integration role:** Describes behavior of `fsfreeze.c`.
- **Risks:** Freezing blocks writers and can impact system operations if not promptly thawed.
- **Study notes:** Explicitly notes device-mapper snapshots often do freeze automatically.

## `sources/base-system/util-linux/sys-utils/fsfreeze.c`
- **Purpose:** Minimal ioctl wrapper to freeze/thaw a filesystem via mountpoint directory FD.
- **Important symbols/config:** `enum fs_operation`; checks target is directory; ioctls `FIFREEZE` and `FITHAW`; option exclusivity enforcement.
- **Dependencies:** `<linux/fs.h>`, util-linux option and error helpers.
- **Integration role:** Operational binary for snapshot orchestration scripts/admin workflows.
- **Risks:** Requires privileges and correct mountpoint; failure paths return generic nonzero with warnings.
- **Study notes:** Uses directory open + ioctl pattern (not block device), matching intended VFS-level freeze interface.

