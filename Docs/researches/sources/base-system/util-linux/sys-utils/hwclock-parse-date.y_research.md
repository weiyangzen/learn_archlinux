# Research: sources/base-system/util-linux/sys-utils/hwclock-parse-date.y

Source group: `group-009291-f17fa364f161`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/sys-utils/fstab.5.adoc`
- **Purpose:** Man page defining `/etc/fstab` format and semantics for static filesystem config.
- **Important symbols/config:** 6 fields (`fs_spec`, `fs_file`, `fs_vfstype`, `fs_mntops`, `fs_freq`, `fs_passno`), escaping rules (`\040`, `\011`), identifier guidance (`UUID=`, `LABEL=`, `PARTUUID=`).
- **Dependencies:** References `mount(8)`, `fsck(8)`, `swapon(8)`, `libmount`, `getmntent(3)`.
- **Integration role:** Contract used by `mount -a`, boot fsck ordering, swap activation, and systemd workflows (`daemon-reload` note).
- **Risks:** Misordered entries or wrong `passno` can break boot/fsck behavior; unescaped spaces/tabs can misparse entries.
- **Study notes:** Compare util-linux interpretation here vs systemd fstab generators for edge-case differences.

### FILE: `sources/base-system/util-linux/sys-utils/fstrim.8.adoc`
- **Purpose:** User-facing behavior/spec for `fstrim`.
- **Important symbols/config:** `--all`, `--fstab`, `--listed-in`, `--types`, `--minimum`, `--quiet-unsupported`, exit codes `0/1/32/64`.
- **Dependencies:** FITRIM ioctl behavior and mounted filesystem support.
- **Integration role:** Documents batch trim semantics used by service/timer automation.
- **Risks:** Misreading verbose output as actual physical discard amount; frequent trim may hurt low-quality SSDs.
- **Study notes:** Cross-check option semantics with `fstrim.c` filtering logic (`X-fstrim.notrim`, read-only skips).

### FILE: `sources/base-system/util-linux/sys-utils/fstrim.c`
- **Purpose:** Implements single-mount and multi-mount FITRIM operations.
- **Important symbols/config:** `struct fstrim_control`; `fstrim_filesystem`; `fstrim_all_from_file`; `is_unwanted_fs`; `has_discard`; option exclusivity (`-A/-a/-I`).
- **Dependencies:** `libmount` table parsing/filters, sysfs helpers, `FITRIM` ioctl, util-linux option/error helpers.
- **Integration role:** Core engine for CLI and systemd unit (`--listed-in /etc/fstab:/proc/self/mountinfo`).
- **Risks:** Some sysfs/discard-detection failures intentionally degrade to “try anyway”; dedup/filter logic is complex and could skip intended mounts in edge overlay/access cases.
- **Study notes:** Validate behavior on LUKS/LVM stacks and with mixed `fstab` + `mountinfo` sources.

### FILE: `sources/base-system/util-linux/sys-utils/fstrim.service.in`
- **Purpose:** Systemd oneshot service to trim filesystems.
- **Important symbols/config:** `ExecStart=@sbindir@/fstrim --listed-in /etc/fstab:/proc/self/mountinfo --verbose --quiet-unsupported`; hardened service flags.
- **Dependencies:** systemd unit execution and `fstrim` binary.
- **Integration role:** Operationalizes periodic trim with source-list fallback semantics.
- **Risks:** `PrivateDevices=no` is required but broadens device visibility; verbose logs can be noisy.
- **Study notes:** Confirm service hardening compatibility with distro defaults and container exclusions.

### FILE: `sources/base-system/util-linux/sys-utils/fstrim.timer`
- **Purpose:** Schedules periodic trim.
- **Important symbols/config:** `OnCalendar=weekly`, `RandomizedDelaySec=100min`, `Persistent=true`, non-container condition.
- **Dependencies:** systemd timer subsystem.
- **Integration role:** Triggers `fstrim.service` at staggered, catch-up-capable intervals.
- **Risks:** Large randomized delay may surprise strict maintenance windows.
- **Study notes:** Check distro override patterns (`systemctl edit`) in production images.

### FILE: `sources/base-system/util-linux/sys-utils/hwclock-cmos.c`
- **Purpose:** Direct ISA/CMOS backend for hardware clock access (`--directisa` path).
- **Important symbols/config:** `cmos_read/write`, `cmos_set_time`, BCD/BIN conversions, UIP synchronization loops, `probe_for_cmos_clock`.
- **Dependencies:** low-level port I/O (`sys/io.h` or `asm/io.h`), `hwclock.h` ops interface.
- **Integration role:** Fallback/diagnostic backend when rtc device interface is unavailable or bypassed.
- **Risks:** Privileged direct hardware I/O, non-atomic access, race/timing sensitivity, architecture-specific behavior.
- **Study notes:** Review alongside `hwclock.8` warnings about `--directisa` safety.

### FILE: `sources/base-system/util-linux/sys-utils/hwclock-parse-date.y`
- **Purpose:** Bison-based date/time parser used by hwclock for `--date`.
- **Important symbols/config:** `parser_control`, grammar for ISO-8601/relative tokens, `parse_date`, timezone tables, `time_zone_hhmm`.
- **Dependencies:** Bison-generated parser, libc time APIs, util-linux helpers.
- **Integration role:** Converts human date strings into `timespec` in `hwclock.c`.
- **Risks:** Complex ambiguous grammar (`%expect 31` conflicts), global TZ environment manipulation, edge overflow/timezone boundary handling.
- **Study notes:** Test DST transitions, signed fractional seconds, and `TZ="..."` prefixes.

### FILE: `sources/base-system/util-linux/sys-utils/hwclock-rtc.c`
- **Purpose:** `/dev/rtc*` backend and RTC ioctl feature handlers.
- **Important symbols/config:** `open_rtc`, `synchronize_to_clock_tick_rtc`, `RTC_RD_TIME/RTC_SET_TIME`, `RTC_PARAM_GET/SET`, `RTC_VL_READ/CLR`.
- **Dependencies:** Linux RTC UAPI, optional GNU/Hurd variant, util-linux conversion/log helpers.
- **Integration role:** Primary hwclock hardware interface; exposes param and voltage-low subfeatures.
- **Risks:** Driver capability variance, busy-wait fallback on missing UIE interrupts, device-path ambiguity across platforms.
- **Study notes:** Verify behavior on systems with multiple RTCs and custom `--rtc` paths.

### FILE: `sources/base-system/util-linux/sys-utils/hwclock.8.adoc`
- **Purpose:** Full operational spec for `hwclock`, including drift model and boot-time semantics.
- **Important symbols/config:** `--hctosys`, `--systohc`, `--systz`, `--update-drift`, `--noadjfile`, `--utc/--localtime`, adjtime file format.
- **Dependencies:** kernel RTC/settimeofday behavior, timezone database conventions, optional NTP/audit contexts.
- **Integration role:** Defines user/admin contract that `hwclock.c` and backend files implement.
- **Risks:** Misconfiguration of RTC timescale or drift options can cause repeated clock skew and filesystem timestamp issues.
- **Study notes:** Pay special attention to first-settimeofday/PCIL behavior and NTP “11 minute mode” interactions.

### FILE: `sources/base-system/util-linux/sys-utils/hwclock.c`
- **Purpose:** Main control flow for hwclock operations, drift correction, and system clock updates.
- **Important symbols/config:** `struct adjtime`, `manipulate_clock`, `set_hardware_clock_exact`, `adjust_drift_factor`, `set_system_clock`, option parsing + exclusivity matrix.
- **Dependencies:** `hwclock.h` clock_ops backends, optional GPLv3 parser (`parse_date`), libc time APIs, optional libaudit.
- **Integration role:** Orchestrates docs-specified behavior across read/set/adjust/predict/systz/param workflows.
- **Risks:** High complexity around timing and drift math; subtle boot-order assumptions for timezone/PCIL; direct settimeofday impacts running systems.
- **Study notes:** Trace each function path (`--show`, `--get`, `--hctosys`, `--systohc`, `--set`) against adjtime mutations.

### FILE: `sources/base-system/util-linux/sys-utils/hwclock.h`
- **Purpose:** Shared interface/types for hwclock core and backends.
- **Important symbols/config:** `struct hwclock_control`, `struct clock_ops`, debug masks, backend/function declarations.
- **Dependencies:** util-linux base headers and platform feature macros.
- **Integration role:** ABI-like internal contract coupling `hwclock.c`, `hwclock-rtc.c`, and `hwclock-cmos.c`.
- **Risks:** Feature-flag conditionals can create platform-specific behavior divergence.
- **Study notes:** Map each CLI option to `hwclock_control` fields for maintenance clarity.

### FILE: `sources/base-system/util-linux/sys-utils/ipcmk.1.adoc`
- **Purpose:** Man page for creating SysV and POSIX IPC objects.
- **Important symbols/config:** `--shmem/--queue/--semaphore` and POSIX variants; mandatory `--name` for POSIX; `--mode`.
- **Dependencies:** IPC kernel/userland facilities.
- **Integration role:** User contract for `ipcmk.c`.
- **Risks:** Mixed SysV/POSIX naming and permissions can confuse cleanup workflows.
- **Study notes:** Pair with `ipcrm(1)` and `ipcs(1)` for lifecycle operations.

### FILE: `sources/base-system/util-linux/sys-utils/ipcmk.c`
- **Purpose:** Creates requested IPC resources (SysV + POSIX).
- **Important symbols/config:** `create_shm/msg/sem`, `create_posix_*`, option flags (`ask_*`), mode parsing base-8.
- **Dependencies:** SysV IPC APIs, optional POSIX headers (`mqueue.h`, `semaphore.h`, `sys/mman.h`), util-linux parsers/random helpers.
- **Integration role:** Resource creation endpoint for IPC tooling triad.
- **Risks:** Random key generation has collision possibility; shared `size`/`name` variables across multiple requested resources may yield surprising multi-create behavior.
- **Study notes:** Test combined options in one invocation (e.g., multiple object types together).

### FILE: `sources/base-system/util-linux/sys-utils/ipcrm.1.adoc`
- **Purpose:** Man page for removing SysV and POSIX IPC resources.
- **Important symbols/config:** SUS-style key/id removal, legacy syntax, `--all[=type]`, POSIX name options.
- **Dependencies:** Kernel IPC control calls and POSIX unlink semantics.
- **Integration role:** User contract for `ipcrm.c`.
- **Risks:** `--all` can break running software expecting persistent IPC objects.
- **Study notes:** Emphasizes backward compatibility behavior still present in code.

### FILE: `sources/base-system/util-linux/sys-utils/ipcrm.c`
- **Purpose:** Deletes IPC objects by id/key/name or in bulk.
- **Important symbols/config:** `remove_id`, `key_to_id`, `remove_name`, `remove_all`, legacy `deprecated_main`, `type_id`.
- **Dependencies:** SysV ctl APIs, POSIX unlink APIs, `ipcutils` for POSIX/SysV discovery in `--all`.
- **Integration role:** Destructive counterpart to `ipcmk` and operational companion to `ipcs`.
- **Risks:** Bulk deletion is wide-impact; mixed old/new syntax paths increase parser complexity.
- **Study notes:** Verify error semantics per errno (`EACCES`, `ENOENT`, `EIDRM`) in scripts relying on exit codes.

### FILE: `sources/base-system/util-linux/sys-utils/ipcs.1.adoc`
- **Purpose:** Man page for inspecting SysV IPC resources.
- **Important symbols/config:** resource selectors (`-m/-q/-s`), format selectors (`-t/-p/-c/-l/-u`), `-i` detailed mode, size unit flags.
- **Dependencies:** `/proc/sysvipc` and fallback ctl mechanisms.
- **Integration role:** Read-only introspection front-end to `ipcs.c` + `ipcutils.c`.
- **Risks:** Output compatibility nuances vs POSIX `ipcs`.
- **Study notes:** Notes historical fallback behavior important for restricted `/proc` environments.

### FILE: `sources/base-system/util-linux/sys-utils/ipcs.c`
- **Purpose:** CLI/reporting logic for IPC listings and single-ID detail dumps.
- **Important symbols/config:** `do_shm/do_msg/do_sem`, `print_*`, `enum output_formats`, unit handling (`--human/--bytes`).
- **Dependencies:** `ipcutils` data collection, passwd/group lookup, time formatting helpers.
- **Integration role:** Presentation layer over shared IPC metadata acquisition.
- **Risks:** Formatting is script-consumed and fragile; fallback data completeness varies by permission/source.
- **Study notes:** Compare columns with historical output before changing translatable strings.

### FILE: `sources/base-system/util-linux/sys-utils/ipcutils.c`
- **Purpose:** Shared backend for IPC limits/info collection and formatting.
- **Important symbols/config:** `ipc_*_get_limits`, `ipc_*_get_info`, POSIX IPC scanners under `/dev/shm` and `/dev/mqueue`, `ipc_print_size/perms`.
- **Dependencies:** `/proc/sys*` + `/proc/sysvipc/*`, SysV ctl fallbacks, optional POSIX APIs, util-linux path/string helpers.
- **Integration role:** Common data source for `ipcs` and `ipcrm --all` (and POSIX enumeration).
- **Risks:** Environment-dependent behavior when pseudo-filesystems are missing/unmounted; mixed source parsing and fallbacks can diverge.
- **Study notes:** Good focal point for portability hardening and memory-lifetime review of POSIX enumeration paths.

