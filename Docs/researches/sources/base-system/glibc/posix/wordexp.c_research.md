# Research: sources/base-system/glibc/posix/wordexp.c

Source group: `group-002551-caafa5573e17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/posix/wordexp.c`

- **Purpose**
  - Implements POSIX `wordexp()`/`wordfree()` in glibc using a recursive-descent parser for shell-like expansion: quoting, escapes, parameter expansion, command substitution, arithmetic expansion, tilde expansion, and globbing.

- **Important symbols and configuration**
  - Core entry points: `wordexp`, `wordfree`.
  - Word builders: `w_newword`, `w_addchar`, `w_addmem`, `w_addstr`, `w_addword`.
  - Expansion parsers: `parse_dollars`, `parse_param`, `parse_comm`, `parse_backtick`, `parse_arith`, `parse_tilde`, `parse_glob`, `parse_dquote`, `parse_squote`, backslash handlers.
  - Arithmetic evaluator: `eval_expr`, `eval_expr_multdiv`, `eval_expr_val` (supports `+ - * /` and parentheses, numeric base auto-detection via `strtol(..., 0)`).
  - Command substitution runtime: `exec_comm` + `exec_comm_child` using `_PATH_BSHELL` with `posix_spawn`.
  - Behavior toggled by `WRDE_*` flags (notably `WRDE_NOCMD`, `WRDE_UNDEF`, `WRDE_SHOWERR`, `WRDE_APPEND`, `WRDE_DOOFFS`, `WRDE_REUSE`).
  - Uses `IFS`/`ifs_white` logic for field splitting and whitespace semantics.

- **Dependencies**
  - libc internals and system APIs: `glob`, `fnmatch`, `posix_spawn`, `pipe/read/waitpid`, passwd lookups (`__getpwuid_r`, `__getpwnam_r`), environment (`getenv`, `__setenv`), `_itoa`, `scratch_buffer`.
  - Relies on startup-provided globals `__libc_argc`/`__libc_argv` for positional/special parameters like `$1`, `$@`, `$*`, `$#`.

- **Integration role**
  - Provides user-visible POSIX API behavior for shell-style expansion in libc consumers without requiring caller-side parser logic.
  - Serves as compatibility/security boundary for apps that need expansion but may disable command substitution via flags.

- **Risks / edge cases**
  - **Security-sensitive surface**: command substitution executes `/bin/sh -c`; untrusted input is dangerous unless `WRDE_NOCMD` is set.
  - **Semantic complexity**: quoting/IFS/`$@`/parameter-operator behavior is subtle; regressions likely when editing parser paths.
  - **Environment interaction**: `${var:=word}` mutates process environment; command substitution also reconstructs env to drop `IFS`.
  - **Concurrency/MT concerns**: temporary in-place string edits during pattern-removal logic and environment dependence can be fragile in threaded contexts.
  - **Resource/perf**: repeated realloc, globbing, and process spawning can be expensive for large or adversarial inputs.

- **Study notes**
  - Trace flow from `wordexp` switch dispatch, then deep-dive `parse_dollars` because it fans out to most complex branches.
  - Validate behavior with test matrix: quoted/unquoted `$@`, `${...}` operators (`:-`, `:=`, `:?`, `:+`, `#`, `%` forms), command substitution newline trimming, and custom `IFS`.
  - Watch rollback/error paths (`do_error`) to understand ownership and partial-result handling for `WRDE_APPEND`/`WRDE_REUSE`.

---

### `sources/base-system/glibc/posix/wordexp.h`

- **Purpose**
  - Public API contract for POSIX word expansion in glibc.

- **Important symbols and configuration**
  - Flags enum: `WRDE_DOOFFS`, `WRDE_APPEND`, `WRDE_NOCMD`, `WRDE_REUSE`, `WRDE_SHOWERR`, `WRDE_UNDEF`.
  - Result struct: `wordexp_t` (`we_wordc`, `we_wordv`, `we_offs`).
  - Error codes: `WRDE_NOSPACE`, `WRDE_BADCHAR`, `WRDE_BADVAL`, `WRDE_CMDSUB`, `WRDE_SYNTAX` (and `WRDE_NOSYS` under XOPEN).
  - Function prototypes: `wordexp(...)`, `wordfree(...)`.

- **Dependencies**
  - Standard headers/macros: `<features.h>`, `<stddef.h>`, `__BEGIN_DECLS`/`__END_DECLS`.

- **Integration role**
  - Defines ABI/behavior surface that `wordexp.c` implements; consumers depend on these flags/codes for policy and error handling.

- **Risks / edge cases**
  - Misuse of flags can unintentionally enable shell execution (`WRDE_NOCMD` omitted).
  - Caller must correctly manage lifecycle with `wordfree`, especially with `WRDE_APPEND`/`WRDE_REUSE` flows.

- **Study notes**
  - Treat this header as the behavioral checklist when auditing implementation conformance in `wordexp.c`.
  - Cross-map each public error code to concrete return sites in parser/execution paths.

