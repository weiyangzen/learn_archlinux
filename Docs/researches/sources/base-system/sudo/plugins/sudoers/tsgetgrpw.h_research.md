# Research: sources/base-system/sudo/plugins/sudoers/tsgetgrpw.h

Source group: `group-008329-130b29f01ec7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/toke.l`

- **Purpose**: Flex lexer for `sudoers` syntax. Converts text from main file and includes into parser tokens (`gram.h`), tracks line/token spans (`sudolinebuf`) for diagnostics.
- **Important symbols/config/state**:
  - Global lexer state: `sudolineno`, `sudoers`, `sudoers_search_path`, `sudoers_errstr`, `continued`, `sawspace`, `digest_type`.
  - Start conditions drive context-sensitive lexing: `GOTDEFS`, `INDEFS`, `INSTR`, `GOTCMND`, `GOTREGEX`, `WANTDIGEST`, `GOTINC`, `EXPECTPATH`.
  - Token helpers/macros: `YY_INPUT -> sudoers_input`, `YY_USER_ACTION`, `sudoersless()`.
  - Include stack: `struct include_stack`, `push_include_int()/pop_include()`, `MAX_SUDOERS_DEPTH`.
- **Dependencies**:
  - Parser/token ABI: `toke.h`, `gram.h`, `sudoerslval`.
  - Utility functions: `fill/append/fill_cmnd/fill_args/ipv6_valid` (from `toke_util.c`), `sudo_regex_compile`, digest helpers, secure path/open helpers.
  - File/dir APIs (`opendir/readdir/stat`) for `@includedir`.
- **Integration role**:
  - Front-end to policy parsing (`sudoersparse()`): enforces lexical rules before grammar stage.
  - Implements include semantics (`@include`, `#include`, `@includedir`, `#includedir`) with path expansion (`%h`) and colon-path behavior.
  - Feeds better error context via custom line-buffered input (`sudoers_input`) and trace hooks.
- **Risks / edge cases**:
  - Complex start-condition transitions are brittle; subtle regressions likely when adding tokens.
  - Include recursion bounded, but deep include graphs hit `MAX_SUDOERS_DEPTH`.
  - `@includedir` filtering ignores dotted names/backup files; operational surprises if admins expect those files to load.
  - Strict-mode regex/digest validation changes acceptance behavior vs non-strict mode.
- **Study notes**:
  - Trace control path: `LEXTRACE` + `sudoers_trace_print`.
  - Focus on include lifecycle (`expand_include` → `push_include_int` → `pop_include`) for file-switch correctness.
  - `sudoers_input` is key to line-number fidelity and malformed-line handling (embedded NUL/newline normalization).

## `sources/base-system/sudo/plugins/sudoers/toke_util.c`

- **Purpose**: Lexer support routines to materialize semantic values (`sudoerslval`) and normalize escaped input.
- **Important symbols**:
  - `fill()`/`append()` for string tokens.
  - `fill_cmnd()` for command path/regex token payload; canonicalizes `/.../sudoedit` to `sudoedit`.
  - `fill_args()` incremental argument builder using `arg_len/arg_size`.
  - `ipv6_valid()` check for multiple `::`.
- **Dependencies**:
  - Shared parser globals (`sudoerslval`, leak tracker functions).
  - `sudo_hexchar`, `sudoers_strict`, `sudoerserror`, i18n warn helpers.
- **Integration role**:
  - Used directly by lexer actions in `toke.l`.
  - Ensures escaped characters and command arg spacing are preserved in parser-friendly form.
- **Risks**:
  - Uses static arg buffer state (`arg_len/arg_size`), so reentrancy/thread-safety is not provided.
  - `ipv6_valid()` is intentionally minimal (only `::` multiplicity), relies on lexer regex for most structure.
- **Study notes**:
  - Memory/leak bookkeeping (`parser_leak_add/remove`) is part of parser cleanup discipline.
  - `fill_args()` growth policy (128-byte chunks) is a perf/stability tradeoff worth preserving.

## `sources/base-system/sudo/plugins/sudoers/tsdump.c`

- **Purpose**: Standalone utility to inspect sudo timestamp files (credential cache records), including older record versions.
- **Important symbols**:
  - `union timestamp_entry_storage` for v1/v2 on-disk compatibility.
  - `valid_entry()`, `convert_entry()`, `dump_entry()`, `type2string()`, `print_flags()`.
  - CLI flags: `-f <file>` or `-u <user>` (mutually exclusive).
- **Dependencies**:
  - `timestamp.h` struct/layout constants (`TS_VERSION`, `TS_*`).
  - sudo time helpers (`sudo_gettime_real/mono`, `sudo_timespec*`), tty device resolver (`sudo_ttyname_dev`).
- **Integration role**:
  - Diagnostics/forensics tool for sudoers timestamp subsystem; not core authorization path.
  - Handles mono-to-real-time adjustment for readable output, including Linux-specific start-time conversion.
- **Risks**:
  - Reads records from disk without locking (documented); output may race concurrent writers.
  - Assumes trusted file format enough to iterate via `size` field; malformed files may still generate warnings/noisy output.
- **Study notes**:
  - Compatibility behavior is explicit: only v1 and v2 accepted.
  - Time conversion offset logic is central to interpreting historical entries correctly.

## `sources/base-system/sudo/plugins/sudoers/tsgetgrpw.c`

- **Purpose**: Test-harness replacements for passwd/group enumeration APIs used by `testsudoers` on platforms lacking `set{pw,gr}file()`.
- **Important symbols**:
  - File selectors/state: `pwfile/grfile`, `pwf/grf`, `*_stayopen`.
  - Parsers: `testsudoers_getpwent()`, `testsudoers_getgrent()`.
  - Lookup wrappers: `getpwnam/getpwuid/getgrnam/getgrgid`.
  - Group expansion helper: `testsudoers_getgrouplist2()`.
- **Dependencies**:
  - Standard NSS file formats (`/etc/passwd`, `/etc/group`) parsed manually.
  - `sudo_strtoid`, `reallocarray`, `GETGROUPS_T` type from sudo headers.
- **Integration role**:
  - Enables deterministic, file-based identity/group resolution during sudo parser/policy tests.
- **Risks**:
  - Static buffers/structs make results non-reentrant and overwritten on next call.
  - Line/member limits (`LINE_MAX`, `GRMEM_MAX`) can truncate unusual records.
  - Not a full NSS implementation (no LDAP/SSSD/etc. behavior).
- **Study notes**:
  - `FD_CLOEXEC` is set on opened files; good hygiene for fork/exec tests.
  - `testsudoers_getgrouplist2()` supports both static and dynamic output vectors, mirroring libc-like semantics.

## `sources/base-system/sudo/plugins/sudoers/tsgetgrpw.h`

- **Purpose**: Public interface for test passwd/group/user-shell shims used by `testsudoers`.
- **Important symbols**:
  - Prototypes for set/get/end routines for passwd and group streams.
  - `testsudoers_getgrouplist2()` contract for supplementary groups.
- **Dependencies**:
  - System structs via `<pwd.h>` and `<grp.h>`, plus sudo config/types (`GETGROUPS_T`).
- **Integration role**:
  - Header boundary allowing test code to swap libc account/group lookups with controlled file-backed logic.
- **Risks**:
  - API mirrors legacy libc patterns; callers must respect static-storage semantics from implementation.
- **Study notes**:
  - Declares usershell functions not shown in this file set; related implementation exists elsewhere.

## `sources/base-system/sudo/plugins/sudoers/unesc_str.c`

- **Purpose**: In-place unescape utility removing backslash escape bytes from a string.
- **Important symbols**:
  - `unescape_string(char *str)` loops over `'\\'` occurrences and `memmove`s left.
- **Dependencies**:
  - Only libc string ops plus sudoers header inclusion.
- **Integration role**:
  - Small shared helper likely used where parser/config values need literalized content.
- **Risks**:
  - O(n²) worst-case behavior due to repeated `memmove` on many escapes; acceptable for short config tokens.
- **Study notes**:
  - Leaves trailing solitary backslash untouched (`cp[1] == '\0'` break), which is intentional/defensive.

## `sources/base-system/sudo/plugins/sudoers/visudo.c`

- **Purpose**: `visudo` program: safely edit/check sudoers files with locking, parse validation, include handling, and controlled install.
- **Important symbols/config**:
  - Core file tracker: `struct sudoersfile` + `sudoerslist` queue (original path, temp path, modified/error flags).
  - Modes/options: `-c`, `-f`, `-I`, `-O`, `-P`, `-q`, `-s`, `-V`, legacy `-x`.
  - Workflow funcs: `open_sudoers()`, `edit_sudoers()`, `reparse_sudoers()`, `install_sudoers()`.
  - Error tracking hook: `sudoers_error_hook = visudo_track_error`.
- **Dependencies**:
  - Parser pipeline (`init_parser`, `sudoersparse`, `update_defaults`, alias/default checks).
  - Defaults and plugin config (`sudo_conf`, `sudo_defs_table`, callbacks).
  - System process/fs primitives: lock, fork/exec editor, signal handling, rename/chown/chmod.
- **Integration role**:
  - Operational safety wrapper around sudoers parser and file deployment semantics.
  - Coordinates includes with parser via `open_sudoers` callback path and edit policy (`edit_includes`).
- **Risks**:
  - Interactive recovery path (`whatnow`) allows forced save on parse errors (`Q`), explicitly dangerous.
  - `rename` fallback to external `mv` on `EXDEV` introduces extra execution dependency.
  - Multiple include files and temporary-file lifecycle are complex; cleanup correctness is signal-sensitive.
- **Study notes**:
  - Security-sensitive sequence: lock → edit temp → parse temp → set owner/mode on temp → atomic replace.
  - `get_editor()` allowlist behavior depends on `def_env_editor` and `def_editor`; important for hardening/editor spoofing concerns.
  - `parse_sudoers_options()` can override file/uid/gid/mode from sudo plugin config, affecting runtime expectations.

## `sources/base-system/sudo/plugins/sudoers/visudo_cb.c`

- **Purpose**: Registers visudo-specific Defaults callbacks.
- **Important symbols**:
  - `set_callbacks()` updates `sudo_defs_table` callbacks.
  - `cb_runchroot()` emits deprecation warning for `runchroot`.
- **Dependencies**:
  - Global defaults table indices (`I_SUDOERS_LOCALE`, `I_RUNCHROOT`) and parser warning API.
- **Integration role**:
  - Hooks into defaults parsing so visudo emits policy/deprecation guidance during validation/edit sessions.
- **Risks**:
  - Callback index coupling to `sudo_defs_table` layout; table/index drift would break behavior.
- **Study notes**:
  - Warning strictness/verbosity follows parser config (`strict > 1`, `verbose`), matching visudo mode switches.

