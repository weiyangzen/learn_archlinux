# Research: sources/base-system/procps/src/hugetop.c

Source group: `group-004386-ff799e2c8589`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/procps/src/free.c`
- **Purpose:** Implements `free(1)`: reports RAM/swap usage from `/proc/meminfo`, with unit scaling, repeat mode, total/committed/lohi variants, and single-line mode.
- **Important symbols/config:**  
  `FREE_*` bitflags drive output modes; `commandline_arguments` stores exponent/repeat settings; `check_unit_set()` enforces mutually exclusive unit flags; `print_head_col()` handles i18n width-aware header alignment.
- **Dependencies:** `meminfo.h` (`procps_meminfo_new`, `MEMINFO_GET`), `units.h` (`scale_size`), `strutils.h` parsing helpers, gettext/NLS, standard `/proc/meminfo`.
- **Integration role:** Canonical procps memory snapshot CLI, sharing common procps error/reporting and locale behavior.
- **Risks:**  
  `repeat_interval` is `float` in microseconds then passed to `usleep`, so precision/overflow behavior can be platform-sensitive; repeated formatting calls rely on `scale_size` static-buffer semantics (carefully avoided in some tools, not here).
- **Study notes:** Compare `-L` fast single-line output path vs full table path; note how `-w`, `-l`, `-t`, `-v` only affect full-table mode.

## `sources/base-system/procps/src/hugetop.c`
- **Purpose:** Interactive ncurses viewer for hugepage usage (system summary + per-process huge TLB usage).
- **Important symbols/config:**  
  `hg_state`/`nodes_hg_states` model per-NUMA hugepage pools; `Items[]` requests hugepage-related process fields from `pids.h`; key toggles: `n` (NUMA split), `H` (human), `q` quit.
- **Dependencies:** `/sys/devices/system/node/*/hugepages`, `/proc/meminfo`, `pids.h`, `meminfo.h`, `units.h`, ncurses/termios/signal/select.
- **Integration role:** Newer procps diagnostic tool combining sysfs hugepage inventory with per-task smaps-derived counters.
- **Risks:**  
  `hg_state_cmp()` returns boolean (`0/1`) instead of negative/zero/positive, so `qsort` ordering can be incorrect; assumes per-node state arrays align by index when aggregating non-NUMA output.
- **Study notes:** `PRINT_line` macro abstracts tty vs one-shot mode; process list intentionally omits zero-hugepage tasks.

## `sources/base-system/procps/src/kill.c`
- **Purpose:** procps `kill(1)` implementation with signal-name conversion, listing modes, and optional `sigqueue` payload.
- **Important symbols/config:**  
  `execute_kill()` switches between `kill` and `sigqueue`; `skill_sig_option()` supports `-SIG` shorthand; `-l/-L/-s/-q` are primary behavior switches.
- **Dependencies:** `signals.h` helpers (`signal_name_to_number`, `strtosig`, printers), `strutils.h`, gettext.
- **Integration role:** Basic signal-sending frontend aligned with procps signal parsing utilities.
- **Risks:** In `case '?'` digit-option path, success/failure handling is inverted (`if (!execute_kill) exitvalue = EXIT_FAILURE`), likely a logic bug.
- **Study notes:** `opterr=0` is deliberate to handle negative-number ambiguity (`-9`, `-123`).

## `sources/base-system/procps/src/pgrep.c`
- **Purpose:** Unified engine for `pgrep`, `pkill`, and optionally `pidwait`; filters processes by many criteria, then prints, signals, or waits.
- **Important symbols/config:**  
  Large global option state (`opt_*`), `Items[]` pulls broad process metadata, `select_procs()` is core filter/match pipeline, `execute_kill()` prefers pidfd signal path with fallbacks.
- **Dependencies:** `pids.h`, `signals.h`, regex, NSS (`pwd/grp`), namespace helpers (`procps_ns_*`), pidfd/process_mrelease syscalls, optional epoll for `pidwait`.
- **Integration role:** One of procps’ most feature-rich selectors; reused logic across three commands via `prog_mode`.
- **Risks:**  
  `parse_opts()` has a suspicious `case NS_OPTION`/`case 'r'` fall-through structure (likely bug-prone); high complexity/global mutable state increases maintenance risk; many platform-conditional syscall paths.
- **Study notes:** Shell quoting path (`-Q`) is carefully implemented to avoid realloc churn; `-n/-o/-v` mutual exclusions are enforced early.

## `sources/base-system/procps/src/pidof.c`
- **Purpose:** Finds PIDs by program name, with script/root/worker/thread handling and omit lists.
- **Important symbols/config:**  
  Global match/output flags (`opt_*`), `select_procs()` matches against argv0, `/proc/<pid>/exe`, optional script arg1; omit parsing supports `%PPID` legacy token.
- **Dependencies:** `pids.h`, `/proc/<pid>/{root,exe}` symlinks, `xalloc`, gettext.
- **Integration role:** Compatibility-oriented `pidof(1)` implementation inside procps suite.
- **Risks:** Matching heuristics are broad and may produce surprising positives/negatives (setproctitle/login shells/scripts); global state requires careful reset across multiple program arguments.
- **Study notes:** Output order is reverse of collection (`for i = proc_count-1 ...`), matching traditional `pidof` style.

## `sources/base-system/procps/src/pmap.c`
- **Purpose:** Displays process memory maps in normal, extended (`-x`), very extended (`-X/-XX`), device, and config-driven modes.
- **Important symbols/config:**  
  `mapping_name()` labeling logic (`[stack]`, `[anon]`, SYSV shmid); two linked lists for smaps fields/config; rc features (`-c/-C/-n/-N`) and address-range filter (`-A`).
- **Dependencies:** `pids.h` metadata, `/proc/<pid>/{maps,smaps}`, SysV shm APIs for shm minor detection, locale/NLS.
- **Integration role:** Deep memory-map inspection tool bridging kernel map/smaps formats and user-friendly tables.
- **Risks:** Complex two-pass smaps parser and dynamic column model are brittle against kernel format changes; lots of global mutable formatting state.
- **Study notes:** `-X` hides “unimportant” fields while `-XX` shows all kernel-reported smaps fields; rc parsing toggles displayed fields and path behavior.

## `sources/base-system/procps/src/pwdx.c`
- **Purpose:** Prints current working directory of one or more PIDs by resolving `/proc/<pid>/cwd`.
- **Important symbols/config:**  
  `check_pid_argument()` accepts `PID` or `/proc/PID`; dynamic `readlink` buffer growth loop.
- **Dependencies:** `/proc`, `xalloc`, gettext/fileutils.
- **Integration role:** Minimal procfs utility with standard procps CLI/help/version conventions.
- **Risks:** Invalid argument in any position aborts immediately (`errx`), so mixed valid/invalid inputs don’t partially continue.
- **Study notes:** Converts `ENOENT` errors to `ESRCH` user-facing semantics for missing process.

## `sources/base-system/procps/src/skill.c`
- **Purpose:** Implements `skill` (signal selected processes) and `snice` (renice selected processes) with selectors by pid/user/tty/cmd/namespace.
- **Important symbols/config:**  
  `run_time_conf_t` behavior flags; ENLIST macro builds selector arrays; `scan_procs()` applies selector conjunction and dispatches `nice_or_kill()`.
- **Dependencies:** `pids.h`, `signals.h`, namespace helpers, passwd/tty metadata, `rpmatch` for interactive confirmation.
- **Integration role:** Legacy-style targeted process control tool distinct from `pkill`/`pgrep` UX.
- **Risks:** Heavy global state and selector arrays; namespace + selector interactions rely on strict parsing; potential portability edge in `#ifdef __CYGWIN__` path references.
- **Study notes:** `-n` “no-action” forces harmless signal `0`, effectively dry-run listing when combined with matching criteria.

## `sources/base-system/procps/src/slabtop.c`
- **Purpose:** Interactive slab cache monitor (ncurses), with sortable views and summary stats.
- **Important symbols/config:**  
  `Sort_item`/`Sort_Order`, `set_sort_stuff()` key mapping, `Node_items`/`Relative_node` define displayed metrics; `PRINT_line` dual-mode output.
- **Dependencies:** `slabinfo.h` APIs (`reap`, `sort`, summary select), ncurses/signal/termios, `units.h`.
- **Integration role:** Top-like kernel slab observability frontend in procps.
- **Risks:** UI behavior depends on terminal state/signals; limited input validation for interactive sort keys (unknown keys silently keep defaults).
- **Study notes:** Summary derives utilization percentages and min/avg/max object sizes, then detail table sorted per current criterion.

## `sources/base-system/procps/src/sysctl.c`
- **Purpose:** Reads/writes kernel sysctl keys; supports single key ops, `-a` tree walk, preload files, and system-wide `.d` application.
- **Important symbols/config:**  
  `SysctlSetting` + `SettingList` store parsed settings; `parse_setting_line()` supports ignore-failure (`-key=value`) and glob excludes (`-glob.pattern`); `WriteSetting()` handles dry-run/quiet/name-only output modes.
- **Dependencies:** `/proc/sys`, `glob`, regex/fnmatch, `fprocopen` wrapper, config directories (`/etc`, `/run`, `/usr/lib`, etc.).
- **Integration role:** Central procps sysctl implementation compatible with mixed distro config layering.
- **Risks:** Complex semantics around glob override/exclude ordering; path safety depends on `realpath` and `/proc/sys` checks; memory cleanup is incomplete in this snippet.
- **Study notes:** “Verboten” keys (e.g., `stat_refresh`) are intentionally skipped to avoid side effects during `-a` traversal.

## `sources/base-system/procps/src/tload.c`
- **Purpose:** Terminal load-average graph (`xload`-style) rendering directly to tty.
- **Important symbols/config:**  
  `setsize()` handles resize and screen buffer reallocation; alarm-driven refresh loop with `pause()`; optional fixed scale via `-s`.
- **Dependencies:** `procps_loadavg` (`misc.h`), tty ioctls/signals, raw terminal writes.
- **Integration role:** Lightweight visual load monitor in text terminals.
- **Risks:** Old-style signal/alarm loop and `setjmp/longjmp` resize path can be fragile; direct escape-sequence writes assume VT-compatible terminal.
- **Study notes:** Autoscaling halves `scale_fact` when bars overflow and gradually drifts upward for readability.

## `sources/base-system/procps/src/uptime.c`
- **Purpose:** Prints uptime in formatted, pretty, raw, or “since” timestamp modes; optional container uptime.
- **Important symbols/config:**  
  `get_uptime_secs(container_mode)` selects host vs container source; `print_uptime_raw()` outputs epoch/uptime/users/load tuple.
- **Dependencies:** `procps_uptime`, `procps_container_uptime`, `procps_users`, `procps_loadavg`, `procps_uptime_snprint`.
- **Integration role:** Standard uptime frontend with container-awareness via env (`PROCPS_CONTAINER`) and `-c`.
- **Risks:** Raw mode always uses system uptime path (not container-specific), which may surprise users expecting `-c` to affect all output modes.
- **Study notes:** `--since` computes boot/start time via current wall clock minus uptime seconds.

## `sources/base-system/procps/src/vmstat.c`
- **Purpose:** Multi-mode `vmstat(8)` implementation: default VM loop, summary stats, disk stats/sum, partition stats, slab stats.
- **Important symbols/config:**  
  `statMode` bit flags select mode; `fields[]` defines default/wide column widths; `new_format()` drives periodic sampling and delta computations; `-S` unit conversion controls memory display base.
- **Dependencies:** `stat.h`, `vmstat.h`, `meminfo.h`, `diskstats.h`, `slabinfo.h`, `misc.h` (uptime/load helpers), terminal size ioctls.
- **Integration role:** Aggregates multiple procps library subsystems into a single legacy-compatible reporting tool.
- **Risks:** Mode handling via exact `switch(statMode)` means many flag combinations are invalid/ambiguous; CPU delta math includes debt workaround for backward idle ticks (kernel timing quirks).
- **Study notes:** `-y` skips first “since boot” line; header redisplay cadence depends on terminal height unless `-n` is set.

