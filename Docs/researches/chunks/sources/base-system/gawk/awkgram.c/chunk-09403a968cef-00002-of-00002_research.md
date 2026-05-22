# Chunk Research: `sources/base-system/gawk/awkgram.c` (bytes `262144-274924`)

## Scope
- Analyzed only the provided byte slice of `awkgram.c` (`262144-274924`).
- This slice starts at the tail of a list-merge helper and includes utility logic for token classification, builtin lookup/registration, identifier character checks, profiling-string setup, comment merging, and namespace/qualified-name handling.
- No whole-file reconciliation was attempted.

## Visible APIs / Functions

1. `check_special(const char *name) -> int`
- Binary-searches `tokentab` for `name`.
- Applies mode gating:
  - `do_traditional` adds `GAWKX` to disallowed flags.
  - `do_posix` adds `NOT_POSIX` to disallowed flags.
- Under `USE_EBCDIC`, one-time sorts `tokentab` via `qsort(..., tokcompare)`.
- Returns matching token index or `-1`.

2. `read_one_line(int fd, void *buffer, size_t count) -> ssize_t` (static)
- Debug-oriented line reader using a file-static `FILE *fp`.
- Lazily initializes `fp = fdopen(fd, "r")`.
- Reads one line with `fgets` into local `buf[BUFSIZ]`.
- Copies `strlen(buf)` bytes to caller `buffer`, returns copied length, or `0` on EOF.
- `count` argument is unused in this implementation.

3. `one_line_close(int fd) -> int` (static)
- Verifies `fp` exists and `fd == fileno(fp)`, else `fatal(...)`.
- Closes `fp`, resets static pointer to `NULL`, returns `fclose` result.

4. `lookup_builtin(const char *name) -> builtin_func_t`
- Strips `awk::` prefix if present.
- Uses `check_special(name)`; rejects non-special names.
- Accepts only token classes `LEX_BUILTIN` and `LEX_LENGTH`.
- Special-case maps `Op_sub_builtin` to `do_sub`.
- If `HAVE_MPFR` and `do_mpfr` and alternate function pointer `ptr2` is present, returns `ptr2`; otherwise returns `ptr`.

5. `install_builtins(void)`
- Iterates `tokentab` and registers symbols as `Node_builtin_func` via `install_symbol`.
- Skips entries flagged by:
  - always: `DEBUG_USE`
  - traditional mode: `GAWKX`
  - posix mode: `NOT_POSIX`
- Installs only classes `LEX_BUILTIN` and `LEX_LENGTH`.

6. `is_alpha(int c) -> bool`
- Locale-independent ASCII letter check using explicit `switch` over `A-Z` and `a-z`.

7. `is_alnum(int c) -> bool`
- Returns `is_alpha(c)` or digit check `'0' <= c && c <= '9'`.

8. `is_letter(int c) -> bool`
- Returns `is_alpha(c)` or underscore.

9. `is_identchar(int c) -> bool`
- Returns `is_alnum(c)` or underscore.

10. `set_profile_text(NODE *n, const char *str, size_t len) -> NODE *` (static)
- Active only when `do_pretty_print` is true.
- Allocates `len + 2` bytes for `n->stptr`, copies text, NUL-terminates, sets `n->stlen`.
- Marks node flags with `(NUMCONSTSTR | STRCUR)` and `n->stfmt = STFMT_UNUSED`.
- Under `HAVE_MPFR`, copies `MPFR_round_mode` into `n->strndmode`.
- Returns `n`.

11. `merge_comments(INSTRUCTION *c1, INSTRUCTION *c2)` (static)
- Requires `c1->opcode == Op_comment`.
- Merges text of `c1`, optional `c1->comment`, optional `c2`, optional `c2->comment` into one buffer.
- Sets `c1->memory->comment_type = BLOCK_COMMENT`.
- Replaces `c1->memory->stptr/stlen` with merged content.
- Releases merged-away nodes/memory (`unref`, `bcfree`).
- If `c2 == NULL`, still normalizes chained comments under `c1`.

12. `make_braced_statements(INSTRUCTION *lbrace, INSTRUCTION *stmts, INSTRUCTION *rbrace) -> INSTRUCTION *` (static)
- Ensures non-empty list: if `stmts == NULL`, creates `Op_no_op` list node.
- If `lbrace` exists, prepends its attached comment (if any), then prepends `lbrace` itself.
- Returns resulting statement list.
- `rbrace` is present but unused in visible body.

13. `validate_qualified_name(char *token) -> bool`
- If no `:` exists, returns true.
- Rejects qualified names in traditional/POSIX mode.
- Enforces `::` separator (not single `:`).
- Requires subordinate component to start with `is_letter(cp[2])`.
- Rejects names containing a second `:` after separator.
- Emits `error_ln(...)` and returns false on first failure.

14. `check_qualified_special(char *token) -> int` (static)
- Determines whether a simple/qualified name should be treated as special/reserved.
- Fast path: no colon and `current_namespace == awk_namespace` -> `check_special(token)`.
- For non-`awk` simple names: allows certain gawk-extension builtins to behave as non-special (`-1`) while keeping standard specials reserved.
- For qualified names:
  - Temporarily splits token in-place at first colon (`*end = '\0'`) into namespace/subname.
  - Validates namespace and subordinate parts against reserved-word rules.
  - Has explicit `awk::...` handling.
  - Restores `:` before returning.

15. `set_namespace(INSTRUCTION *ns, INSTRUCTION *comment)` (static)
- Returns immediately if `ns == NULL`.
- Rejects `@namespace` in traditional/POSIX mode with error and frees `ns`.
- Validates namespace identifier (`is_valid_identifier`) and not reserved (`check_special`), else errors and frees `ns`.
- Calls `push_ns_onto_namespace_chain(comment)`.
- Frees namespace token storage/instruction node after processing.
- Comment notes actual namespace switching occurs earlier elsewhere.

16. `change_namespace(const char *new_namespace)` (static)
- Returns early if invalid identifier or reserved special.
- If different from `current_namespace`, switches to:
  - `awk_namespace` directly, or
  - duplicated custom namespace string via `estrdup`.
- Sets `namespace_changed = true`.

17. `qualify_name(const char *name, size_t len) -> char *` (static)
- If already qualified (`:` present), returns duplicate as-is.
- If symbol lookup returns `Node_param_list`, returns unqualified duplicate.
- If current namespace is not `awk` and name is not all-uppercase, prefixes `current_namespace::`.
- Otherwise returns unqualified duplicate.

## Visible Data / Config / Globals
- Static file handle state for debug reader:
  - `static FILE *fp = NULL`.
- Global mode/config flags observed:
  - `do_traditional`, `do_posix`, `do_pretty_print`, `do_mpfr`, `namespace_changed`.
- Namespace globals observed:
  - `current_namespace`, `awk_namespace`.
- Token table + token metadata:
  - `tokentab[]` fields used: `operator`, `flags`, `class`, `value`, `ptr`, `ptr2`.
- Flag constants observed:
  - `GAWKX`, `NOT_POSIX`, `DEBUG_USE`, `NUMCONSTSTR`, `STRCUR`.
- Token classes / opcodes observed:
  - `LEX_BUILTIN`, `LEX_LENGTH`, `Op_sub_builtin`, `Op_comment`, `Op_no_op`.
- Node/instruction types observed:
  - `NODE`, `INSTRUCTION`, `Node_builtin_func`, `Node_param_list`, `BLOCK_COMMENT`.

## Control Flow Summary

1. Special token resolution path
- `check_special` performs binary search over `tokentab` and enforces mode-specific exclusion rules before returning an index.

2. Builtin resolution/registration path
- `lookup_builtin` maps a string (optionally prefixed with `awk::`) to callable builtin pointers, with MPFR-aware override selection.
- `install_builtins` walks all token definitions and installs allowed builtins into symbol table.

3. Identifier policy path
- `is_alpha/is_alnum/is_letter/is_identchar` implement locale-independent identifier character classification.

4. Qualified-name validation and reservation checks
- `validate_qualified_name` enforces syntax/policy of qualified names.
- `check_qualified_special` enforces namespace-specific reserved-word behavior and returns special-token index or `-1`.

5. Namespace management path
- `set_namespace` validates and records namespace directive context, while comments indicate actual namespace switch is done earlier.
- `change_namespace` mutates active namespace state when input is valid and non-reserved.
- `qualify_name` auto-prefixes symbols with current namespace under specific conditions.

6. Comment normalization path
- `merge_comments` flattens comment chains into a single block-comment payload and cleans up secondary nodes.
- `make_braced_statements` guarantees a statement list and prepends brace/comment metadata.

## Dependencies (Only Visible in This Slice)
- Standard/POSIX C APIs: `qsort`, `strcmp`, `strncmp`, `strchr`, `strlen`, `strcpy`, `strcat`, `sprintf`, `memcpy`, `fdopen`, `fgets`, `fileno`, `fclose`, `strerror`.
- Memory/lifecycle helpers: `emalloc`, `efree`, `estrdup`, `unref`, `bcfree`, `free`.
- Diagnostics/control helpers: `error_ln`, `fatal`, `gawk_exit`, `cant_happen`.
- Symbol/namespace helpers: `install_symbol`, `lookup`, `set_current_namespace`, `push_ns_onto_namespace_chain`, `is_valid_identifier`, `is_all_upper`.

## Risks and Edge Cases in This Chunk

1. `read_one_line` ignores destination size
- Function copies `strlen(buf)` bytes into `buffer` and does not use `count`.
- If caller provides a smaller buffer than a read line, overflow risk exists.

2. Static `fp` makes debug reader non-reentrant
- Single process-global file handle state means concurrent/multiple independent read streams are not supported.
- `one_line_close` hard-fails if descriptor mismatch occurs.

3. In-place mutation in `check_qualified_special`
- Temporarily writes NUL into `token` at `:` and restores later.
- Requires mutable storage and careful future maintenance to avoid restoration bypasses.

4. `make_braced_statements` has unused `rbrace`
- API/function-body mismatch may reflect design symmetry, but can mislead maintainers and static analysis.

5. `merge_comments` uses C-string ops after manual length accounting
- Allocation is length-based, but concatenation relies on proper NUL-termination and consistent internal string invariants.

## Unresolved Cross-Chunk References
- Full `tokentab` declaration/order guarantees and `tokcompare` behavior are outside this slice.
- Exact contracts for `INSTRUCTION`, `NODE`, reference counting (`unref`), and `bcfree` allocator semantics are outside this slice.
- Parser/lexer call sites that invoke `merge_comments`, `make_braced_statements`, `set_namespace`, and `qualify_name` are outside this byte range.
- Comment in `set_namespace` states actual namespace switching occurs earlier (production + `yylex()`), but that logic is not visible in this chunk.

## Contract Notes
- Only this chunk output file was modified.
- No merged per-file report was created.
