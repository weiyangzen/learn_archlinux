# Research: sources/base-system/procps/src/watch.c

Source group: `group-004387-e3ee66f0964d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/procps/src/w.c`

**Purpose**
- Implements `w(1)`: shows logged-in users, terminal/session, idle time, CPU usage (`JCPU`/`PCPU`), and current command (`WHAT`).
- Supports two data acquisition paths: systemd/elogind session APIs (when enabled) and traditional utmp/utmpx.

**Important Symbols / Configuration**
- Global behavior flags: `ignoreuser` (`-u`), `oldstyle` (`-o`).
- Compile-time gates:
  - `WITH_SYSTEMD` / `WITH_ELOGIND` + `HAVE_SD_SESSION_GET_LEADER` for session-based discovery.
  - `HAVE_UTMPX_H` for utmpx ABI.
  - `W_SHOWFROM` controls default `FROM` visibility.
- Key runtime options:
  - `-t` terminal-scan mode (process-table driven; bypasses session list style).
  - `-i` print IPs, `-p` include PIDs in WHAT, `-c` container uptime.
- Env config:
  - `PROCPS_USERLEN`, `PROCPS_FROMLEN`, `COLUMNS`.

**Dependencies**
- procps-ng internals: `pids.h` (`procps_pids_*`), `stat.h` (`procps_stat_*`), uptime helpers (`procps_uptime`, `procps_container_uptime`, `procps_uptime_snprint`), hertz (`procps_hertz_get`).
- OS/session sources:
  - utmp/utmpx (`getut*` family), passwd DB (`getpwnam`, `getpwuid`), `/dev` stats for idle.
  - optional `sd-login` APIs (`sd_get_sessions`, `sd_session_get_*`, `sd_pid_get_session`).
- Networking: `inet_ntop` for IPv4/IPv6 formatting.

**Integration Role**
- CLI frontend for procps process/session metadata.
- Bridges session identity (systemd/utmp), terminal device lookup, and process accounting into one report line per user session/TTY.
- `term_mode` (`-t`) provides an alternate integration path: aggregate directly by process TTY, then infer user/session details.

**Risks / Edge Cases**
- Heavy reliance on `strncpy` with manual null-termination; mostly handled, but truncation can silently alter display/identity strings.
- `get_session_tty` utmp branch checks `tty[i]` before initialization intent is subtle; logic still sets/terminates but easy to misread/maintain.
- Uses `localtime` static storage (fine single-threaded, not thread-safe if reused elsewhere).
- Potential stale session filtering: drops entries when leader/login proc not found (`find_best_proc` returns 0), possibly hiding anomalous states.
- Device-id and `/dev/*` probing may fail in unusual namespace/container setups, producing blank/unknown fields.

**Study Notes**
- Core algorithmic center: `find_best_proc` (selects best foreground/user process and accumulates `jcpu`).
- Read alongside `procps_pids_reap` data model to confirm semantics of `PIDS_TICS_BEGAN`, `PIDS_TICS_ALL`, `PIDS_TTY`.
- Session fallback order matters for correctness:
  1. systemd session APIs,
  2. utmp line/pid,
  3. process-tree inference.
- `print_from` + `print_display_or_interface` contains nuanced IPv6/display parsing worth targeted tests.

---

## `sources/base-system/procps/src/watch.c`

**Purpose**
- Implements `watch(1)`: repeatedly executes a command, renders fullscreen output via ncurses, optionally highlights diffs, handles color escapes, and supports exit-on-change/stability conditions.

**Important Symbols / Configuration**
- Feature bitmask `flags`:
  - Display/control: `WATCH_COLOR`, `WATCH_NOWRAP`, `WATCH_NOTITLE`, `WATCH_FOLLOW`.
  - Change logic: `WATCH_DIFF`, `WATCH_CUMUL`, `WATCH_CHGEXIT`, `WATCH_EQUEXIT`.
  - Execution flow: `WATCH_EXEC`, `WATCH_ERREXIT`, `WATCH_PRECISE`, `WATCH_NORERUN`, `WATCH_BEEP`.
- Build-time switches:
  - `WITH_WATCH8BIT` wide-char path with extended color/pair APIs.
  - `WITH_COLORWATCH` default color enabled.
  - `FORCE_8BIT` printability override.
- Timing type: `watch_usec_t` (`uf64`) with monotonic clock where available.

**Dependencies**
- ncurses / ncursesw windowing and attributes APIs.
- procps utility libs: argument parsing helpers (`strtol_or_err`, `strtod_nol_or_err`), alloc wrappers (`xmalloc`, `xrealloc`), i18n.
- POSIX process/IO primitives: `pipe`, `fork`, `dup2`, `waitpid`, `select`, `fcntl`, signals.
- Shell execution path (`system`) unless `-x` direct `execvp`.

**Integration Role**
- Terminal UI executor loop:
  1. Build command string / argv handling.
  2. Spawn command, capture merged stdout+stderr via pipe.
  3. Parse stream (ANSI, tabs, printable chars), render to `mainwin`.
  4. Detect visual changes for `-d/-g/-q`.
  5. Handle input (`q`, space, `s` screenshot), resize, and interval scheduling.
- Screenshot subsystem writes visible window content to timestamped files in `shotsdir`.

**Risks / Edge Cases**
- ANSI parser is intentionally partial (SGR-focused); unsupported/invalid sequences are ignored or parsing stops, which may desync styling expectations.
- Child stdin remains inherited; interactive commands can hang waiting for input (comment acknowledges this).
- `WATCH_FOLLOW` conflicts with diff/change options and is explicitly rejected, but behavior complexity remains high around resize + change detection.
- Change detection with wide/combining chars is sophisticated but delicate; regressions likely if ncurses behavior differs by version/locale.
- Resource/error handling is mostly robust, but mixed `assert` + runtime paths means some assumptions only checked in debug builds.

**Study Notes**
- Key rendering/change path: `run_command` + `display_char` + `my_clrtoeol/my_clrtobot`.
- For behavior auditing, test matrix should include:
  - wide chars/combining marks,
  - ANSI 8/16/256 color SGR,
  - resize during run,
  - `-d`, `-g`, `-q`, `-f`, `-p` interactions.
- Timing semantics split:
  - normal mode waits after completion,
  - `-p` uses precise interval anchored to command start time.

