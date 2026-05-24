# Research: sources/base-system/sed/sed/execute.c

Source group: `group-004418-5a16fd84e386`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sed/sed/compile.c`
- **Purpose:** Parses sed scripts (`-e` strings and `-f` files) into internal `struct vector` bytecode (`struct sed_cmd` entries), including address parsing, command argument parsing, and post-parse fixups.
- **Important symbols/config:** `compile_program`, `compile_address`, `match_slash`, `setup_replacement`, `mark_subst_opts`, `check_final_program`; globals `posixicity`, `sandbox`, `extended_regexp_flags`, `first_script`, `file_read/file_write`.
- **Dependencies:** Uses buffer/file helpers from `utils.c` (`init_buffer`, `ck_fopen`), regex compilation from `regexp.c` (`compile_regex`), text/mb handling (`normalize_text`, `IS_MB_CHAR`), and shared types in `sed.h`.
- **Integration role:** Front-end compiler for runtime in `execute.c`; emits jump indices for control flow (`b/t/T/{}`), compiles substitution and translation command payloads consumed during execution.
- **Risks:** Heavy global mutable state (parser/input/labels) can be fragile; multibyte and escape handling is complex; subtle POSIX-vs-GNU behavior branches; deferred backpatching means malformed label/block handling is split across phases.
- **Study notes:** Good focus points are `compile_program` command switch, address state model (`ADDR_*`), and replacement tokenization (`\1`, `&`, `\L/\U/...`) because these define most command semantics.

## `sources/base-system/sed/sed/debug.c`
- **Purpose:** Pretty-printer for compiled sed programs and runtime debug output formatting.
- **Important symbols/config:** `debug_print_program`, `debug_print_command`, `debug_print_function`, `debug_print_subst`, `debug_print_translation`; static `block_level` for indentation.
- **Dependencies:** Reads `struct vector`, `struct sed_cmd`, `struct regex`, and replacement structs from `sed.h`; relies on `ISPRINT` and runtime globals like `mb_cur_max`.
- **Integration role:** Called from `sed.c` (program dump) and `execute.c` (per-command tracing) when `--debug` is enabled.
- **Risks:** Must mirror compiler/runtime structures exactly; if new commands/flags are added and printer is not updated, debug output becomes misleading or aborts via default cases.
- **Study notes:** Useful as a compact map of command payload layouts (`x.*` union usage) and address/regex flag rendering.

## `sources/base-system/sed/sed/execute.c`
- **Purpose:** Core interpreter and I/O engine: reads input stream(s), executes compiled commands cycle-by-cycle, manages pattern/hold space, output, append queue, substitution, and in-place editing.
- **Important symbols/config:** `process_files`, `execute_program`, `read_pattern_space`, `match_address_p`, `do_subst`, `translate_mb`; globals `line`, `hold`, `s_accum`, `output_file`, `replaced`.
- **Dependencies:** Compiled program structures from `sed.h`; regex matching via `match_regex`; robust I/O/temp/rename helpers in `utils.c`; SELinux/ACL hooks for `-i`; locale/mb globals (`mb_cur_max`, `is_utf8`).
- **Integration role:** Runtime backend for everything parsed in `compile.c`; enforces command semantics and address range state transitions; produces exit status.
- **Risks:** Large stateful control flow with many command-specific branches; subtle edge behavior around `N/D/n` cycle control and EOF; in-place edit path has security/metadata-sensitive operations; mbstate propagation is explicitly “imperfect” in comments.
- **Study notes:** Read in order: line-buffer primitives -> input/open/close path -> address matching -> `execute_program` switch. `do_subst` is central and nontrivial.

## `sources/base-system/sed/sed/local.mk`
- **Purpose:** Automake fragment defining sed target build inputs, flags, generated version files, and link dependencies.
- **Important symbols/config:** `sed_sed_SOURCES`, `sed_sed_CPPFLAGS` (`LOCALEDIR`), `sed_sed_LDADD` (ACL/SELinux/i18n/libs), generated `sed/version.c` and `sed/version.h`.
- **Dependencies:** Build-system level dependency on gnulib/autotools variables and platform libs (`LIB_SELINUX`, `LIB_ACL`, etc.).
- **Integration role:** Assembles all sed modules into `sed/sed` executable and static `sed/libver.a`.
- **Risks:** Link/lib ordering and feature-lib availability can break portability; generated version artifacts must stay in sync with `PACKAGE_VERSION`.
- **Study notes:** This file is the quickest overview of module composition and external runtime capabilities compiled into sed.

## `sources/base-system/sed/sed/mbcs.c`
- **Purpose:** Multibyte/locale bootstrap and byte classification helper for parsing/execution paths.
- **Important symbols/config:** globals `mb_cur_max`, `is_utf8`; functions `initialize_mbcs`, `is_mb_char`.
- **Dependencies:** `locale_charset()` from `localcharset.h`; C multibyte APIs (`mbrtowc`, `mbstate_t`).
- **Integration role:** Provides shared locale state and `IS_MB_CHAR` behavior used by parser (`compile.c`) and executor (`execute.c`) for safe character boundary handling.
- **Risks:** `is_mb_char` semantics are subtle (NUL treated specially, invalid bytes reset state); wrong assumptions here ripple into regex/text parsing correctness.
- **Study notes:** Understand return contract carefully; it is not “is printable multibyte char,” but “part of an in-progress valid multibyte sequence.”

## `sources/base-system/sed/sed/regexp.c`
- **Purpose:** Compiles sed regexes and executes matches, combining GNU regex and DFA optimizations.
- **Important symbols/config:** `compile_regex`, `compile_regex_1`, `match_regex`; uses `posixicity`, `extended_regexp_flags`, `buffer_delimiter`, `REG_NEWLINE`, and `needed_sub`.
- **Dependencies:** GNU regex/dfa internals (`re_compile_pattern`, `dfacomp`, `dfaexec`, `re_search`), allocator helpers, and `normalize_text` from compiler path.
- **Integration role:** Shared regex backend for addresses and `s///`; supports “last regex” behavior via static `regex_last`.
- **Risks:** Behavior matrix across POSIX modes and ERE/BRE is complex; recompilation when captures are needed can be expensive; static last-regex state can surprise if reused unexpectedly.
- **Study notes:** Key logic is syntax flag construction and newline-delimiter-specific matching path, especially when `buffer_delimiter != '\n'`.

## `sources/base-system/sed/sed/sed.c`
- **Purpose:** CLI entrypoint: parses options, initializes locale/multibyte/state, compiles scripts, optionally prints debug program, executes input processing, and final cleanup.
- **Important symbols/config:** globals controlling runtime (`no_default_output`, `separate_files`, `sandbox`, `debug`, `in_place_extension`, `buffer_delimiter`, `read_mode/write_mode`, `posixicity`); `main`, `usage`, `cleanup`.
- **Dependencies:** `compile_*`/`check_final_program`/`process_files` APIs, `utils` cleanup wrappers, gettext/version/reporting helpers, SELinux info display.
- **Integration role:** Orchestrator that connects compile phase to execute phase and maps CLI/options/environment into global behavior flags.
- **Risks:** Many globals are configured here and consumed elsewhere; option interactions (`-i`, `-s`, `--posix`, `-z`, `-E`) are easy regression points.
- **Study notes:** Best place to map user-visible options to internal toggles before diving into parser/executor internals.

## `sources/base-system/sed/sed/sed.h`
- **Purpose:** Central internal API and type contract for sed modules.
- **Important symbols/config:** core structs (`vector`, `sed_cmd`, `addr`, `subst`, `replacement`, `regex`, `output`), enums (`addr_types`, `addr_state`, `posixicity_types`, replacement/text modes), extern globals, mb macros (`MBRTOWC`, `IS_MB_CHAR`, etc.).
- **Dependencies:** Pulls in `dfa.h`, `regex.h`, `localeinfo.h`, `utils.h`, and base headers.
- **Integration role:** Shared ABI between compiler (`compile.c`), runtime (`execute.c`), regex engine (`regexp.c`), and debug printer.
- **Risks:** Union-heavy `sed_cmd` payload requires strict command-type discipline; global externs make module coupling tight; macro wrappers can hide locale-path differences.
- **Study notes:** Treat this as the authoritative semantic model; reading it first makes the large switches in compile/execute much easier.

## `sources/base-system/sed/sed/utils.c`
- **Purpose:** Utility layer for fatal error handling, safe file I/O wrappers, temp file lifecycle, symlink following, rename, and generic dynamic buffer implementation.
- **Important symbols/config:** `panic`, `ck_fopen/ck_fdopen/ck_fread/ck_fwrite/ck_fclose`, `ck_mkstemp`, `follow_symlink`, `ck_rename`, `cancel_cleanup/remove_cleanup_file`, `struct buffer` APIs.
- **Dependencies:** gnulib/platform helpers (`xalloc`, `binary-io`, `eloop-threshold`, `fwriting`, etc.), `program_name`.
- **Integration role:** Reliability backbone used by compile/execute/main for uniform error behavior and resource tracking.
- **Risks:** Global open-file registry and cleanup state are process-wide and stateful; `panic` exits immediately (hard failure semantics everywhere); symlink resolution has race caveat noted in comments.
- **Study notes:** Distinguish “fail-hard” wrappers from POSIX-tolerant paths in caller logic (e.g., some callers pass `fail=false` intentionally).

## `sources/base-system/sed/sed/utils.h`
- **Purpose:** Public declarations for utility/error/buffer APIs and sed-specific exit codes.
- **Important symbols/config:** `enum exit_codes` (`EXIT_BAD_USAGE`, `EXIT_BAD_INPUT`, `EXIT_PANIC`), prototypes for `ck_*` I/O helpers, cleanup helpers, and buffer helpers.
- **Dependencies:** `basicdefs.h` for `idx_t` and attributes; standard stdio types.
- **Integration role:** Shared header consumed by sed modules to enforce consistent utility contracts.
- **Risks:** Minimal by itself; correctness depends on callers respecting semantics (notably `ck_fclose(NULL)` meaning “close all tracked files”).
- **Study notes:** Good quick reference for which operations are expected to panic vs return status.

