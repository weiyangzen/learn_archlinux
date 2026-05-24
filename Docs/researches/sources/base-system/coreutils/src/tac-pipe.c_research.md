# Research: sources/base-system/coreutils/src/tac-pipe.c

Source group: `group-001165-4b4f619fd662`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/src/stat.c`
- **Purpose:** Implements `stat` CLI behavior for file metadata and filesystem metadata, including default/terse/custom format output, option parsing, and per-file execution.
- **Important symbols/config:**
  - Portability gates: `USE_STATVFS`, `USE_STATX`, `STATFS`/`STRUCT_STATVFS` aliases.
  - Output format core: `print_it`, `print_stat`, `print_statfs`, `make_format`, `out_*` helpers.
  - Time and locale handling: `human_time`, `out_epoch_sec`, `decimal_point`.
  - Option state: `follow_links`, `interpret_backslash_escapes`, `force_sync`, `dont_sync`, `--cached`.
- **Dependencies:** Heavy use of gnulib/coreutils infra (`system.h`, quoting/error helpers, mountlist/find-mount-point, SELinux APIs, `stat-time.h`, `stat-size.h`, `statx.h`), plus platform headers for `statvfs/statfs`.
- **Integration role:** Main implementation of the `stat` binary; bridges OS metadata APIs (`stat/lstat/fstat`, `statx`, `statfs/statvfs`) to user-facing format directives and translations.
- **Risks:** High complexity in portability branches and directive parsing; static buffers in formatter helpers are non-reentrant; large hardcoded FS magic mapping can drift from kernel/libc definitions if not maintained.
- **Study notes:** Start from `main` → `default_format` → `do_stat`/`do_statfs` → `print_it`; then review `%` directive switch tables in `print_stat` and `print_statfs`.

## `sources/base-system/coreutils/src/statx.h`
- **Purpose:** Inline adapters from Linux `struct statx` to traditional `struct stat`/`timespec` used by existing formatting paths.
- **Important symbols/config:** `statx_timestamp_to_timespec`, `statx_to_stat`, enabled only under `HAVE_STATX && defined STATX_INO`.
- **Dependencies:** `makedev` and `struct stat` layout from platform headers/coreutils compatibility layer.
- **Integration role:** Allows `stat.c` to reuse legacy `stat`-based formatting logic even when data source is `statx`.
- **Risks:** Assumes expected `struct stat` timestamp fields (`st_atim/st_mtim/st_ctim`) are available and compatible.
- **Study notes:** Read alongside `stat.c` `do_stat` (`statx_to_stat`, birthtime mask handling).

## `sources/base-system/coreutils/src/stdbuf.c`
- **Purpose:** Implements `stdbuf`, which alters stdio buffering of a target command by setting env vars and preloading `libstdbuf.so`.
- **Important symbols/config:**
  - `parse_size` for mode parsing (`L`, `0`, numeric with suffixes).
  - `stdbuf[]` table keyed by stream (`i/o/e`).
  - `set_libstdbuf_options` emits `_STDBUF_I/_O/_E`.
  - `set_LD_PRELOAD` selects platform-specific preload var (`LD_PRELOAD`, `DYLD_INSERT_LIBRARIES`, AIX variants).
- **Dependencies:** `xstrtoumax`, `xreadlink`, `file_name_concat`, `putenv`, `execvp`, and coreutils error/help scaffolding.
- **Integration role:** Front-end wrapper around command execution; relies on external preload library behavior for actual buffering changes.
- **Risks:** Preload-based approach can be blocked/ignored in restricted execution contexts; hardcoded `LIB_NAME` noted by in-code FIXME; path resolution logic may vary across platforms.
- **Study notes:** Trace `main` flow: parse options → validate modes → set `_STDBUF_*` vars → set preload var → `execvp`.

## `sources/base-system/coreutils/src/stty.c`
- **Purpose:** Full `stty` implementation for reading, displaying, and mutating terminal line settings (`termios`, speeds, control chars, window size).
- **Important symbols/config:**
  - Declarative mode tables: `mode_info[]`, `control_info[]`.
  - Parsing/apply engine: `apply_settings`, `set_mode`, `set_control_char`, `set_speed`.
  - Output styles: `display_changed`, `display_all`, `display_recoverable`.
  - Compatibility handling via extensive `#ifdef` for platform termios/ioctl features.
- **Dependencies:** `termios`, `ioctl` (`TIOCGWINSZ`, `TIOCSWINSZ`, optional `TIOCEXT`), coreutils helpers (`fd_reopen`, quoting, xstrtol/xnumtoumax).
- **Integration role:** Primary terminal settings utility; supports both human-readable and machine-recoverable state representations.
- **Risks:** Very large platform matrix and alias logic increases regression risk; two-pass argument parsing is subtle; partial `tcsetattr` success handling is defensive but complex.
- **Study notes:** Read in layers: tables → `apply_settings` dispatch → output functions; then inspect `recover_mode` and `string_to_baud` edge-case parsing.

## `sources/base-system/coreutils/src/sum.c`
- **Purpose:** Implements BSD and SysV checksum stream functions and output formatting for `sum`.
- **Important symbols/config:** `bsd_sum_stream`, `sysv_sum_stream`, `output_bsd`, `output_sysv`; raw mode emits 16-bit checksum in big-endian.
- **Dependencies:** `human_readable`, `htobe16`, shared declarations in `sum.h`, stream I/O (`fread`, `fwrite`).
- **Integration role:** Algorithm backend + output printer used by the `sum` command frontend.
- **Risks:** Two similar stream loops with duplicated tail-processing logic increase maintenance risk; overflow handling style differs between BSD path (`ckd_add`) and SysV path (manual arithmetic check).
- **Study notes:** Compare checksum math carefully: BSD uses rotate-right-1 then add byte; SysV accumulates byte sum then folds to 16 bits.

## `sources/base-system/coreutils/src/sum.h`
- **Purpose:** Public interface for `sum` algorithms/output functions.
- **Important symbols/config:** `sumfn` function pointer typedef, prototypes for `bsd_sum_stream/sysv_sum_stream` and `output_bsd/output_sysv`.
- **Dependencies:** Assumes `FILE`, `intmax_t`, `bool` types from including translation unit headers.
- **Integration role:** Contract layer between algorithm implementation (`sum.c`) and command driver code.
- **Risks:** Minimal; type coupling requires includers to bring standard headers first.
- **Study notes:** Use as quick map of callable checksum/output variants.

## `sources/base-system/coreutils/src/sync.c`
- **Purpose:** Implements `sync` utility with per-file sync modes and whole-system sync fallback.
- **Important symbols/config:**
  - `enum sync_mode`: `MODE_FILE`, `MODE_DATA`, `MODE_FILE_SYSTEM`, `MODE_SYNC`.
  - Option behavior: `-d/--data`, `-f/--file-system`, `HAVE_SYNCFS` fallback logic.
  - Core worker: `sync_arg`.
- **Dependencies:** `open/fcntl/fsync/fdatasync/syncfs/sync`, plus coreutils error/usage infra.
- **Integration role:** Command frontend that selects syscall strategy based on options and file args.
- **Risks:** Platform-specific open-mode workaround (AIX/Cygwin) is necessary but fragile; behavior changes when `syncfs` unavailable (`--file-system` without support falls back to global `sync`).
- **Study notes:** Focus on mode selection in `main`, then fd open/reset-nonblock/sync/close sequence in `sync_arg`.

## `sources/base-system/coreutils/src/system.h`
- **Purpose:** Central portability and utility header for coreutils: platform shims, shared macros, helper inlines, help/version plumbing, quoting conventions.
- **Important symbols/config:**
  - Compatibility abstractions: `major/minor/makedev`, `initialize_main`, `main_exit`, `sync()` fallback.
  - Common helpers: `directory_status`, `dot_or_dotdot`, `is_utf8_charset`, `is_nul`, `gcd/lcm`, `ptr_align`.
  - CLI plumbing: `GETOPT_HELP/GETOPT_VERSION` macros and `case_...` handlers, `emit_*` help text helpers.
  - Quoting policy macros: `quotef`, `quoteaf`, etc.
- **Dependencies:** Broad include aggregation (libc, gnulib, gettext, quoting, versioning, IO helpers).
- **Integration role:** Foundational include for most binaries in this tree, enforcing consistent behavior and reducing per-command boilerplate.
- **Risks:** Very high blast radius; subtle macro/inlines changes can affect many commands; conditional behavior varies by build-time feature set.
- **Study notes:** Treat as infra reference; when debugging command behavior, check here for wrapper macros before assuming libc semantics.

## `sources/base-system/coreutils/src/tac-pipe.c`
- **Purpose:** Alternative in-memory `tac` path for piped input (reads stdin into fixed-size buffers, then emits lines in reverse).
- **Important symbols/config:** `BUFFER_SIZE` (currently tiny, marked testing), `Buf`/`Line_ptr` structures, `buf_init_from_stdin`, `find_bol`, `print_line`, `tac_mem`.
- **Dependencies:** `obstack`, `full_read`, `error`, `assure`, `memrchr`, stdio writes.
- **Integration role:** Appears experimental/auxiliary (`FIXME` comments), not a polished mainline path.
- **Risks:** Contains unfinished fallback paths and test-size buffer; API use and boundary logic deserve scrutiny before production reliance.
- **Study notes:** Review with caution as WIP code; validate pointer arithmetic and search logic end-to-end before reuse.

## `sources/base-system/coreutils/src/tac.c`
- **Purpose:** Main `tac` implementation: reverse records by separator (string or regex), handling seekable and non-seekable inputs.
- **Important symbols/config:**
  - Behavior flags: `separator_ends_record` (`-b`), regex mode via `sentinel_length==0` (`-r`), custom `separator` (`-s`).
  - Core engines: `tac_seekable`, `copy_to_temp`, `tac_nonseekable`, `tac_file`.
  - Buffered output: `output` with fixed `WRITESIZE`.
- **Dependencies:** regex engine (`re_compile_pattern/re_search`), temp file helper (`temp_stream`), full read/write helpers, binary mode helpers.
- **Integration role:** User-facing `tac` binary; robustly supports both regular files and pipes by spooling non-seekable input.
- **Risks:** Complex backward scanning and dynamic buffer growth paths; regex separator path has more expensive and delicate control flow.
- **Study notes:** Follow control flow `main` → separator setup → buffer sizing → per-file `tac_file`; then deep-dive `tac_seekable` match/search/rewind loop.

