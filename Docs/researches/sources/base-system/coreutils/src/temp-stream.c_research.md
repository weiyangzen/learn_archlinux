# Research: sources/base-system/coreutils/src/temp-stream.c

Source group: `group-001166-cefa356209cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/src/tail.c`
- **Purpose:** Implements `tail` for lines/bytes from end or start, plus `-f` follow behavior with polling or inotify.
- **Important symbols/config:**
  - `struct File_spec` tracks per-file fd/state (`mtime`, inode/dev, `read_pos`, `ignore`, `remote`, inotify watch ids).
  - Modes: `Follow_descriptor` vs `Follow_name`; `DEFAULT_MAX_N_UNCHANGED_STATS_BETWEEN_OPENS`.
  - Hidden test/debug flags: `--debug`, `--disable-inotify`, `--presume-input-pipe`.
- **Dependencies:** heavy gnulib/coreutils infra (`iopoll`, `xnanosleep`, `xdectoint`, `stat-time`, `isapipe`, `issymlink`, `hash`, Linux `fstatfs` locality checks, optional inotify).
- **Integration role:** Core streaming primitive in base system; robust log-following semantics across rotations, truncation, symlink/remote FS constraints, and pipeline liveness.
- **Risks:**
  - Complex race windows around rotate/recreate and inotify watch replacement.
  - Heuristic truncation detection may miss truncate+rewrite patterns.
  - Behavior differs by FS/locality and compile-time features (`HAVE_INOTIFY`, Linux-only remote checks).
- **Study notes:** Focus first on `tail_file` -> (`tail_lines`/`tail_bytes`) -> `tail_forever`/`tail_forever_inotify`; then option parsing and `recheck()` state transitions.

## `sources/base-system/coreutils/src/tee.c`
- **Purpose:** `tee` copies stdin to stdout and files, with configurable output-error policy.
- **Important symbols/config:**
  - `enum output_error` controls EPIPE/non-EPIPE handling (`warn`, `warn-nopipe`, `exit`, `exit-nopipe`).
  - `tee_files()` maintains descriptor array including stdout at index 0.
  - `pipe_check` uses `iopoll` to proactively detect broken pipes.
- **Dependencies:** `iopoll`, `write_wait`, `xset_binary_mode`, `argmatch`, `fadvise`.
- **Integration role:** Reliable fan-out in shell pipelines; supports POSIX no-operand behavior.
- **Risks:**
  - Output-policy subtleties can change pipeline exit behavior significantly.
  - Open failures are per-output and non-fatal unless strict mode selected.
- **Study notes:** Trace `fail_output()` and its interaction with `output_error` modes.

## `sources/base-system/coreutils/src/temp-stream.c`
- **Purpose:** Reusable process-local temp `FILE*` backed by `mkstemp`, honoring `$TMPDIR`.
- **Important symbols/config:**
  - `temp_stream(FILE **fp, char **file_name)` returns same stream/name each call, rewound+truncated.
  - `DONT_UNLINK_WHILE_OPEN` branch for Windows/DOS keeps file until `atexit`.
- **Dependencies:** `tmpdir` `path_search`, `mkstemp`, `fdopen`, `ftruncate`.
- **Integration role:** Utility for commands needing seekable temporary stream from non-seekable input.
- **Risks:** Documented cleanup race (signal between create and unlink); `atexit` strategy on DOS/Windows is fragile.
- **Study notes:** Check callers that assume anonymity or durability of returned temp file path.

## `sources/base-system/coreutils/src/temp-stream.h`
- **Purpose:** Declares `temp_stream`.
- **Integration role:** Small interface boundary for temp-stream utility.
- **Risks:** Contract implies static singleton stream; callers must not assume independent streams.

## `sources/base-system/coreutils/src/term-sig.h`
- **Purpose:** Shared list of terminating/fatal signals (`term_sig[]`) used by timeout-style cleanup logic.
- **Important symbols/config:** Includes common termination, pipe/user, and optional platform signals (`SIGXCPU`, `SIGPWR`, etc.).
- **Integration role:** Centralizes which signals should trigger propagation/cleanup in process-monitor tools.
- **Risks:** Header-level `static` array duplicates per translation unit; signal availability is platform-conditional.

## `sources/base-system/coreutils/src/termios.c`
- **Purpose:** Preprocessor probe unit to expose `termios.h` `Bxxx` constants for build-time extraction.
- **Important symbols/config:** Optional `_XOPEN_SOURCE` via `TERMIOS_NEEDS_XOPEN_SOURCE`.
- **Integration role:** Build-system helper, not end-user runtime logic.
- **Risks:** Depends on toolchain preprocessor capabilities and platform header quirks.

## `sources/base-system/coreutils/src/test.c`
- **Purpose:** Implements `test` / `[` expression evaluator (standalone build configured here).
- **Important symbols/config:**
  - Recursive-descent/precedence parser: `term`/`and`/`or`/`expr`, plus POSIX fast paths (`one_argument`/`two_arguments`/`three_arguments`).
  - Unary/binary operator dispatch (`binop`, `unary_operator`, `binary_operator`).
  - Exit codes: true/false/failure (`0/1/2` semantics).
- **Dependencies:** file stat/time helpers, `issymlink`, numeric compare (`strintcmp`), locale `strcoll`.
- **Integration role:** Shell-compatible conditional primitive with many filesystem predicates.
- **Risks:** Grammar ambiguity around `-a`/`-o` preserved for compatibility; error paths depend on argument position state.
- **Study notes:** Best entry is `main` -> `posixtest`; then inspect `term()` precedence and operator recognition.

## `sources/base-system/coreutils/src/timeout.c`
- **Purpose:** Runs a command with duration limits; sends configurable signal on timeout, optional follow-up `SIGKILL`.
- **Important symbols/config:**
  - Timers via `timer_settime`/`setitimer`/`alarm` fallback.
  - Signal orchestration: `install_cleanup`, `block_cleanup_and_chld`, `cleanup`.
  - Exit mapping: timed out `124`, internal `125`, invoke errors `126/127`, etc.
- **Dependencies:** `operand2sig`, `sig2str`, `term-sig.h`, process groups, `waitpid`, optional `prctl`, `setrlimit`.
- **Integration role:** Core scripting safety primitive; robustly supervises child process groups.
- **Risks:**
  - Signal/process-group races are carefully handled but still subtle under heavy signal load.
  - `--foreground` changes kill scope (children may escape timeout group behavior).
- **Study notes:** Understand mask/blocking strategy around `waitpid` + `sigsuspend`; that is the correctness core.

## `sources/base-system/coreutils/src/touch.c`
- **Purpose:** Updates atime/mtime and optionally creates files.
- **Important symbols/config:**
  - `change_times` bitmask (`CH_ATIME`, `CH_MTIME`), `--time`, `-a/-m`.
  - Time sources: now, `-d`, `-t`, `-r` reference; `UTIME_NOW`/`UTIME_OMIT`.
  - `no_dereference` (`-h`) uses `AT_SYMLINK_NOFOLLOW`.
- **Dependencies:** `parse-datetime`, `posixtm`, `utimens` wrappers (`fdutimensat`), `fd_reopen`.
- **Integration role:** Timestamp mutation tool with POSIX and GNU compatibility edge handling.
- **Risks:** Complex compatibility paths (obsolete date forms, `-d now` optimization, directory/open errno handling).
- **Study notes:** Main decision point is how `newtime[]` and `amtime_now` are chosen before per-file `touch()`.

## `sources/base-system/coreutils/src/tr.c`
- **Purpose:** Implements `tr` translate/delete/squeeze with POSIX bracket syntax parsing.
- **Important symbols/config:**
  - Parsed spec model: `Spec_list`, `List_element` types (`RE_RANGE`, `RE_CHAR_CLASS`, `RE_REPEATED_CHAR`, etc.).
  - Execution paths: translation table `xlate[]`, delete set `in_delete_set[]`, squeeze set `in_squeeze_set[]`.
  - Options: `-c/-C`, `-d`, `-s`, `-t`, plus undocumented `-A` locale tweak.
- **Dependencies:** locale ctype APIs, `xstrtoumax`, gnulib memory/error helpers, binary I/O.
- **Integration role:** Byte-oriented text transform primitive used heavily in scripts/pipelines.
- **Risks:**
  - Locale-dependent class/range behavior.
  - Complex validation rules for class alignment and complement translation.
  - Ambiguous octal escape handling emits warnings and may surprise users.
- **Study notes:** Read in phases: parse (`unquote`/`build_spec_list`) -> validate -> runtime filter (`read_and_xlate`/`squeeze_filter`).

## `sources/base-system/coreutils/src/true.c`
- **Purpose:** `true`/`false` minimal utility controlled by compile-time `EXIT_STATUS`.
- **Important symbols/config:** `PROGRAM_NAME` and behavior switch based on `EXIT_STATUS`.
- **Dependencies:** coreutils localization/version/help scaffolding.
- **Integration role:** canonical shell utilities with expected option exceptions (`--help`, `--version` only when sole arg).
- **Risks:** GNU-specific help/version can cause write-failure exits in unusual pipeline/error cases.

## `sources/base-system/coreutils/src/truncate.c`
- **Purpose:** Truncates/extends files to absolute or relative sizes.
- **Important symbols/config:**
  - `rel_mode_t`: absolute, `+/-`, min/max (`</>`), round down/up (`/`/`%`).
  - Optional `--reference` base size; optional `--io-blocks`.
  - Core worker: `do_ftruncate`.
- **Dependencies:** `xdectoimax`, `stat-size` (`usable_st_size`, `STP_BLKSIZE`), `ftruncate`.
- **Integration role:** storage/file-shaping tool with GNU extensions over BSD baseline.
- **Risks:** Overflow/rounding edge cases; non-regular file size probing fallback via `lseek`.
- **Study notes:** Validate CLI constraints first (`--size`/`--reference` interactions), then inspect `do_ftruncate` math.

## `sources/base-system/coreutils/src/tsort.c`
- **Purpose:** Topological sort from token pairs (partial order edges).
- **Important symbols/config:**
  - Uses AVL tree (`search_item`) for unique node storage.
  - Kahn-like algorithm queue via `head/zeros`; predecessor count in `item.count`.
  - Cycle reporting/breaking with `detect_loop`.
- **Dependencies:** `readtokens`, `fadvise`, custom tree traversal utilities.
- **Integration role:** dependency ordering tool for build/data pipelines.
- **Risks:** Loop detection intentionally breaks one relation to continue; reports one or more cycles heuristically, not canonical SCC output.
- **Study notes:** Map Knuth references in comments to code blocks (`T1..T8`, `A1..A10`) for easier reasoning.

## `sources/base-system/coreutils/src/tty.c`
- **Purpose:** Prints terminal name for stdin or reports non-tty via status.
- **Important symbols/config:** statuses include not-tty(1), usage(2), write error(3), ttyname failure(4); `-s/--silent`.
- **Dependencies:** `isatty`, `ttyname`, coreutils error/usage framework.
- **Integration role:** scripting utility for tty detection with POSIX-like silent mode.
- **Risks:** Distinguishes `isatty` true + `ttyname` failure as a separate hard error path.

## `sources/base-system/coreutils/src/uname-arch.c`
- **Purpose:** Tiny mode selector: sets `uname_mode = UNAME_ARCH`.
- **Integration role:** Builds `arch` frontend from shared `uname.c` logic.

## `sources/base-system/coreutils/src/uname-uname.c`
- **Purpose:** Tiny mode selector: sets `uname_mode = UNAME_UNAME`.
- **Integration role:** Builds `uname` frontend from shared `uname.c` logic.

## `sources/base-system/coreutils/src/uname.c`
- **Purpose:** Shared implementation for `uname` and `arch`.
- **Important symbols/config:**
  - Bitmask-driven output (`PRINT_*`) and `decode_switches`.
  - OS/platform probes: `uname(2)`, optional `sysinfo`, optional `sysctl`.
  - Apple-specific env override hooks (`UNAME_SYSNAME`, etc.) via `print_element_env`.
- **Dependencies:** `<sys/utsname.h>`, optional system-specific APIs, `uname_mode` from wrapper TU.
- **Integration role:** portable system identity reporting with variant behavior by invocation mode.
- **Risks:** Non-portable fields (`-p`, `-i`) may be `"unknown"` and suppressed under `-a`; behavior is platform-conditional.
- **Study notes:** Wrapper files determine program personality; same binary logic path otherwise.

## `sources/base-system/coreutils/src/uname.h`
- **Purpose:** Declares `enum uname_modes` and external `uname_mode`.
- **Integration role:** Link-time mode injection interface for shared `uname.c` implementation.


