# Research: sources/base-system/sudo/plugins/sudoers/toke.h

Source group: `group-008328-b17a3ea52345`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/toke.c`

**Purpose**
- Flex-generated lexer implementation for `sudoers` policy parsing (generated from `toke.l`), plus hand-written helper code appended after generated scanner.
- Converts input text into parser tokens (`WORD`, `COMMAND`, `DEFAULTS_*`, tags like `NOPASSWD`, `DIGEST`, etc.) and tracks parsing location for diagnostics.

**Important symbols / configuration**
- Flex namespace remapping (`yy*` -> `sudoers*`) avoids symbol collisions.
- Start conditions define lexer modes: `INITIAL`, `GOTDEFS`, `GOTCMND`, `GOTREGEX`, `INSTR`, `WANTDIGEST`, `GOTINC`, `EXPECTPATH`, etc.
- `YY_INPUT` is overridden to `sudoers_input()`, which reads line-by-line via `getdelim()`, normalizes newline handling, strips embedded NUL effects, and updates `sudolinebuf`.
- `YY_USER_ACTION` updates token column tracking (`sudolinebuf.toke_start/toke_end`).
- Global lexer state:
  - `sudolineno`, `sudoers`, `sudoers_search_path`, `sudoers_errstr`, `sudolinebuf`
  - mode flags `continued`, `sawspace`, `prev_state`, and `digest_type`.
- Include stack machinery:
  - `struct include_stack`, `struct path_list`
  - `push_include[_int]()`, `pop_include()`, `switch_dir()`, `read_dir_files()`
  - limits: `MAX_SUDOERS_DEPTH` = 128.

**Dependencies**
- System: `stdio`, `stdlib`, `string`, `dirent`, `stat`, `unistd`, `errno`, `ctype`.
- Sudo internals: `sudoers.h`, `toke.h`, `gram.h`, `sudo_digest.h`, `sudo_lbuf.h`, parser leak tracking and rcstring helpers.
- Parser coupling: token constants and semantic value handling (`sudoerslval`) expected by grammar/parser side.

**Integration role**
- Front door of sudoers parsing pipeline: feeds tokens to grammar parser, validates selected lexical forms early (IPv6 literals, regex in strict mode, digest lengths/encodings), and manages recursive include/include-dir file switching.

**Risks / sharp edges**
- Generated file: direct edits are brittle; source-of-truth is `toke.l`.
- Global mutable lexer state and non-reentrant behavior increase coupling and make concurrency unsafe.
- Include processing is complex (stack depth, refcounted paths, `keepopen` ownership), so error-path memory/FD handling is subtle.
- `includedir` filtering (ignores names with `.` and backup suffixes) can surprise operators.
- Tokenization around line continuation, regex mode, and quoted strings has many state transitions; regressions here can be hard to diagnose.

**Study notes**
- For maintainability, study `toke.l` rule sections (token actions around cases ~24–88) rather than giant DFA tables.
- High-value paths to trace: include handling, `Defaults` subtype detection, command/arg parsing (`GOTCMND`/`GOTREGEX`), and digest token flow (`WANTDIGEST`).

---

## `sources/base-system/sudo/plugins/sudoers/toke.h`

**Purpose**
- Shared lexer interface/header for sudoers parser components.

**Important symbols**
- `struct sudolinebuf`: line buffer and token-column metadata (`toke_start`, `toke_end`).
- Extern lexer state: `sudoers_errstr`, `sudolinebuf`, `sudolineno`, `sudoers_search_path`.
- Public lexer helper APIs: `append`, `fill`, `fill_args`, `fill_cmnd`, `ipv6_valid`, include push helpers, `init_lexer`, error emitters.
- `LEXTRACE(msg)` macro routes debug trace messages via `trace_print` callback if set.

**Dependencies**
- Requires surrounding sudo headers/types (`bool`, `size_t`, `sudo_printf0like`, parser config type).

**Integration role**
- Contract between lexer (`toke.c`) and parser/support code (`gram.*`, error/reporting, include handling).

**Risks / notes**
- Exposed globals make state sharing convenient but tightly coupled.
- `LEXTRACE` behavior depends on runtime `trace_print` pointer setup; tracing can be silently disabled if unset.

