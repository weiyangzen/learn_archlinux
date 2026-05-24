# Research: sources/base-system/util-linux/term-utils/write.1.adoc

Source group: `group-009297-da536324b949`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/term-utils/wall.c`

**Purpose**
- Implements `wall(1)`: broadcast a message to all logged-in users’ terminals, optionally filtered by group and with configurable write timeout.
- Builds a formatted broadcast buffer (banner + message body) and writes it to each target TTY.

**Important symbols / configuration**
- `TERM_WIDTH` (79): wrapping/layout width for banner and careful output.
- `WRITE_TIME_OUT` (300s): default per-terminal write timeout.
- `struct group_workspace`: caches target GID + supplementary groups buffer for `-g/--group`.
- `main()`: parses `-n`, `-t`, `-g`; builds message with `makemsg`; discovers TTYs via systemd sessions and/or utmp; sends with `ttymsg()`.
- `makemsg()`: creates final message in `open_memstream`, handles banner suppression, file/stdin/argv input paths, and sanitizing output via `fputs_careful()`.
- `is_gr_member()`: group membership check using `getpwnam` + `getgrouplist`.

**Dependencies**
- libc/system: `utmpx`, `getopt_long`, `grp/pwd`, `open_memstream`, `ttyname`, `getline`.
- Optional systemd path: `sd_get_sessions`, `sd_session_get_username`, `sd_session_get_tty` behind `USE_SYSTEMD`.
- util-linux internals: `ttymsg.h`, `strv.h`, `carefulputc.h`, `pwdutils.h`, `fileutils.h`, `timeutils.h`, `xalloc.h`, `strutils.h`, `nls.h`.

**Integration role**
- Terminal broadcast utility paired with user-to-user `write(1)`.
- Uses util-linux shared safety/i18n/output infrastructure (`err*`, NLS, careful character handling).
- Session discovery is hybrid: systemd first (if available), then utmp fallback/merge with de-dup (`ttys` string vector).

**Risks / edge cases**
- Group list sizing assumes `_SC_NGROUPS_MAX`; hard-fails if `getgrouplist` reports overflow.
- Reads named file only when safe; blocks privileged-exec file reads for non-root (`is_privileged_execution()`).
- Depends on utmp/session correctness; stale entries or atypical session setups may affect recipients.
- Per-TTY write failures are warning-only (`warnx`), so partial delivery is possible without nonzero exit.

**Study notes**
- Good example of dual session backends (systemd + utmp) and duplicate suppression strategy.
- `fputs_careful()` usage is central for terminal-safe rendering.
- Banner behavior (`--nobanner` root-only) is policy encoded in CLI parsing, not in `makemsg()`.

---

## `sources/base-system/util-linux/term-utils/write.1.adoc`

**Purpose**
- Man page source for `write(1)` documenting interactive one-to-one terminal messaging behavior and usage conventions.

**Important symbols / configuration**
- AsciiDoc manpage metadata: `:man manual: User Commands`, `:man source: util-linux {release-version}`, `:command: write`.
- Synopsis: `write user [ttyname]`.
- Includes shared util-linux docs fragments: `man-common/help-version.adoc`, bugreports/footer/translation includes.

**Dependencies**
- Built by util-linux documentation toolchain (AsciiDoc + po4a/i18n workflow hints in header comments).
- Describes runtime relation to `mesg(1)`, `talk(1)`, `who(1)`.

**Integration role**
- User-facing contract for `write.c` behavior: greeting format, EOF termination, terminal selection by shortest idle, and message permission model.

**Risks / gaps**
- Potential drift risk: doc says terminal selection prefers shortest idle time; implementation in `write.c` selects by most recent access time (`st_atime` max), which should be equivalent only if “least idle” semantics hold and `atime` behavior is reliable.
- No options beyond help/version documented, matching code.

**Study notes**
- Useful baseline for validating `write.c` UX decisions and historical protocol strings (`-o`, `oo`).

---

## `sources/base-system/util-linux/term-utils/write.c`

**Purpose**
- Implements `write(1)`: send live input from sender terminal to a target user terminal, with checks for login presence and message permissions.

**Important symbols / configuration**
- `struct write_control`: central state (src identity/tty, destination login/tty).
- `check_tty()`: validates destination/source tty device, writeability policy (`root` bypass, otherwise group + `S_IWGRP`).
- `check_utmp()`: verifies `<user,tty>` pair exists (systemd sessions first, utmp fallback).
- `search_utmp()`: auto-selects destination tty when tty not specified; skips message-disabled ttys for non-root, avoids writing to self unless only option.
- `do_write()`: reopens stdout to destination tty, prints greeting, relays stdin with `fputs_careful()`, handles `SIGINT/SIGHUP`, prints `EOF`.
- `signal_received`: `sig_atomic_t` flag to break relay loop safely.

**Dependencies**
- libc/system: `utmpx`, `stat`, `sigaction`, `getline`, `getlogin/getpwuid`, tty path ops.
- Optional systemd: session enumeration and tty/user lookups.
- util-linux internals: `ttyutils.h` (`get_terminal_name`), `carefulputc.h`, `xalloc.h`, `strutils.h`, `nls.h`, `closestream.h`.

**Integration role**
- Companion to `mesg(1)` policy: respects recipient message-disable for non-root.
- Uses shared util-linux i18n/error/output conventions.
- Relies on system session/accounting data sources to map user to active terminals.

**Risks / edge cases**
- TTY permission check enforces effective GID match to tty group for non-root; unusual privilege/group setups can cause explicit failure.
- Session/accounting inconsistencies (systemd vs utmp) can produce false negatives/positives on login detection.
- Auto-target heuristic based on `st_atime`; if mount options suppress/relax atime updates, “best tty” choice may degrade.
- Writes via `freopen` to destination tty; failures are fatal once session starts.

**Study notes**
- Clear separation of concerns: discover/validate target before opening destination tty.
- Hybrid backend pattern mirrors `wall.c`; useful for studying util-linux portability across init/session systems.
- Signal handling is minimal and robust (flag only), avoiding unsafe work in handler.

