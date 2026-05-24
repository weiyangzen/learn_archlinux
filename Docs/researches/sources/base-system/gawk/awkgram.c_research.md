# Research: sources/base-system/gawk/awkgram.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/gawk/awkgram.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/gawk/awkgram.c/chunk-09403a968cef-00001-of-00002_research.md` |
| 2 | 262144-274924 | `Docs/researches/chunks/sources/base-system/gawk/awkgram.c/chunk-09403a968cef-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-09403a968cef-00001-of-00002`

# Chunk Research: `sources/base-system/gawk/awkgram.c` (bytes `0-262144`)

## Scope
- Analyzed only the provided byte slice `0-262144` from `awkgram.c`.
- This chunk contains:
  - Bison-generated parser infrastructure (token/nonterminal enums, parse tables, `yyparse` engine).
  - A large set of grammar semantic actions (AWK AST/bytecode construction and validation).
  - Significant hand-written lexer/parser/runtime support code.
- This chunk ends mid-function (`list_merge`), so some helper implementations are incomplete in this slice.

## Visible APIs / Functions

### Public / externally visible symbols in-range
- `int yyparse(void)`
  - Bison pull parser entry point; drives shift/reduce loop and executes semantic actions.
- `int parse_program(INSTRUCTION **pcode, bool from_eval)`
  - Main parse orchestration API used by gawk parser pipeline.
- `void free_srcfile(SRCFILE *thisfile)`
- `SRCFILE *add_srcfile(enum srctype stype, char *src, SRCFILE *thisfile, bool *already_included, int *errcode)`
- `const char *getfname(NODE *(*fptr)(int), bool prepend_awk)`
- `void negate_num(NODE *n)`
- `void track_ext_func(const char *name)`
- `NODE *variable(int location, char *name, NODETYPE type)`
- `NODE *make_regnode(NODETYPE type, NODE *exp)`
- `void valinfo(NODE *n, Func_print print_func, FILE *fp)`
- `void dump_vars(const char *fname)`
- `void dump_funcs(void)`
- `void shadow_funcs(void)`

### Major static/internal functions defined in this chunk
- Error/reporting: `warning_ln`, `lintwarn_ln`, `error_ln`, `yyerror`, `print_included_from`.
- Program assembly: `mk_program`, `append_rule`, `mk_function`, `push_ns_onto_namespace_chain`.
- Source management: `do_add_srcfile`, `include_source`, `load_library`, `next_sourcefile`, `get_src_buf`.
- Lexical helpers: `tokexpand`, `check_bad_char`, `nextc`, `pushback`, `get_comment`, `allow_newline`, `newline_eof`, `yylex` (+ EBCDIC wrapper).
- Grammar expression/statement builders:
  - `snode`, `mk_rexp`, `mk_binary`, `mk_boolean`, `mk_condition`, `mk_assignment`, `optimize_assignment`, `mk_getline`, `mk_for_loop`.
  - `mk_expression_list`, `count_expressions`, `fix_break_continue`, `add_lint`, `make_assignable`.
- Function symbol tracking: `install_function`, `check_params`, `func_use`, `check_funcs`, `parms_shadow`, `param_sanity`.
- i18n extraction: `dumpintlstr`, `dumpintlstr2`.
- List primitives: `list_create`, `list_append`, `list_prepend` are fully visible; `list_merge` is truncated at chunk end.

## Visible Config / Data Structures / State

### Parser configuration and grammar metadata
- Bison identifiers: `YYBISON 30802`, `YYBISON_VERSION "3.8.2"`, LALR parser.
- Token kinds include AWK keywords/operators and gawk extensions:
  - Examples: `LEX_BEGINFILE`, `LEX_ENDFILE`, `LEX_INCLUDE`, `LEX_NSINCLUDE`, `LEX_NAMESPACE`, `LEX_EVAL`, `TYPED_REGEXP`, `SLASH_BEFORE_EQUAL`.
- Grammar cardinalities:
  - `YYNTOKENS 78`, `YYNNTS 72`, `YYNRULES 209`, `YYNSTATES 356`.
- Parse tables embedded: `yytranslate`, `yypact`, `yydefact`, `yytable`, `yycheck`, `yystos`, `yyr1`, `yyr2`.

### Parser/lexer global state
- Parsing context flags:
  - `want_source`, `want_namespace`, `want_regexp`, `want_param_names`, `in_function`.
- Lexing mode/state:
  - `in_print`, `in_parens`, `sub_counter`, `lexptr/lexend/lexeme`, `lexeof`, `lasttok`, `in_braces`, `firstline/lastline`, `eof_warned`.
- Control-flow permissions:
  - `break_allowed`, `continue_allowed` (incremented by entering loop/switch keywords, decremented on reductions).
- Namespace state:
  - `awk_namespace`, `current_namespace`, `namespace_changed`, `include_use_current_namespace`.
- Rule assembly state:
  - `rule`, `ruletab[]`, `rule_block[]`, `pending_comment`, `interblock_comment`, `outer_comment`, `trailing_comment`, `namespace_chain`.
- Jump target placeholders set up in `parse_program`:
  - `ip_rec`, `ip_newfile`, `ip_end`, `ip_endfile`, `ip_beginfile`, `ip_atexit`.

### Token table (`tokentab`) in-range
- Large static token/keyword/builtin registry including:
  - Keywords: `BEGIN`, `END`, `if`, `for`, `while`, `switch`, `namespace`, `include`, `load`, etc.
  - Builtins and extension builtins with arity flags and compatibility flags (`NOT_OLD`, `NOT_POSIX`, `GAWKX`, `DEBUG_USE`).
  - Optional MPFR alternate implementations via `ptr2` when `HAVE_MPFR`.

## Control Flow and Behavior

### 1. Top-level parse pipeline
- `parse_program` initializes global parsing state, creates non-local jump placeholders, selects first non-extension source file, then calls `yyparse`.
- After parse:
  - Builds final instruction list via `mk_program`.
  - Runs post-parse checks (`check_funcs`, parameter-name checks) when appropriate.
  - Sizes `args_array` using discovered `max_args`.
  - Returns nonzero on parse or semantic error count.

### 2. Bison reduction actions (core semantics)
- `yyparse` reduction switch includes full AWK grammar actions (in this chunk up through final grammar rule reductions):
  - Rule assembly (`pattern action`, `BEGIN/END/BEGINFILE/ENDFILE`).
  - Function definition prologue/body install and parameter handling.
  - `@include`, `@nsinclude`, `@load`, `@namespace` handling.
  - Statements and control flow (`if`, `switch`, `while`, `do-while`, `for`, `for (x in a)`).
  - `print/printf` argument/redirection semantics and optimizations.
  - Expression construction, assignments, concatenation, builtin calls, regex/dynregex handling.
  - Subscripts, delete forms, increment/decrement variants, field assignments.
- Many actions produce/merge instruction lists (`Op_list` chains) and set jump targets.

### 3. Program assembly (`mk_program`)
- Consolidates per-rule blocks (`BEGIN`, pattern-action, `END`, `BEGINFILE`, `ENDFILE`) into a single executable bytecode list.
- Handles two major contexts:
  - Main context (record-processing pipeline with `Op_get_record`, `Op_newfile`, beginfile/endfile transitions).
  - Non-main context (e.g., eval-like context) with simpler block concatenation.
- Ensures end-of-program cleanup (`Op_atexit`, `Op_stop`) and comment placement.

### 4. Source/include/load flow
- `add_srcfile` resolves source path via `find_source`, deduplicates includes/loaded libs in selected modes, and stores metadata (`stat`, mtime).
- `include_source` / `load_library` enforce mode restrictions (`do_traditional`, `do_posix`), preserve/restore scanner state, and optionally load shared libraries (`load_ext`).
- `next_sourcefile` transitions between source nodes; restores saved lexer pointers for paused include contexts.
- `get_src_buf` reads source incrementally and preserves current-line segments for precise diagnostics.

### 5. Lexer behavior (`yylex`)
- Handles:
  - Regex lexing with bracket/nesting/escape awareness (`want_regexp` mode).
  - String lexing including continuation behavior and i18n `_"..."` strings.
  - Numeric lexing with base detection and optional MPFR-backed constants.
  - Tokenization of operators, redirects, comments, newlines, and qualified identifiers.
  - Context-sensitive behavior: print redirection, `@` directives, namespace qualification, loop/switch permission checks.
- Uses token metadata from `tokentab` to emit keyword/builtin tokens and perform lint/compatibility warnings.

### 6. Bytecode optimization paths in-range
- Constant folding for numeric binary operations in `mk_binary`.
- Instruction specialization (`Op_plus_i`, `Op_mod_i`, etc.) when RHS is constant.
- Assignment peephole optimization in `optimize_assignment`:
  - `var = x` to `Op_store_var`.
  - `$n = x` to `Op_store_field` form.
  - simple `array[sub] = x` to `Op_store_sub` (with limitations).
  - concat self-assignment optimization `s = s t` via `Op_assign_concat`.
- Print-path optimization for plain `print` / `$0`-equivalent cases to `Op_K_print_rec`.

## Dependencies (observed in this slice)
- Internal gawk infrastructure via `awk.h`:
  - Node/instruction allocation and refcount helpers (`bcalloc`, `bcfree`, `make_number`, `dupnode`, `unref`, `install_symbol`, `lookup`, etc.).
  - Runtime helpers (`load_ext`, `find_source`, `files_are_same`, `srcopen`, `optimal_bufsize`, `set_current_namespace`, etc.).
- C library/system calls:
  - I/O: `read`, `close`, `fileno`, `fopen`, `fclose`, `fdopen`, `fgets`, `stat`.
  - Memory/string: `memcpy`, `memmove`, `memset`, `strcpy`, `strlen`, `strcmp`, `strchr`, `strcasecmp`.
  - Numeric: `atof`, `fmod` (declared `extern` in this file).
- Optional feature deps:
  - `HAVE_MPFR` for arbitrary precision number paths.
  - `USE_EBCDIC` alternate lexer translation wrapper.

## Risks / Notable Edge Cases in this Chunk

1. Hard exit on parse errors
- `yyerror` ends with `exit(EXIT_FAILURE)` instead of recoverable return; this is intentional behavior but makes parser embedding non-reentrant/non-library-like.

2. Global mutable parser state
- Heavy use of file/global state (`sourcefile`, namespace flags, jump placeholders, comment accumulators) implies non-thread-safe parsing and difficult reentrancy.

3. Complex context-sensitive lexing
- Behavior depends on mutable flags (`want_regexp`, `in_print`, `at_seen`, `want_namespace`), increasing risk of subtle regressions when grammar changes.

4. Include/source state preservation complexity
- Include processing stores/restores several lexer pointers and line state; bugs here can produce incorrect diagnostics or parse position drift.

5. Optimization correctness constraints
- Peephole optimizations in `optimize_assignment` rely on strict opcode patterns; future opcode sequence changes can silently disable or misapply optimizations.

6. Static warning suppression flags
- Multiple warnings use static booleans (`warned`) and therefore emit once per process, which may hide repeated issues in long-running/multi-parse scenarios.

7. Potential correctness typo in source
- The in-range preprocessor section shows:
  - `#ifdef HASHSIZE`
  - `undef HASHSIZE`
  - `#endif`
- `undef` without leading `#` is syntactically suspicious in C preprocessing and likely relies on surrounding generation context; should be verified in full source/toolchain behavior.

## Unresolved Cross-Chunk References
- This chunk ends inside `list_merge` (`/tmp/awkgram_chunk1.c` line ~8936), so its full behavior is not visible.
- Prototypes declared but implementations not present in this chunk (likely in chunk 2):
  - `set_namespace`, `change_namespace`, `set_profile_text`, `check_qualified_special`, `qualify_name`.
  - `read_one_line`, `one_line_close`, `merge_comments`, `make_braced_statements`.
- Several grammar/lexer paths call those missing implementations in this chunk, so full semantic verification needs chunk 2.

## Chunk Boundary Notes
- Byte-range end truncates function body (`list_merge`) and therefore also truncates any subsequent helper logic in full file order.
- No per-file merged report produced here (only this chunk report as requested).

### Chunk 2: `chunk-09403a968cef-00002-of-00002`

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
