# Research: sources/base-system/util-linux/term-utils/scriptreplay.1.adoc

Source group: `group-009296-d4d944a919e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/term-utils/Makemodule.am`
- **Purpose:** Automake build wiring for term-utils binaries (`script`, `scriptreplay`, `scriptlive`, `agetty`, `setterm`, `mesg`, `wall`, `write`) plus manpages.
- **Important symbols/config:** `BUILD_*` feature gates, `*_SOURCES`, `*_LDADD`, `SUID_CFLAGS/LDFLAGS`, conditional `HAVE_SYSTEMD`, `HAVE_UTEMPTER`, `USE_TTY_GROUP`, install hooks for setgid `wall`/`write`.
- **Dependencies:** `libcommon.la`, `libcommon_logindefs.la`, `-lutil`, optional `SYSTEMD_LIBS`, `TINFO/NCURSES`, `utempter`.
- **Integration role:** Central policy point for which term-utils ship and with what privilege/linking model.
- **Risks/study notes:** Privilege-sensitive install hooks and SUID/SGID flags are high-impact; compare with `meson.build` to avoid build-system drift.

## `sources/base-system/util-linux/term-utils/agetty.8.adoc`
- **Purpose:** User/admin contract for `agetty` behavior and options.
- **Important symbols/config:** Documents options like `--autologin`, `--login-options`, `--reload`, issue-file resolution order, credentials, `LOGIN_PLAIN_PROMPT`.
- **Dependencies:** References `login(1)`, `login.defs(5)`, `utmp(5)`, systemd credentials, inotify/netlink behavior notes.
- **Integration role:** Defines expected runtime semantics used by init/systemd service units.
- **Risks/study notes:** Security notice around `--login-program/--login-options` is critical; also version-dependent issue file semantics (2.35–2.40 vs 2.41+).

## `sources/base-system/util-linux/term-utils/agetty.c`
- **Purpose:** Core getty implementation: tty setup, prompt/issue rendering, username capture, and `login` exec handoff.
- **Important symbols/config:** `struct options`, many `F_*` flags, `speedtab`, `parse_args`, `open_tty`, `termio_init/final`, `get_logname`, `eval_issue_file`, `load_credentials`.
- **Dependencies:** `termios`, `utmpx`, optional systemd (`sd-login`, credentials), optional netlink/inotify for `--reload`, optional plymouth, util-linux helpers (`ttyutils`, `logindefs`, `color-names`, `netaddrq`).
- **Integration role:** Login entrypoint for consoles/serial lines; bridges kernel tty state, utmp/wtmp accounting, and final auth program.
- **Risks/study notes:** Very security- and robustness-sensitive: tty ownership/modes, username sanitization, option parsing for login argv, race windows around tty reopen/vhangup, complex conditional behavior by platform/features.

## `sources/base-system/util-linux/term-utils/mesg.1.adoc`
- **Purpose:** Documents terminal message permission toggling (`mesg y/n`).
- **Important symbols/config:** Group-write semantics, verbose mode, exit codes, behavior when not on tty.
- **Dependencies:** `login.defs` (`TTYPERM`, `TTYGROUP`), related tools (`write`, `wall`, `talk`).
- **Integration role:** User-facing permission control complementing `wall/write`.
- **Risks/study notes:** Manpage explicitly notes modern behavior: group permission only (since 2.41), no “others writable” mode.

## `sources/base-system/util-linux/term-utils/mesg.c`
- **Purpose:** Implements `mesg` permission query/set logic.
- **Important symbols/config:** Exit constants (`IS_ALLOWED`, `IS_NOT_ALLOWED`, `MESG_EXIT_FAILURE`), `rpmatch` parsing, `--verbose`.
- **Dependencies:** `ttyutils` (`get_terminal_stdfd`), `ttyname`, `fchmod/fstat`, util-linux i18n/helpers.
- **Integration role:** Runtime permission toggle for current terminal device.
- **Risks/study notes:** Uses fallback `/proc/self/fd/<n>` path if `ttyname()` fails; writes only group bit on allow, clears group+other on deny.

## `sources/base-system/util-linux/term-utils/meson.build`
- **Purpose:** Meson source/manpage lists for term-utils targets.
- **Important symbols/config:** `*_sources`, `*_manadocs`, Linux-conditional `agetty_sources += netlink_files_c`.
- **Dependencies:** Shared source groups (`pty_session_c`, `monotonic_c`, `netlink_files_c`).
- **Integration role:** Meson counterpart to Automake module definitions.
- **Risks/study notes:** Does not encode all linking/install policy seen in Automake file; parity checks between build systems are needed.

## `sources/base-system/util-linux/term-utils/script-playutils.c`
- **Purpose:** Shared replay engine for `scriptreplay`/`scriptlive`: parse timing logs, map streams to data logs, emit replay data with delay normalization.
- **Important symbols/config:** `struct replay_setup`, `struct replay_step`, timing formats (`SIMPLE`/`MULTI`), `replay_get_next_step`, `replay_emit_step_data`, CR conversion modes.
- **Dependencies:** stdio/time APIs, util-linux helpers (`xalloc`, `strutils`, debug infra).
- **Integration role:** Core parser/dispatcher layer reused by two frontends.
- **Risks/study notes:** Parsing is strict and stateful; stream association/seek behavior is subtle; delay normalization (`div`, min/max) directly changes playback fidelity.

## `sources/base-system/util-linux/term-utils/script-playutils.h`
- **Purpose:** Public interface for replay utilities.
- **Important symbols/config:** Debug mask constants, CR mode enum, opaque `replay_setup/replay_step`, setup/step APIs.
- **Dependencies:** `debug.h`, `c.h`, `timeval`-using APIs.
- **Integration role:** Contract boundary used by `scriptreplay.c` and `scriptlive.c`.
- **Risks/study notes:** API design assumes caller-managed sequencing (`get_next_step` then `emit`), so misuse can desync logs.

## `sources/base-system/util-linux/term-utils/script.1.adoc`
- **Purpose:** Full behavior spec for `script` recording modes.
- **Important symbols/config:** Multi-stream logging (`--log-in/out/io`), timing formats (`classic` vs `advanced`), `--echo`, `--output-limit`, `--force`.
- **Dependencies:** `scriptreplay`, `scriptlive`, PTY/shell behavior.
- **Integration role:** Defines output artifacts consumed by replay/live tools.
- **Risks/study notes:** Explicit warning about logging sensitive input; notes non-interactive/pipe caveats and potential hangs.

## `sources/base-system/util-linux/term-utils/script.c`
- **Purpose:** PTY-based session recorder with raw/timing logs and optional multi-stream metadata/signals.
- **Important symbols/config:** `script_control`, `script_log`, formats (`RAW`, `TIMING_SIMPLE`, `TIMING_MULTI`), callbacks for PTY proxy, `--command` vs `--`.
- **Dependencies:** `pty-session` API, monotonic time, signalfd/signal helpers, optional `utempter`.
- **Integration role:** Producer of replayable artifacts for `scriptreplay/scriptlive`; central recorder implementation.
- **Risks/study notes:** Complex resource lifecycle (shared logs, callbacks, child status), output-limit termination path, link-follow safety (`--force`), and signal-driven termination behavior.

## `sources/base-system/util-linux/term-utils/scriptlive.1.adoc`
- **Purpose:** Documents `scriptlive`, which re-executes input typescript into a live shell with original pacing.
- **Important symbols/config:** Requires timing + stdin/IO logs; warns about executing arbitrary commands.
- **Dependencies:** `script` output format, shell selection rules.
- **Integration role:** “Active replay” tool complementing passive `scriptreplay`.
- **Risks/study notes:** High risk vs replay: executes commands, not just displays output.

## `sources/base-system/util-linux/term-utils/scriptlive.c`
- **Purpose:** Implements timed injection of recorded input into a PTY child shell/command.
- **Important symbols/config:** `process_next_step`, `mainloop_cb`, delay scheduling via `ul_pty_set_mainloop_time`, `replay_set_*` controls.
- **Dependencies:** `pty-session`, `script-playutils`, default shell selection, monotonic timing.
- **Integration role:** Runtime consumer of timing/input logs for deterministic-ish command re-execution.
- **Risks/study notes:** Uses `fdatasync` after emitted input; command execution safety depends entirely on log trust; timing/divisor/maxdelay alter behavior significantly.

## `sources/base-system/util-linux/term-utils/scriptreplay.1.adoc`
- **Purpose:** Documents non-executing playback of recorded session data.
- **Important symbols/config:** stream filtering (`--stream`), CR mode, divisor/maxdelay, summary mode, interactive key bindings.
- **Dependencies:** `script` timing/log files.
- **Integration role:** Primary inspection/replay tool for recorded sessions.
- **Risks/study notes:** Fidelity depends on terminal compatibility and chosen stream/CR mode.

## `sources/base-system/util-linux/term-utils/scriptreplay.c`
- **Purpose:** Implements interactive timed playback of logs to stdout.
- **Important symbols/config:** raw terminal handling (`setterm` helper), `replay_get_next_step`, pause/speed/step key controls, stream selection map (`I/O/S/H`).
- **Dependencies:** `script-playutils`, termios/fcntl/select/nanosleep.
- **Integration role:** Main frontend over replay utility library for read-only replay and session summary.
- **Risks/study notes:** Terminal mode restoration is critical; control-loop combines user input with timing waits, so edge cases around EINTR/nonblocking matter.

## `sources/base-system/util-linux/term-utils/setterm.1.adoc`
- **Purpose:** User-facing option reference for terminal capability control.
- **Important symbols/config:** broad option surface: rendering, tabs, blanking, power, console message level, snapshots.
- **Dependencies:** terminfo plus Linux virtual-console-specific ioctls.
- **Integration role:** Administrative/user tuning tool for terminal behavior.
- **Risks/study notes:** Warns about stdin/stdout redirection mismatch; many options are VC-only and hardware/driver dependent.

## `sources/base-system/util-linux/term-utils/setterm.c`
- **Purpose:** Implements capability emission and Linux VC ioctls for terminal state control.
- **Important symbols/config:** `setterm_control`, parsers (`parse_blank`, `parse_tabs`, color parsers), `perform_sequence`, `resizetty`, snapshot dump logic.
- **Dependencies:** terminfo (`setupterm`, `tigetstr`), Linux-specific ioctls (`TIOCLINUX`, VESA blanking), `klogctl`.
- **Integration role:** Execution engine behind `setterm` command-line interface.
- **Risks/study notes:** Large parser/state machine with many optional args and exclusivity rules; VC-only paths and raw tty probing add portability and correctness hazards.

## `sources/base-system/util-linux/term-utils/ttymsg.c`
- **Purpose:** Low-level helper to write broadcast messages to tty devices, with nonblocking handling and timeout-fork fallback.
- **Important symbols/config:** `ttymsg(iovec..., line, tmout)`, `_PATH_DEV` path construction, EWOULDBLOCK fork/alarm path.
- **Dependencies:** `writev`, `fcntl`, signals/alarm, util-linux pathnames/i18n.
- **Integration role:** Shared backend used by `wall` (and historically other daemons/tools) for per-tty delivery.
- **Risks/study notes:** Child-fork path for blocking writes is subtle; device path trust and partial iovec write logic are core correctness points.

## `sources/base-system/util-linux/term-utils/ttymsg.h`
- **Purpose:** Minimal header exposing `ttymsg()` API.
- **Important symbols/config:** single function declaration with `iovec`/timeout contract.
- **Dependencies:** requires consumers to include appropriate system headers for `struct iovec`.
- **Integration role:** Interface boundary between `ttymsg.c` and callers like `wall`.
- **Risks/study notes:** Tiny API but behavior includes forking/timeouts; callers must treat return string semantics correctly.

## `sources/base-system/util-linux/term-utils/wall.1.adoc`
- **Purpose:** Documents system-wide terminal broadcast command.
- **Important symbols/config:** `--nobanner`, `--timeout`, `--group`; permission/suid behavior notes.
- **Dependencies:** relies on tty message delivery stack and user/group/session accounting.
- **Integration role:** User/admin broadcast frontend likely backed by `ttymsg`.
- **Risks/study notes:** File-input restrictions under setuid/setgid for non-root are explicitly documented; timeout default is legacy and can affect UX/perf.

