# Research: sources/base-system/tar/src/checkpoint.c

Source group: `group-009194-792c487c08f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/tar/src/.gitignore`
- **Purpose:** Ignore local build artifact `tar` in `src/`.
- **Important symbols/config:** Single ignore rule: `tar`.
- **Dependencies:** Git ignore mechanism only.
- **Integration role:** Keeps working tree clean during local builds.
- **Risks:** Very narrow; won’t ignore other generated objects in this directory.
- **Study notes:** Confirms expected in-tree binary name for this subdir build.

### `sources/base-system/tar/src/Makefile.am`
- **Purpose:** Automake definition for building GNU tar’s `src` program.
- **Important symbols/config:** `bin_PROGRAMS = tar`; `tar_SOURCES` lists core implementation units; `AM_CPPFLAGS` includes `gnu/` and `lib/` paths; `tar_LDADD` links `libtar.a`, gnulib, ACL/SELinux/i18n/iconv/compression-related libs.
- **Dependencies:** Automake/autoconf toolchain, local static libs (`../lib/libtar.a`, `../gnu/libgnu.a`), optional platform libs exposed by configure variables.
- **Integration role:** Central compile/link wiring for all `src/*.c` modules.
- **Risks:** Feature toggles depend heavily on configure-provided vars; link failures likely if optional libs/macros mismatch platform.
- **Study notes:** Use this file to map module boundaries and external capability surface first.

### `sources/base-system/tar/src/arith.h`
- **Purpose:** Defines “large byte count” abstraction for tar statistics/volume math.
- **Important symbols/config:** `typedef double tarlong;`, `#define TARLONG_FORMAT "%.0f"`.
- **Dependencies:** None beyond C runtime formatting.
- **Integration role:** Used where byte totals may exceed integer portability assumptions.
- **Risks:** Floating-point precision limits for very large values; comments acknowledge eventual arbitrary-precision need beyond practical range.
- **Study notes:** Track all `tarlong` uses in stats and volume-length logic to assess precision-sensitive paths.

### `sources/base-system/tar/src/buffer.c`
- **Purpose:** Core archive I/O buffering, record/block cursoring, compression autodetection, multi-volume transitions, timing/statistics, and archive open/close lifecycle.
- **Important symbols/config:** Global archive state (`archive`, `record_start/end/current_block`, `access_mode`, `records_read/written`); compression enums/magic/program tables; multi-volume `bufmap`; flush dispatch (`flush_read_ptr`, `flush_write_ptr`); label/volume fields (`volume_label`, `continued_file_*`, `volno`).
- **Dependencies:** `common.h` APIs across modules, remote tape I/O (`rmt*`), system helpers (`sys_*`), checkpoint hooks, xheader/list/read-header helpers, gnulib utilities.
- **Integration role:** Hub module: other commands rely on `find_next_block`, `set_next_block_after`, `open_archive`, `flush_archive`, `seek_archive`, stats and volume handling.
- **Risks:** High global-state coupling; complex mode transitions (read↔write, verify, multivolume); subtle short-read/seek boundary math; manual user prompt flow and script hooks increase edge-case surface.
- **Study notes:** Read in passes: (1) state vars + open/close, (2) flush pipelines, (3) multivolume path (`try_new_volume`, headers), (4) compression detection/program selection.

### `sources/base-system/tar/src/checkpoint.c`
- **Purpose:** Implements `--checkpoint` action system (progress dots, bells, formatted echo/tty output, sleep/exec/totals/wait-signal).
- **Important symbols/config:** `enum checkpoint_opcode`; action list `struct checkpoint_action`; parser `checkpoint_compile_action`; formatter `format_checkpoint_string` with `%` mini-language (`%u`, `%d`, `%t`, `%T`, `%*`, etc.); runtime `checkpoint_run`.
- **Dependencies:** `common.h` stats/time functions, `wordsplit`, terminal/ioctl, signal mask/wait, `sys_exec_checkpoint_script`.
- **Integration role:** Called from buffer flushes to emit periodic progress and side effects.
- **Risks:** User-provided format/action strings can be complex; tty width/`\r` cleanup is byte-oriented (multibyte alignment caveat noted); `wait=` can block workflow intentionally.
- **Study notes:** Inspect `%T` totals formatting and `wordsplit` behavior for correctness/security expectations.

### `sources/base-system/tar/src/common.h`
- **Purpose:** Primary cross-module interface: global options, shared state, enums, inline helpers, and function prototypes.
- **Important symbols/config:** Option globals (`subcommand_option`, `archive_format`, `blocking_factor`, `record_size`, many flags), warning bitmasks, archive state externs, module APIs (`create`, `extract`, `compare`, `buffer`, etc.), inline utilities (`charptr`, `add_printf`, `intmax` checks).
- **Dependencies:** `tar.h`, `arith.h`, gnulib headers, paxlib/types, OS feature headers.
- **Integration role:** Contract layer that binds all `.c` modules.
- **Risks:** Very large global namespace and mutable shared state; changes here have repo-wide impact; include-order and macro interactions are nontrivial.
- **Study notes:** Build a dependency map from this header first; it reveals command flow and ownership boundaries better than file-by-file reading alone.

### `sources/base-system/tar/src/compare.c`
- **Purpose:** Implements archive-vs-filesystem diff/verify logic (`-d`, `--verify`).
- **Important symbols/config:** `now_verifying`; `diff_archive` dispatch by `typeflag`; content comparator pipeline (`read_and_process`, `process_rawdata`); metadata checks (mode/uid/gid/mtime/size); verify rewind/re-read loop in `verify_volume`.
- **Dependencies:** Buffer/list/read-header APIs, sparse helpers, inode comparison, remote seek/read (`rmt*`), filesystem stat/open helpers.
- **Integration role:** Consumes parsed headers and uses buffer cursor API to compare extracted stream against live FS.
- **Risks:** Verification reliability depends on transform/prefix-removal settings (warned explicitly); media seek/rewind assumptions may fail on devices; sparse and multivolume handling are nuanced.
- **Study notes:** Focus on `verify_volume` control flow and header-failure recovery for robustness analysis.

### `sources/base-system/tar/src/create.c`
- **Purpose:** Archive creation pipeline: header encoding, file traversal, format-specific long name/link handling, incremental dump support, sparse/metadata handling.
- **Important symbols/config:** Numeric encoders (`to_chars`, octal/base-256, uid/gid substitutions), header constructors (`start_header`, `finish_header`, `write_extended`), recursive dumper (`dump_file0`), hard-link table (`link_table`), exclusion tag support.
- **Dependencies:** `common.h`, xattrs/ACL/SELinux helpers, hash tables, directory scanners, transform/exclusion subsystems.
- **Integration role:** Produces tar records consumed by buffer flush logic; central for correctness of on-archive metadata representation.
- **Risks:** Complex format branching (V7/USTAR/GNU/POSIX); race-sensitive “file changed while reading” checks; path length and encoding corner cases; many fallback behaviors.
- **Study notes:** Trace one regular file and one directory end-to-end through `dump_file0` to understand all side paths.

### `sources/base-system/tar/src/delete.c`
- **Purpose:** In-place delete/filter of members from archive stream (`--delete` semantics).
- **Important symbols/config:** `records_skipped`; temporary output record `new_record` and `new_blocks`; movement helper `move_archive`; member copy/skip loop in `delete_archive_members`.
- **Dependencies:** Buffer/read-header APIs, name matching, remote seek (`rmtlseek`/`mtioseek`), truncate hook (`sys_truncate`).
- **Integration role:** Rewrites archive by skipping selected members and compacting retained data.
- **Risks:** Requires seek-capable behavior unless filtering to stdout; error-prone record arithmetic; handling malformed headers and partial records is delicate.
- **Study notes:** Examine how extended headers (`xhdr`, long name/link blocks) are preserved when member is retained.

### `sources/base-system/tar/src/exclist.c`
- **Purpose:** Per-directory exclude list support, including VCS ignore file parsing (`.gitignore`, `.cvsignore`, `.bzrignore`, `.hgignore`).
- **Important symbols/config:** `excfile_add`, `info_attach_exclist`, `excluded_name`; parser callbacks (`git_addfn`, `cvs_addfn`, `bzr_addfn`, `hg_addfn`); recursive/non-recursive flags.
- **Dependencies:** `exclude` API, `wordsplit`, `fnmatch`, directory FD access via `subfile_open`.
- **Integration role:** Used during create traversal to decide whether entries are skipped.
- **Risks:** Semantics are approximations of each VCS format (not full engines); per-dir parsing may add I/O overhead; behavior depends on recursion flags.
- **Study notes:** Compare callback behavior against native VCS ignore semantics when debugging unexpected include/exclude results.

### `sources/base-system/tar/src/exit.c`
- **Purpose:** Fatal termination hooks and OOM exit path.
- **Important symbols/config:** `fatal_exit_hook`; `fatal_exit`; `xalloc_die`.
- **Dependencies:** `common.h` exit codes and diagnostics.
- **Integration role:** Shared hard-fail mechanism used across modules.
- **Risks:** `fatal_exit` calls `abort()` after error reporting; cleanup relies on optional hook being set correctly.
- **Study notes:** In extraction flow, hook is used to force `extract_finish` on fatal paths.

### `sources/base-system/tar/src/extract.c`
- **Purpose:** Extraction engine: file/dir/link/node/fifo restore, metadata/xattrs restoration, conflict recovery, delayed directory stat and delayed link resolution.
- **Important symbols/config:** Initialization (`extr_init`), recovery policy (`maybe_recoverable`), per-type extractors (`extract_file/dir/link/symlink/...`), delayed structures (`delayed_set_stat`, `delayed_link`), finalization (`extract_finish`).
- **Dependencies:** Buffer/list APIs, filesystem syscalls (`openat`, `mkdirat`, `linkat`, `symlinkat`, `utimensat`, etc.), xattrs/ACL/SELinux helpers, hash tables, privilege helpers.
- **Integration role:** Main consumer for `-x` path; coordinates archive stream reading with filesystem mutation and post-pass metadata correction.
- **Risks:** High complexity around symlink/hardlink safety, overwrite modes, race conditions in recovery paths, and delayed metadata ordering; platform capability fallbacks can alter semantics.
- **Study notes:** Study in three layers: (1) extractor selection and old-files policy, (2) write/recovery loop for regular files, (3) delayed directories/links reconciliation at `extract_finish`.

