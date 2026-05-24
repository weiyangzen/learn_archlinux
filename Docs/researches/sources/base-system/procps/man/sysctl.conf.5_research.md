# Research: sources/base-system/procps/man/sysctl.conf.5

Source group: `group-004372-a1a25ea1e800`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/procps/man/free.1`
- **Purpose:** Documents `free` for reporting RAM/swap usage from `/proc/meminfo`, including `available` estimation logic.
- **Important symbols/config:** Core columns (`total`, `used`, `free`, `shared`, `buffers`, `cache`, `buff/cache`, `available`); unit switches (`-b/-k/-m/-g`, `--si`, `-h`); loop mode (`-s`, `-c`, `-L`); extra lines (`-t`, `-v`).
- **Dependencies:** Linux `/proc/meminfo`; kernel support for `MemAvailable` (native ≥3.14, emulated on 2.6.27+).
- **Integration role:** Baseline memory CLI for procps-ng, aligned with `top`, `vmstat`, `slabtop`.
- **Risks/study notes:** `used=total-available` differs from naive “used”; `shared` unavailable pre-2.6.32; overcommit can show negative “free” in committed line.

### `sources/base-system/procps/man/hugetop.1`
- **Purpose:** Documents `hugetop`, a huge-page-focused monitor for system and per-process usage.
- **Important symbols/config:** Refresh control (`-d`, `-o`), NUMA split (`-n`), human units (`-H`).
- **Dependencies:** Huge page accounting from kernel/proc interfaces; optional NUMA topology.
- **Integration role:** Specialized complement to `pmap`/`top` for hugetlb-heavy workloads.
- **Risks/study notes:** `-d` and `-o` are mutually exclusive; interactive quit key `q`; errors map to errno-style nonzero exits.

### `sources/base-system/procps/man/kill.1`
- **Purpose:** Documents procps `kill` command for signaling PIDs/PGIDs.
- **Important symbols/config:** Signal forms (`-SIG`, `-s`, `--signal`), queued payload (`-q/--queue` via `sigqueue`), signal listings (`-l/-L`).
- **Dependencies:** Kernel `kill(2)`/`sigqueue(3)` semantics; shell builtin behavior.
- **Integration role:** Fundamental process control tool referenced by `pkill`, `skill`, and scripting workflows.
- **Risks/study notes:** Negative operands target process groups and can be ambiguous without explicit signal first; `pid -1` special-case; `/bin/kill` may be needed to bypass shell builtin.

### `sources/base-system/procps/man/pgrep.1`
- **Purpose:** Unified manpage for `pgrep`, `pkill`, `pidwait` (match, signal, wait by criteria).
- **Important symbols/config:** Rich selectors (`-u/-U/-g/-G/-P/-s/-t/-f/-x`, `--ns`, `--cgroup`, `--env`), action modifiers (`--signal`, `-q`, `-m`), output controls (`-a/-l/-Q/-d/-c`).
- **Dependencies:** `/proc` process metadata, regex engine, newer syscalls (`pidfd_open`, `pidfd_send_signal`, `process_mrelease`) depending on option path.
- **Integration role:** Main high-level process targeting interface, replacing many ad-hoc `ps|grep|awk|kill` patterns.
- **Risks/study notes:** Name matching defaults to 15-char `/proc/pid/stat` name unless `-f`; `-n/-o/-v` incompatibility; same-tick process starts can break newest/oldest determinism; `pidwait` requires Linux 5.3+.

### `sources/base-system/procps/man/pidof.1`
- **Purpose:** Documents `pidof` for locating PIDs by program name.
- **Important symbols/config:** Single result (`-s`), same-root filter (`-c`), include kernel workers (`-w`), include script shells (`-x`), omit PID(s) (`-o`), TIDs (`-t`), separator (`-S`/`-d` alias).
- **Dependencies:** `/proc` inspection and privilege for root-dir checks.
- **Integration role:** Simpler legacy PID lookup alternative to `pgrep`.
- **Risks/study notes:** Script detection is heuristic and incomplete (`-x` misses env-style wrappers).

### `sources/base-system/procps/man/pidwait.1`
- **Purpose:** Stub manpage forwarding to `man1/pgrep.1`.
- **Important symbols/config:** Uses the shared `pgrep/pkill/pidwait` option set.
- **Dependencies:** Manpage `.so` include mechanism.
- **Integration role:** Ensures one canonical documentation source.
- **Risks/study notes:** Any behavior/documentation drift must be fixed in `pgrep.1`, not here.

### `sources/base-system/procps/man/pkill.1`
- **Purpose:** Stub manpage forwarding to `man1/pgrep.1`.
- **Important symbols/config:** Inherits `pkill` semantics from shared page.
- **Dependencies:** Manpage `.so` include mechanism.
- **Integration role:** Alias entrypoint to canonical process-selection docs.
- **Risks/study notes:** Same maintenance implication as `pidwait.1`.

### `sources/base-system/procps/man/pmap.1`
- **Purpose:** Documents `pmap` memory-map reporting for one or more PIDs.
- **Important symbols/config:** Output depth (`-x`, `-X`, `-XX`, `-d`), address filtering (`-A low[,high]`), path/kernel name options (`-p`, `-k`), rc config IO (`-c/-C/-n/-N`).
- **Dependencies:** `/proc/PID/maps`/`smaps` data richness; kernel-dependent format for `-X`.
- **Integration role:** Detailed virtual memory inspector complementing `top/free`.
- **Risks/study notes:** `-X` output stability is explicitly not fixed (tracks `/proc/PID/smaps`).

### `sources/base-system/procps/man/procio.3`
- **Purpose:** Documents `fprocopen()` API for large-buffer stdio access to `/proc/<pid>/...`.
- **Important symbols/config:** `FILE *fprocopen(const char *path, const char *mode)`; mode `r`, `w[delimiter]`, `e` close-on-exec behavior.
- **Dependencies:** GNU extensions (`_GNU_SOURCE`, `fopencookie`-style internals), procfs write/read semantics.
- **Integration role:** Library helper to avoid manual chunking/lseek complexity for proc file IO.
- **Risks/study notes:** Write mode delimiter handling is nonstandard and must be chosen carefully for large line splitting.

### `sources/base-system/procps/man/procps.3`
- **Purpose:** Generic libproc2 API model for system-level `/proc` interfaces (`diskstats`, `meminfo`, `slabinfo`, `stat`, `vmstat`).
- **Important symbols/config:** Lifecycle (`*_new/ref/unref`), fetch paths (`*_get/select/reap/sort`), `result`/`stack` abstractions, debug guard (`XTRA_PROCPS_DEBUG`).
- **Dependencies:** Per-interface headers in `libproc2/<name>.h`, errno-style negative returns, link `-lproc2`.
- **Integration role:** Core abstraction layer used by procps tools and external consumers.
- **Risks/study notes:** Correct enum-to-union-member access is critical; reference-count discipline required; some APIs are interface-specific (e.g., `diskstats` name, `stat` reap type).

### `sources/base-system/procps/man/procps_misc.3`
- **Purpose:** Documents libproc2 miscellaneous utilities (CPU count, hertz, uptime/load, namespace helpers, mask decoding).
- **Important symbols/config:** `procps_cpu_count`, `procps_hertz_get`, `procps_pid_length`, `procps_linux_version`, `procps_uptime*`, `procps_users`, namespace helpers, `procps_sigmask_names`, `procps_capmask_names`.
- **Dependencies:** `/proc` files, optional systemd (`sd_get_sessions`) fallback to utmp APIs.
- **Integration role:** Shared utility surface for tooling that needs system/runtime metadata without full process scans.
- **Risks/study notes:** String output truncates with `+`; caller buffer sizing responsibility; container uptime is PID1 elapsed-time heuristic.

### `sources/base-system/procps/man/procps_pids.3`
- **Purpose:** Documents libproc2 process-centric API for iterating/reaping/selecting PID/TID data.
- **Important symbols/config:** `procps_pids_new/get/reap/select/sort/reset`, `fatal_proc_unmounted`, required `items` contract and `reset` behavior.
- **Dependencies:** `/proc` mount availability, `pids.h` enum definitions, `LIBPROC_HIDE_KERNEL` env flag.
- **Integration role:** Primary programmable backend for `ps`-style process enumeration.
- **Risks/study notes:** `new` with empty items forces later `reset`; incorrect item ordering breaks consumers; thread-safe allocation may trigger valgrind noise unless suppression file is used.

### `sources/base-system/procps/man/ps.1`
- **Purpose:** Comprehensive reference for `ps` selection, formatting, sorting, personalities, and field semantics.
- **Important symbols/config:** Multi-style option parsing (Unix/BSD/GNU), huge selector set (`-e/-p/-u/...`), format control (`-o/-O`, AIX descriptors), environment-driven behavior (`PS_PERSONALITY`, `PS_FORMAT`, `LIBPROC_HIDE_KERNEL`).
- **Dependencies:** `/proc` and procps formatting/sort infrastructure; locale/time formatting.
- **Integration role:** Central process snapshot CLI and canonical field vocabulary reused across procps ecosystem.
- **Risks/study notes:** Personality and BSD-vs-SysV semantics can change defaults unexpectedly; some legacy invocations (`ps -aux`) are ambiguous; output-field behavior differs by width and locale.

### `sources/base-system/procps/man/pwdx.1`
- **Purpose:** Documents `pwdx` for reporting CWD of target PIDs.
- **Important symbols/config:** Minimal interface (`pid...`, `-h`, `-V`).
- **Dependencies:** Procfs access to process cwd link and permission constraints.
- **Integration role:** Narrow diagnostic utility often paired with `ps/pgrep`.
- **Risks/study notes:** Sparse docs imply behavior/permission details are mostly inherited from kernel/proc rules.

### `sources/base-system/procps/man/skill.1`
- **Purpose:** Documents legacy `skill`/`snice` process signaling/renicing tools.
- **Important symbols/config:** Process selectors (`-t/-u/-p/-c`, `--ns`), simulation/interactive flags (`-n`, `-i`), signal listing (`-l/-L`).
- **Dependencies:** Signal and scheduler syscalls; namespace matching support.
- **Integration role:** Backward-compat tools; manpage explicitly recommends `killall/pkill/pgrep` instead.
- **Risks/study notes:** Marked obsolete/unportable; some options explicitly unimplemented (`--fast`, `--warnings`).

### `sources/base-system/procps/man/slabtop.1`
- **Purpose:** Documents real-time kernel slab cache monitor.
- **Important symbols/config:** Poll/once modes (`-d`, `-o`), sort key selection (`-s` and runtime keys), human-size mode, interactive commands.
- **Dependencies:** `/proc/slabinfo` format (v1.1+), kernel slab allocator behavior.
- **Integration role:** Slab-focused complement to `free` and `vmstat`.
- **Risks/study notes:** `CACHE SIZE` may be upper-bound/inexact under slub order fallback; requires sufficiently new kernel/proc format.

### `sources/base-system/procps/man/snice.1`
- **Purpose:** Stub manpage forwarding to `man1/skill.1`.
- **Important symbols/config:** Inherits all semantics from `skill.1`.
- **Dependencies:** Manpage `.so` include.
- **Integration role:** Alias documentation endpoint.
- **Risks/study notes:** Maintenance centralized in `skill.1`.

### `sources/base-system/procps/man/sysctl.8`
- **Purpose:** Documents runtime kernel parameter read/write via `/proc/sys`.
- **Important symbols/config:** Read/write keys, load files (`-p`), global load (`--system`), filtering (`-r`), listing modes (`-a/-N/-n`), compatibility aliases.
- **Dependencies:** Procfs and sysctl config hierarchy (`/etc/sysctl.d`, `/run/sysctl.d`, `/usr*/lib/sysctl.d`, `/etc/sysctl.conf`).
- **Integration role:** Operational interface for kernel tunables and boot/runtime policy application.
- **Risks/study notes:** Precedence and lexicographic ordering are subtle; deprecated/verboten keys are special-cased; `-o/-x` are no-ops for compatibility.

### `sources/base-system/procps/man/sysctl.conf.5`
- **Purpose:** Defines `procps` sysctl config file format and load order.
- **Important symbols/config:** `token=value`, comment/blank handling, leading `-` to ignore set failures, 4096-char value limit.
- **Dependencies:** `sysctl --system` loader behavior; distinction from `systemd-sysctl`.
- **Integration role:** Persistent kernel tuning spec consumed by procps `sysctl`.
- **Risks/study notes:** Explicit incompatibility warning: `systemd-sysctl` does not read `/etc/sysctl.conf`; deployment must align with active implementation.

### `sources/base-system/procps/man/tload.1`
- **Purpose:** Documents `tload` text-graph load-average display on a tty.
- **Important symbols/config:** Scale (`-s`), update delay (`-d`), optional target tty.
- **Dependencies:** `/proc/loadavg`, terminal output.
- **Integration role:** Lightweight visual monitor alternative to full `top`.
- **Risks/study notes:** `-d 0` disables alarm-based updates (known bug).

### `sources/base-system/procps/man/top.1`
- **Purpose:** Full reference for interactive `top` process monitor, including modes, fields, config files, filters, and keybindings.
- **Important symbols/config:** Extensive CLI options (`-b/-d/-n/-p/-u/-U/-w/...`), interactive toggles (`H`, `I`, `V`, `f`, `o/O`, etc.), alternate-display windows, rc files (`toprc`, `topdefaultrc`), inspect (`Y`) extensions.
- **Dependencies:** `/proc` metrics, terminal capabilities, optional system restrictions file `/etc/toprc`.
- **Integration role:** Primary real-time procps UI, integrates memory/cpu/task introspection and light process control (`kill`, `renice`).
- **Risks/study notes:** High complexity and mode interactions (full vs alternate display, filters, field visibility) can produce confusing output; secure mode disables critical commands; some features rely on manual rcfile editing conventions.

### `sources/base-system/procps/man/uptime.1`
- **Purpose:** Documents `uptime` header-style system runtime/load output.
- **Important symbols/config:** Container mode (`-c`), pretty/raw/since output (`-p/-r/-s`), env override `PROCPS_CONTAINER`.
- **Dependencies:** `/proc`, `/var/run/utmp`.
- **Integration role:** Minimal status command sharing semantics with `w` header.
- **Risks/study notes:** Load average interpretation is CPU-count sensitive and not normalized.

### `sources/base-system/procps/man/vmstat.8`
- **Purpose:** Documents `vmstat` for VM/process/IO/CPU statistics (snapshot or periodic).
- **Important symbols/config:** Delay/count sampling; mode switches (`-s/-m/-d/-D/-p`); units (`-S`), no-first (`-y`), timestamp (`-t`), wide output.
- **Dependencies:** `/proc` family including `/proc/slabinfo`; kernel version constraints for some disk/active-memory features.
- **Integration role:** Core low-overhead telemetry tool for performance diagnostics.
- **Risks/study notes:** First line is since-boot average unless `-y`; unit switch does not affect `bi/bo`; mount options like `subset=pid` can reduce visibility.

### `sources/base-system/procps/man/w.1`
- **Purpose:** Documents `w` for logged-in users and their active processes.
- **Important symbols/config:** Header suppression/short mode (`-h/-s`), terminal scanning mode (`-t`), container header (`-c`), IP/pid display (`-i/-p`), from-field toggle (`-f`), user filter operand.
- **Dependencies:** systemd sessions or utmp, `/proc`, terminal device scans (`/dev/tty*`, `/dev/pts/*`).
- **Integration role:** User-session activity view; shares uptime/load header style with `uptime`.
- **Risks/study notes:** `--terminal` can overcount users; idle time may be wrong for X/Wayland sessions; `--ip-addr` ignored on systemd platforms.

### `sources/base-system/procps/man/watch.1`
- **Purpose:** Documents `watch` for periodic fullscreen command execution with change tracking.
- **Important symbols/config:** Interval (`-n`, `WATCH_INTERVAL`), diff/change exits (`-d`, `-g`, `-q`), precise timing (`-p`), follow mode (`-f`), exec mode (`-x`), screenshot support (`-s` option and `s` key).
- **Dependencies:** Terminal sizing (`COLUMNS`, `LINES`), shell vs direct exec path.
- **Integration role:** Generic monitoring wrapper often used with procps commands (`ps`, `vmstat`, `uname`, etc.).
- **Risks/study notes:** POSIX option parsing stops at first non-option; follow mode is incompatible with output-tracking options; terminal resize can miss change-detection events.

