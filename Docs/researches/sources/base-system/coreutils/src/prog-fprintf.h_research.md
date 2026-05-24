# Research: sources/base-system/coreutils/src/prog-fprintf.h

Source group: `group-001163-6d72a664ca28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/src/printf.c`
- **Purpose**: Implements GNU `printf` utility: parses format strings, escape sequences, positional/sequential arguments, and prints typed values with C-like formatting plus GNU `%b`/`%q`.
- **Important symbols/config**: `exit_status`, `posixly_correct`; `STRTOX` macro (`vstrtoimax`, `vstrtoumax`, `vstrtold`); `print_esc`, `print_esc_string`, `print_direc`, `get_curr_arg`, `print_formatted`.
- **Dependencies**: `cl-strtod`, `unicodeio`, `quote`, `xprintf`, locale/multibyte APIs (`mbrtowc`), gettext/error helpers from `system.h`.
- **Integration role**: Standalone command entrypoint; reuses coreutils diagnostics/i18n/output-close patterns.
- **Risks**: Complex format parsing (flags/width/precision/indexing) is regression-prone; `%b` width/precision intentionally incomplete (`FIXME`); many conversion/error paths set global status instead of hard fail.
- **Study notes**: Argument indexing state machine (`arg_cursor`) is key to understanding mixed `*`, `%n$`, and sequential consumption.

## `sources/base-system/coreutils/src/prog-fprintf.c`
- **Purpose**: Small helper to print `program_name: ...\n` messages to a `FILE*`.
- **Important symbols/config**: `prog_fprintf(FILE *fp, char const *fmt, ...)`.
- **Dependencies**: `program_name` global from coreutils runtime, stdarg/stdio.
- **Integration role**: Shared user-facing diagnostic/verbose formatting helper used by tools like `rmdir`.
- **Risks**: No error checking on `vfprintf`/`fputs`; assumes newline termination is always desired.
- **Study notes**: Intentionally minimal wrapper, not a full error-report API.

## `sources/base-system/coreutils/src/prog-fprintf.h`
- **Purpose**: Declaration of `prog_fprintf`.
- **Important symbols/config**: GCC-style format/nonnull attributes (`_GL_ATTRIBUTE_FORMAT`, `_GL_ATTRIBUTE_NONNULL`).
- **Dependencies**: `stdio.h`; gnulib attribute macros via global includes.
- **Integration role**: Ensures compile-time format checking for callers.
- **Risks**: None significant.
- **Study notes**: Attribute indices show `fmt` starts at arg 2, varargs at 3.

## `sources/base-system/coreutils/src/ptx.c`
- **Purpose**: Full implementation of `ptx` (permuted index / keyword-in-context formatter).
- **Important symbols/config**: Large global option/state set (`gnu_extensions`, references modes, regex config, widths/gaps); core structs `BLOCK`, `WORD`, `WORD_TABLE`, `OCCURS`; pipeline functions `initialize_regex` → input digestion → `find_occurs_in_text` → sort → output layout/render.
- **Dependencies**: GNU regex internals (`re_*`), `read_file` helpers, `xstrtol`, `argmatch`, localization/error helpers.
- **Integration role**: Self-contained text-indexing utility inside coreutils, using shared option and memory utilities.
- **Risks**: File itself acknowledges unchecked integer-overflow risks; heavy global mutable state; regex + pointer arithmetic + context slicing is subtle.
- **Study notes**: Best mental model is three phases: parse options/pattern tables, extract/sort occurrences, then compute printable fields per occurrence for dumb/roff/TeX outputs.

## `sources/base-system/coreutils/src/pwd.c`
- **Purpose**: Implements `pwd` with logical (`-L`) and physical (`-P`) modes; defaults depend on `POSIXLY_CORRECT`.
- **Important symbols/config**: `logical_getcwd`, `robust_getcwd`, `find_dir_entry`, `struct file_name` prepend-growth strategy.
- **Dependencies**: `xgetcwd`, `root-dev-ino`, directory iteration/stat APIs, quoting/diagnostics.
- **Integration role**: Uses fast path (`xgetcwd`) and fallback path reconstruction for very long paths or failures.
- **Risks**: Fallback climbs/chdirs parent-by-parent and depends on directory readability; can fail where kernel `getcwd` might work.
- **Study notes**: Robust path reconstruction uses inode/dev matching against `..` entries, prepending components in reverse.

## `sources/base-system/coreutils/src/readlink.c`
- **Purpose**: Implements `readlink` value display and canonicalization modes (`-f/-e/-m`).
- **Important symbols/config**: `can_mode`, `no_newline`, `verbose`, `use_nuls`; option interaction around `-n` with multiple files.
- **Dependencies**: `canonicalize_filename_mode`, `areadlink_with_size`, quoting/error helpers.
- **Integration role**: Bridges two behaviors in one command: raw symlink target reads vs canonical resolved paths.
- **Risks**: Default verbosity semantics depend on `POSIXLY_CORRECT`; mixed option expectations can surprise scripts.
- **Study notes**: Canonicalization path is delegated; this file mainly handles CLI semantics and output delimiters.

## `sources/base-system/coreutils/src/realpath.c`
- **Purpose**: Implements `realpath` with canonicalization policies, logical/physical symlink handling, and relative output transforms.
- **Important symbols/config**: `realpath_canon`, `path_prefix`, `process_path`; globals `can_relative_to`, `can_relative_base`, `logical`, `verbose`.
- **Dependencies**: `canonicalize.h` mode flags (`CAN_*`), `relpath()` helper, stat/isdir checks.
- **Integration role**: High-level CLI/controller around canonicalization library + relative-path postprocessing.
- **Risks**: Option interactions are nuanced (`--relative-to`, `--relative-base`, `-L/-P/-s`); correctness depends on canonicalized prefix logic.
- **Study notes**: `logical` mode works by canonicalizing twice (first preserving links to resolve `..`, then resolving links).

## `sources/base-system/coreutils/src/relpath.c`
- **Purpose**: Computes relative path from canonical file path to canonical base directory.
- **Important symbols/config**: `path_common_prefix`, `buffer_or_output`, exported `relpath`.
- **Dependencies**: stdio/string, coreutils `error` reporting.
- **Integration role**: Utility used by `realpath` (and potentially others) to emit relative names or fill caller buffers.
- **Risks**: Requires canonical absolute inputs for correctness; buffer mode can fail with `ENAMETOOLONG`.
- **Study notes**: Supports either direct stdout output or in-buffer writing via shared helper path.

## `sources/base-system/coreutils/src/relpath.h`
- **Purpose**: Public declaration for `relpath`.
- **Important symbols/config**: `bool relpath(char const *can_fname, char const *can_reldir, char *buf, size_t len)`.
- **Dependencies**: Implicit `bool`/`size_t` types from including environment.
- **Integration role**: Shared header for commands needing relative conversion.
- **Risks**: None significant.
- **Study notes**: Contract assumes canonical inputs; false can mean “not representable” or buffer failure path.

## `sources/base-system/coreutils/src/remove.c`
- **Purpose**: Core removal engine used by `rm`/other callers; handles traversal, prompting, policy checks, and unlink/rmdir operations.
- **Important symbols/config**: `rm()` entry; `prompt`, `excise`, `rm_fts`; status helpers (`RM_*`), `mark_ancestor_dirs`, root-preservation/device-boundary checks.
- **Dependencies**: `xfts` traversal, `remove.h` options, `write-any-file`, `root-dev-ino`, `yesno`, `file-type`, `faccessat`/`unlinkat`.
- **Integration role**: Centralized deletion logic with configurable behavior via `struct rm_options`.
- **Risks**: Complex stateful traversal and prompting paths; platform errno quirks handled heuristically; security-sensitive correctness around root/preserve and symlink behavior.
- **Study notes**: Understand as policy layer over FTS events: preorder decisions, postorder deletions, and status aggregation.

## `sources/base-system/coreutils/src/remove.h`
- **Purpose**: Shared API/types for removal engine.
- **Important symbols/config**: `enum rm_interactive`, `struct rm_options`, `enum RM_status`, `UPDATE_STATUS` macro, `rm(...)`.
- **Dependencies**: `dev-ino.h`.
- **Integration role**: Defines caller contract (notably for `rm.c` and tools reusing deletion behavior).
- **Risks**: API exposes many booleans; invalid combinations depend on caller discipline.
- **Study notes**: `RM_status` ordering is semantic (severity) and drives `UPDATE_STATUS`.

## `sources/base-system/coreutils/src/rm.c`
- **Purpose**: CLI frontend for `rm`; parses options, sets `rm_options`, performs top-level confirmation, invokes `rm()` engine.
- **Important symbols/config**: long options (`--interactive`, `--preserve-root`, `--one-file-system`); `diagnose_leading_hyphen`; `rm_option_init`.
- **Dependencies**: `remove.h`, `root-dev-ino`, `argmatch`, `yesno`, privilege tweak `priv_set_remove_linkdir`.
- **Integration role**: User-facing policy parser and dispatcher to `remove.c`.
- **Risks**: Interaction matrix among `-f/-i/-I/--interactive` and preserve-root options is subtle; behavior differences under tty/non-tty.
- **Study notes**: Keep separation clear: this file chooses policy; `remove.c` executes traversal/deletion.

## `sources/base-system/coreutils/src/rmdir.c`
- **Purpose**: Implements `rmdir`, including optional parent pruning and “ignore non-empty” behavior.
- **Important symbols/config**: `remove_parents`, `ignorable_failure`, `errno_rmdir_non_empty`, symlink-trailing-slash diagnostic refinement.
- **Dependencies**: `prog-fprintf` for verbose lines, `issymlink`, `directory_status`, standard `rmdir/stat`.
- **Integration role**: Dedicated directory remover with narrower semantics than `rm -d`.
- **Risks**: Cross-platform errno differences for symlink-with-trailing-slash; parent-removal mutates argument string in-place.
- **Study notes**: Two-phase behavior per arg: remove leaf, then optionally iteratively trim parent path components.

## `sources/base-system/coreutils/src/runcon.c`
- **Purpose**: SELinux `runcon` command; sets execution security context then `exec`s target command.
- **Important symbols/config**: options `-u/-r/-t/-l/-c`; context assembly via `context_t`; compute transition with `security_compute_create`.
- **Dependencies**: libselinux (`getcon`, `getfilecon`, `setexeccon`, context APIs), coreutils error/exit conventions.
- **Integration role**: Security-context launcher in SELinux-enabled systems.
- **Risks**: Runtime-only availability (`is_selinux_enabled`); context composition/validation failures are common operational error points.
- **Study notes**: Two modes: direct full context arg vs mutate current/computed context fields before exec.

## `sources/base-system/coreutils/src/selinux.c`
- **Purpose**: Shared SELinux labeling helpers (`defaultcon`, `restorecon`) for coreutils commands.
- **Important symbols/config**: compatibility `mode_to_security_class`; `computecon_raw`; `restorecon_private`; recursive `restorecon` using FTS.
- **Dependencies**: libselinux label/context APIs, `canonicalize`, `xfts`.
- **Integration role**: Abstracts label lookup/type substitution and fscreate/file context setting for consumers.
- **Risks**: Many SELinux-specific failure modes; careful errno remapping (ENOENT→ENODATA) changes caller-visible diagnostics.
- **Study notes**: Core logic preserves non-type fields by replacing only SELinux “type” in current/target context.

## `sources/base-system/coreutils/src/selinux.h`
- **Purpose**: Public SELinux helper interface with compile-time fallback stubs.
- **Important symbols/config**: `ignorable_ctx_err`; declarations/stubs for `restorecon` and `defaultcon`.
- **Dependencies**: build-time `HAVE_SELINUX_LABEL_H`.
- **Integration role**: Allows callers to compile regardless of SELinux support.
- **Risks**: Callers must handle `ENOTSUP` path from stubbed builds.
- **Study notes**: Header-level abstraction cleanly hides optional feature toggling.

## `sources/base-system/coreutils/src/seq.c`
- **Purpose**: Implements `seq` number generation/formatting with floating-point general path and high-throughput integer fast path.
- **Important symbols/config**: `scan_arg`, `long_double_format`, `print_numbers`, `get_default_format`, `seq_fast`; constants `SEQ_FAST_STEP_LIMIT`.
- **Dependencies**: `xstrtod/cl-strtod`, `xvasprintf`, `full-write`, locale APIs.
- **Integration role**: CLI parser + numeric engine with performance optimization for common integer cases.
- **Risks**: Floating-point boundary/rounding behavior is complex; dual-path logic (fast integer vs general float) increases edge-case surface.
- **Study notes**: Fast path uses string-integer increment and buffered writes, bypassing floating-point entirely.

## `sources/base-system/coreutils/src/set-fields.c`
- **Purpose**: Shared parser for field/range lists (used by tools like `cut`), supporting complements and dash semantics.
- **Important symbols/config**: globals `frp`, `n_frp`; `set_fields`; helpers `add_range_pair`, `complement_rp`, merge/sort logic.
- **Dependencies**: `c-ctype`, `quote`, `set-fields.h`, coreutils `usage/error`.
- **Integration role**: Centralizes range grammar and normalization into sorted non-overlapping intervals + sentinel.
- **Risks**: Global mutable storage means non-reentrant/thread-unsafe usage; parser has many state flags and edge-case diagnostics.
- **Study notes**: Output invariant is important: merged ascending ranges with terminal `{UINTMAX_MAX, UINTMAX_MAX}` sentinel.

## `sources/base-system/coreutils/src/set-fields.h`
- **Purpose**: Declarations for shared field-range parsing module.
- **Important symbols/config**: `struct field_range_pair`, option flags (`SETFLD_ALLOW_DASH`, `SETFLD_COMPLEMENT`, `SETFLD_ERRMSG_USE_POS`), extern globals.
- **Dependencies**: integer types and `idx_t` from common includes.
- **Integration role**: Contract for consumers to parse and iterate selected ranges.
- **Risks**: Exposed globals couple callers to module lifecycle/memory ownership.
- **Study notes**: Flags encode behavior differences between “field” and “byte/char position” modes.

## `sources/base-system/coreutils/src/show-date.c`
- **Purpose**: Small shared helper to render a `timespec` with format/timezone and report parse/format errors.
- **Important symbols/config**: `show_date(format, when, tz)`; `localtime_rz`, `fprintftime`.
- **Dependencies**: `parse-datetime` timezone type, `fprintftime`, `stat-time` conversion helpers, diagnostics.
- **Integration role**: Utility function reused by date-like commands.
- **Risks**: Time range conversion failures for extreme timestamps; stdout format failures deferred if stream errors already set.
- **Study notes**: Function only formats and reports; it does not append newline itself unless format includes it elsewhere in caller behavior.

## `sources/base-system/coreutils/src/show-date.h`
- **Purpose**: Declaration for `show_date`.
- **Important symbols/config**: signature with `struct timespec` and `timezone_t`.
- **Dependencies**: caller must include compatible types.
- **Integration role**: Shared interface boundary.
- **Risks**: None significant.
- **Study notes**: Returns boolean success, enabling caller-specific fallback behavior.

## `sources/base-system/coreutils/src/shred.c`
- **Purpose**: Implements `shred`: multi-pass overwrite (pattern/random), optional zero pass, optional rename/unlink obfuscation removal.
- **Important symbols/config**: `struct Options`; pass scheduling (`patterns`, `genpattern`); overwrite core (`dopass`, `do_wipefd`, `wipefile`); name wiping (`wipename`); sync/direct-I/O helpers.
- **Dependencies**: random infrastructure (`randint`, `randread`), direct I/O/platform APIs, `renameatu`, human-readable progress, stat helpers.
- **Integration role**: Security-oriented deletion utility, combining data overwrite and metadata/name cleanup behaviors.
- **Risks**: Security guarantees depend on filesystem/hardware semantics (explicitly cautioned); complex error recovery paths on I/O faults; platform-dependent direct I/O/sync behavior.
- **Study notes**: Architecture is modular: generate pass plan, execute passes with progress/sync, then optional truncate + removal strategy (`unlink`/`wipe`/`wipesync`).

