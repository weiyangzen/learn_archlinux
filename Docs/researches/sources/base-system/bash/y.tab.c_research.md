# Research: sources/base-system/bash/y.tab.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bash/y.tab.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bash/y.tab.c/chunk-d6be8f0551c3-00001-of-00002_research.md` |
| 2 | 262144-318401 | `Docs/researches/chunks/sources/base-system/bash/y.tab.c/chunk-d6be8f0551c3-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d6be8f0551c3-00001-of-00002`

# Chunk Research: `sources/base-system/bash/y.tab.c` (chunk-d6be8f0551c3-00001-of-00002)

## Scope
- Source file: `sources/base-system/bash/y.tab.c`
- Byte range analyzed: `0-262144`
- Chunk size: `262144` bytes of `318401` total bytes
- Approximate line coverage in this chunk: `1-7849`
- Chunk ends mid-function/mid-conditional region at line `7849` (`#endif /* EXTENDED_GLOB */` inside `read_token_word`), so lexical parsing logic continues in next chunk.

## High-Level Role of This Chunk
This chunk contains most of Bash parser front-end plumbing generated from `parse.y` through Bison (`GNU Bison 3.8.2`) and a large portion of Bash-specific lexical/parser runtime integration:
- Bison parser declarations/tables/scaffolding and `yyparse` core loop.
- Global parser state and token/state tracking variables.
- Input source abstraction (`string`, `stream`, `readline`), stream stack push/pop.
- Shell line buffering and character-level input (`shell_getc`/`shell_ungetc`).
- Here-doc queueing and collection orchestration.
- Tokenization core (`yylex`, `read_token`, beginning of `read_token_word`).
- Recursive parsing helpers for substitutions and grouped constructs (`parse_matched_pair`, `parse_comsub`, `xparse_dolparen`, conditional mini-parser).

## Visible APIs / Data / Config Surfaces

### 1) Generated parser interface and token ABI
- Token enum and token IDs are exported (`enum yytokentype`) including grammar keywords and multi-char operators: `IF`, `THEN`, `CASE`, `FOR`, `TIME`, `WORD`, `ASSIGNMENT_WORD`, `ARITH_CMD`, `COND_CMD`, `LESS_LESS`, `AND_GREATER_GREATER`, `DOLPAREN`, `DOLBRACE`, `yacc_EOF` (`y.tab.c:462+`).
- Semantic value union `YYSTYPE` includes `WORD_DESC*`, `WORD_LIST*`, `COMMAND*`, `REDIRECT*`, etc. (`y.tab.c:577+`).
- Global parser symbols: `yyparse()`, `yychar`, `yylval`, `yynerrs`, and optional `yydebug` (`y.tab.c:601`, `1743`, `1746`, `1748`, `1693`).

### 2) Parser runtime state variables (observable mutable config/state)
- Prompt and prompt-expansion flags:
  - `primary_prompt`, `secondary_prompt`, `ps1_prompt`, `ps2_prompt`, `ps0_prompt`
  - `prompt_string_pointer`, `current_prompt_string`
  - `promptvars=1`, `extended_quote=1` (`y.tab.c:300-326`).
- Alias and parse progression flags:
  - `expand_aliases=0`, `parser_state`, `current_token`, `last_read_token`, `token_before_that`, `two_tokens_ago`, `token_to_read` (`y.tab.c:315`, `338-418`).
- Here-doc state:
  - `redir_stack[HEREDOC_MAX]`, `need_here_doc`, `heredoc_string` (`y.tab.c:345-349`).
- Input line buffers and cursors:
  - `shell_input_line`, `shell_input_line_index`, `shell_input_line_size`, `shell_input_line_len`, `shell_input_line_terminator` (`y.tab.c:352-359`).
- Compound command line-number stack:
  - `compoundcmd_lineno[MAX_COMPOUND_NEST+1]`, `compoundcmd_top`, `MAX_COMPOUND_NEST=256` (`y.tab.c:407-409`).

### 3) Input abstraction API surface
This chunk exposes and/or implements reusable input-manipulation entry points used by parser/evaluator:
- `initialize_bash_input`, `init_yy_io`, `yy_input_name`
- `with_input_from_stdin`, `with_input_from_string`, `with_input_from_stream`
- `push_stream`, `pop_stream`, `stream_on_stack`
- `save_token_state`, `restore_token_state`
- `parser_expanding_alias`, `parser_save_alias`, `parser_restore_alias`, `free_pushed_string_input`
- `clear_shell_input_line`, `parser_remaining_input`
- `execute_variable_command`, `push_token`

These form the file’s practical “module API” for higher-level shell components.

### 4) Compile-time feature gates / dependencies
Large behavior branches depend on compile-time macros seen in this chunk:
- `READLINE`, `HISTORY`, `JOB_CONTROL`, `ALIAS`, `PROMPT_STRING_DECODE`, `HANDLE_MULTIBYTE`, `EXTENDED_GLOB`, `COND_COMMAND`, `COND_REGEXP`, `DPAREN_ARITHMETIC`, `ARITH_FOR_COMMAND`, `PROCESS_SUBSTITUTION`, `TRANSLATABLE_STRINGS`.
- Macro constants exposed for parser internal protocol:
  - `RE_READ_TOKEN=-99`, `NO_EXPANSION=-100`, `END_ALIAS=-2` (`y.tab.c:147-150`)
  - parser flag groups `P_*` and lexical state flags `LEX_*` (`y.tab.c:6184+`, `6194+`).

## Control Flow and Parsing Mechanics

### A) Bison parse engine (`yyparse`) + Bash lexer integration
- `yyparse` is standard pull-parser loop with dynamic stack growth, state transitions, reductions, and error pathing (`y.tab.c:1757+`).
- Lexical source for `yyparse` is `yylex` (`y.tab.c:5413+`):
  - prompts/checks mail in interactive mode,
  - updates token history (`two_tokens_ago`, `token_before_that`, `last_read_token`, `current_token`),
  - calls `read_token(READ)`,
  - maps negative token errors to `YYEOF`/`YYUNDEF` (`y.tab.c:5413-5453`).

### B) Input line acquisition pipeline
1. Low-level char source abstraction: `yy_getc`/`yy_ungetc` dispatch through current `bash_input.getter/ungetter` (`y.tab.c:3965-3984`).
2. For stream/string/readline input, specific getters provide buffering and retry behavior.
3. `shell_getc` is the central read path for shell grammar (`y.tab.c:4833+`):
   - handles prompting, job cleanup/notify, terminal resize checks, history preprocessing,
   - manages `shell_input_line` allocation/truncation guard,
   - appends synthetic newline if necessary,
   - handles alias-pushed input overlays and one-char lookbehind via `eol_ungetc_lookahead`.
4. `shell_ungetc` and `shell_ungets` support token lookback and pushback of larger strings (`y.tab.c:5272+`, `5282+`).

### C) Alias expansion and pushed-string stack model
- Alias expansion is implemented by temporarily replacing the active `shell_input_line` via `push_string`, then restoring with `pop_string` when consumed (`y.tab.c:4404-4471`).
- `alias_expand_token` decides whether to expand based on parse position and recursion guard `AL_BEINGEXPANDED` (`y.tab.c:5607+`).
- `shell_getc` contains careful end-of-alias behavior to insert delimiting space once (`PST_ENDALIAS`) and prevent recursive re-expansion races (`y.tab.c:5160+`).

### D) Token classification and grammar-sensitive rewrites
- `read_token` is the main tokenizer state machine (`y.tab.c:5915+`):
  - handles RESET mode,
  - applies queued `token_to_read`,
  - invokes conditional mini-parser when in `PST_CONDCMD` state,
  - scans comments/newlines/metacharacter pairs,
  - dispatches to `read_token_word` for general words.
- `special_case_tokens` rewrites context-sensitive tokens (`in`, `do`, `esac`, `{`, `}`, `time -p`, `time --`, `]]`) based on parser state and token history (`y.tab.c:5724+`).
- `CHECK_FOR_RESERVED_WORD` macro maps bare words to reserved words only in acceptable contexts and mutates parse-state flags (`PST_CASEPAT`, `PST_CONDCMD`, etc.) (`y.tab.c:5527+`).

### E) Here-document handling flow
- Parser defers here-doc bodies by stacking redirect nodes in `push_heredoc` (`y.tab.c:5464+`).
- On newline token boundary, `read_token` triggers `gather_here_documents()` if pending (`y.tab.c:6004-6017`).
- `gather_here_documents` iterates queued redirects under `PST_HEREDOC` mode and invokes `make_here_document` (`y.tab.c:5478-5496`).

### F) Recursive parse helpers for nested constructs
- `parse_matched_pair` (`y.tab.c:6235+`) handles paired delimiters with nested recursion, comment handling, escape semantics, `$'...'` ANSI-C translation, locale translation (`$"..."`), `${...}` sub-states, and optional process substitution triggers.
- `parse_comsub` (`y.tab.c:6809+`) performs recursive parse of command substitutions by:
  - saving/restoring parser state,
  - forcing `PST_CMDSUBST|PST_EOFTOKEN|PST_NOEXPAND` and optionally `PST_FUNSUBST`,
  - invoking `yyparse`,
  - serializing parsed command back with `print_comsub`,
  - returning a normalized string terminated by the substitution closer.
- `xparse_dolparen` and `parse_string_to_command` provide alternate recursive entry points for parse-from-string use cases (`y.tab.c:7045+`, `7191+`).

### G) Conditional command mini-parser (`[[ ... ]]`)
- `cond_expr -> cond_or -> cond_and -> cond_term` recursive-descent chain parses boolean expression grammar and builds `COND_COM` nodes (`y.tab.c:7390+`).
- Handles unary/binary operators, grouping, `!`, pattern/regex modes (`PST_EXTPAT`/`PST_REGEXP`), and detailed error reporting.

## Dependency Surface (Visible in This Chunk)

### Internal headers/modules this chunk directly depends on
- Core shell/parser/runtime: `shell.h`, `parser.h`, `execute_cmd.h`, `trap.h`, `flags.h`, `test.h`, `mailcheck.h`.
- Memory/util: `memalloc.h`, `typemax.h`, `chartypes.h`, `shmbutil.h`.
- Builtins: `builtins.h`, `builtins/common.h`, `builtins/builtext.h`.
- Optional modules by feature macros:
  - `readline/readline.h`, `readline/history.h`, `bashline.h`, `bashhist.h`
  - `jobs.h`
  - `alias.h`
  - prompt decode/time/path headers.

### External/library touchpoints
- stdio/signal/errno/unistd/locale APIs.
- Readline entrypoints (`readline`, signal wrappers).
- history preprocessing (`pre_process_line`, `maybe_add_history`).

## Risks and Notable Issues in This Chunk

1. Potentially invalid expression in `parse_dparen` arithmetic-for line tracking
- Code shows `arith_for_lineno = compoundcmd_top[compoundcmd_lineno].lineno;` (`y.tab.c:7269`).
- As visible, this indexes scalar `compoundcmd_top` as an array and uses array `compoundcmd_lineno` as index; that appears structurally wrong and likely intended to be `compoundcmd_lineno[compoundcmd_top].lineno`.
- Risk: compile failure or incorrect line tracking if this text is exactly as compiled.

2. Deep global mutable state
- Parser behavior relies on many globals (`parser_state`, token history vars, here-doc counters, input buffers, alias stacks).
- Risk: high coupling; recursive parse entrypoints must carefully save/restore state or leak context.

3. Complexity in alias/newline/backslash handling
- `shell_getc` has multiple edge-case branches around alias expansion, injected spaces, quoted newline removal, and pushed string stack semantics.
- Risk: subtle regressions in token boundaries or history behavior when modifying adjacent logic.

4. Long-line memory pressure and truncation path
- `shell_getc` includes overflow-protection and `truncating` behavior for extreme line sizes.
- Risk: behavior on pathological inputs can differ from normal path (line truncation warnings and possible semantic differences).

5. Recursive parser invocation error handling
- `parse_comsub`/`xparse_dolparen` mix negative return codes, top-level jumps, and state restoration.
- Risk: difficult control-flow reasoning during nonlocal exits (`jump_to_top_level`) and interactive vs non-interactive modes.

## Unresolved Cross-Chunk References / Continuations

Because this chunk ends at line `7849`, the following are incomplete here and must be resolved by chunk `00002-of-00002`:
- `read_token_word` is mid-implementation and not complete in this chunk; final word-token classification (`WORD` vs `ASSIGNMENT_WORD` vs `NUMBER`, delimiter termination, substitution handling completion) is unresolved.
- Any functions defined after line `7849` (including parse helpers declared earlier but not yet reached, if any) are outside this chunk.
- Final file tail (remaining parser support code and any trailing helper logic) is not visible in this chunk.

## Merge Notes for Per-File Synthesis
- This report is intentionally chunk-scoped and does not produce a full-file conclusion.
- During merge, reconcile:
  - completion details of `read_token_word`,
  - whether the `parse_dparen` line expression remains as-is or is corrected/conditioned later,
  - any additional late-file parser APIs or cleanup/error paths appearing in chunk 2.

### Chunk 2: `chunk-d6be8f0551c3-00002-of-00002`

# Chunk Research: `sources/base-system/bash/y.tab.c` (chunk-d6be8f0551c3-00002-of-00002)

## Scope
- Source file: `sources/base-system/bash/y.tab.c`
- Byte range analyzed: `262144-318401`
- Chunk size: `56257` bytes
- Approximate line coverage in this chunk: `~7850-~9890` (starts mid-function and ends at file end)
- Chunk starts in the middle of `read_token_word` and includes the end of the file.

## High-Level Role of This Chunk
This chunk completes the lexer word-token path and contains parser-adjacent runtime support:
- Final half of `read_token_word` (complex token assembly, reserved-word/alias handling, assignment classification).
- Reserved word acceptance helpers (`reserved_word_acceptable`, `find_reserved_word`, command-position query API).
- History newline/semicolon delimiting policy (`history_delimiting_chars`).
- Prompt refresh/printing and full prompt escape decoding (`decode_prompt_string`).
- Syntax error reporting (`yyerror`, `report_syntax_error`, token reconstruction helpers).
- EOF/`ignoreeof` interactive behavior.
- String parsing utilities for compound assignments and recursive parse contexts (`parse_string_to_word_list`, `parse_compound_assignment`).
- Parser/input state save-restore snapshots and cleanup (`save_parser_state`, `restore_parser_state`, `flush_parser_state`, line state helpers).
- Final multibyte input-property calculator (`set_line_mbstate`), which is the file terminus.

## Visible APIs / Config / Data in This Chunk

### Exported or externally-usable functions
- `find_reserved_word(const char *tokstr)`
- `parser_in_command_position(void)`
- `get_current_prompt_level(void)`
- `set_current_prompt_level(int x)`
- `decode_prompt_string(char *string, int is_prompt)`
- `yyerror(const char *msg)`
- `handle_ignoreeof(int reset_prompt)`
- `parse_string_to_word_list(char *s, int flags, const char *whom)`
- `save_parser_state(sh_parser_state_t *ps)`
- `restore_parser_state(sh_parser_state_t *ps)`
- `uw_restore_parser_state(void *ps)`
- `flush_parser_state(sh_parser_state_t *ps)`
- `save_input_line_state(sh_input_line_state_t *ls)`
- `restore_input_line_state(sh_input_line_state_t *ls)`

These functions form a significant parser-service API used by other shell subsystems (prompt expansion, completion, nested parsing, unwind protection, and interactive control).

### Static/internal functions and data surfaces
- `set_compoundcmd_top`, `reserved_word_acceptable`
- `history_delimiting_chars` and helper token arrays:
  - `no_semi_successors[]`
  - `no_semi_predecessors[]`
- `prompt_again`, `print_prompt`, `prompt_history_number`
- `error_token_from_token`, `error_token_from_text`, `print_offending_line`, `report_syntax_error`
- `handle_eof_input_unit`
- `parse_compound_assignment`
- `set_line_mbstate` (under `HANDLE_MULTIBYTE`)

### Global config/state values introduced or finalized here
- `ignoreeof` default: `0`
- `eof_encountered` runtime counter
- `eof_encountered_limit` default: `10`
- `parse_string_error` static sentinel object

## Control Flow and Behavior Details

### 1) Completion of `read_token_word` path
This chunk begins inside the core token-scanning loop and includes its completion.

Key behaviors completed here:
- Handles shell expansion introducers after a non-single-quote delimiter:
  - `$(...)`, `${...}`, `$[...]`, `<(...)`, `>(...)` (via `parse_comsub` / `parse_matched_pair`).
  - Distinguishes `${...}` function-substitution style using `FUNSUB_CHAR` lookahead.
- Handles `$'...'` and (when enabled) `$"..."` quoted strings:
  - ANSI-C expansion through `ansiexpand`, then requoting with `sh_single_quote`.
  - Locale translation path with `locale_expand`, with single-quote vs double-quote output depending on `singlequote_translations` and content change.
- Handles `$$` as a special lexical pair.
- Under `ARRAY_VARS`, parses:
  - array subscripts `[ ... ]` in assignment contexts (`P_ARRAYSUB`),
  - compound array assignment after `=` followed by `(` using `parse_compound_assignment`.
- Breaks token on shell metacharacters once not inside a multi-char word construct.
- Escapes internal control bytes (`CTLESC`, `CTLNUL`) while storing token text.
- Final classification:
  - `NUMBER` for redirection-number contexts,
  - special-case/reserved word tokens,
  - alias expansion (`alias_expand_token`) gated by `expand_aliases && quoted == 0`,
  - default `WORD` vs `ASSIGNMENT_WORD` with flagging on `WORD_DESC`.
- Assignment/builtin contextual flags:
  - Sets `W_ASSIGNMENT`, `W_NOSPLIT`, `W_NOGLOB`, `W_NOBRACE` as applicable.
  - Uses builtin metadata (`ASSIGNMENT_BUILTIN`) and `eval`/`let`/`command` checks to maintain `PST_ASSIGNOK` and `PST_CMDBLTIN`.
- Redirection word handling:
  - Converts `{name}` before `<`/`>` into `REDIR_WORD` if identifier/array-reference validation succeeds.
- Tracks compound-command starts (`set_compoundcmd_top`) and parser expectations after `FUNCTION`/`FOR`/`CASE`/`SELECT` tokens.

### 2) Reserved-word acceptance and lookup
- `reserved_word_acceptable` returns whether parser context allows reserved-word recognition after a given token.
- Includes explicit token whitelist and special cases depending on prior tokens (`COPROC`, `FUNCTION`).
- `find_reserved_word` linearly searches `word_token_alist` for exact match.
- `parser_in_command_position` exposes `command_token_position(last_read_token)` to external consumers (notably completion).

### 3) History delimiter policy
`history_delimiting_chars(const char *line)` decides whether a continued multi-line history entry uses `" "`, `"; "`, `"\n"`, or `""`.

Decision factors include:
- Current delimiter stack (quoted regions, parenthesized contexts).
- Here-doc state (`PST_HEREDOC`, `need_here_doc`, `here_doc_first_line`, `last_was_heredoc`).
- Compound-assignment mode (`PST_COMPASSIGN`).
- Function-definition heuristics around `()` and `function name` forms.
- Case/for syntactic contexts (`PST_CASESTMT`, `FOR` + possible `in`).
- Safeguards against semicolon insertion before operators that cannot follow semicolons.

This is primarily behavior-shaping for command-oriented history fidelity rather than parsing correctness.

### 4) Prompt lifecycle and prompt-string decoding
- `prompt_again(int force)` computes and installs current prompt decode for PS1/PS2/PS0 flow.
- `get_current_prompt_level` and `set_current_prompt_level` abstract PS1 vs PS2 selection.
- `decode_prompt_string` implements backslash escape language for prompts, including:
  - time/date escapes (`\d`, `\t`, `\T`, `\@`, `\A`, `\D{fmt}`),
  - identity/context (`\u`, `\h`, `\H`, `\s`, `\w`, `\W`, `\l`, `\j`),
  - counters (`\!`, `\#`),
  - privilege marker (`\$`),
  - control escapes and readline non-printing markers (`\[`, `\]`).
- Then performs second-stage expansion:
  - if `promptvars || posixly_correct`: `expand_prompt_string(..., Q_DOUBLE_QUOTES, ...)`, with preservation/restoration of last-command status variables and lastarg.
  - otherwise dequotes with `dequote_string`.
- Uses a temporary delimiter stack (`temp_dstack`) to isolate parser quote state from embedded command substitutions in prompts.

### 5) Error handling flow
- `yyerror` delegates to `report_syntax_error(NULL)` unless `PST_NOERROR`, then calls `reset_parser`.
- `report_syntax_error` has layered diagnostics:
  1. explicit caller-provided message,
  2. token-derived message from `current_token`/`yylval` (`error_token_from_token`),
  3. text-derived guess from `shell_input_line` near cursor (`error_token_from_text`),
  4. EOF-specific diagnostics (matching token or unclosed compound command origin line via `compoundcmd_lineno`).
- Non-interactive mode prints offending line text.
- Sets `last_command_exit_value` as `EX_BADSYNTAX` when executing builtin parse-and-execute path, otherwise `EX_BADUSAGE`; synchronizes pipe status.
- `discard_parser_constructs(int error_p)` is currently a stub (empty body).

### 6) EOF and `ignoreeof`
- `handle_ignoreeof(reset_prompt)` increments `eof_encountered` up to limit and prompts user to type `exit` or `logout`.
- Resets parser token state and optionally resets prompt pointer.
- `handle_eof_input_unit`:
  - interactive: can ignore EOF when configured; otherwise resets parser and invokes `exit_builtin`.
  - non-interactive: sets `EOF_Reached=1`.

### 7) Parsing strings into word lists / compound assignments
- `parse_string_to_word_list`:
  - saves parser state, disables history, pushes string input stream, optionally enables compound-assignment reparsing flags,
  - reads tokens until EOF/newline-end,
  - accepts only `WORD`/`ASSIGNMENT_WORD`, otherwise triggers syntax error and top-level jump.
- `parse_compound_assignment`:
  - parses until `)` from current input source,
  - allows newlines and prompt refreshes,
  - handles alias-pushed-string edge cases by preserving/restoring `pushed_string_list` pointer coherently,
  - returns flattened string representation of collected words.

Both rely on non-local control flow (`jump_to_top_level`) on failure.

### 8) Parser and input state snapshots
- `save_parser_state` captures parse flags, token state, prompt/history flags, here-doc queue, alias pushed strings, token buffers, and selected runtime values.
- It intentionally nulls active `token`/buffer to force reallocation after snapshot.
- `restore_parser_state` rehydrates full snapshot, including token buffer ownership and here-doc stack copy.
- `flush_parser_state` frees alloc-owned members in a saved snapshot (token_state, pipestatus array when enabled, token copy).
- `save_input_line_state`/`restore_input_line_state` move shell input buffers in/out of snapshot structs, including multibyte property buffer when enabled.

### 9) Multibyte property calculation
- `set_line_mbstate` allocates/resizes `shell_input_line_property` to mirror byte positions of `shell_input_line`.
- For each byte, stores a property value indicating multibyte-sequence boundary/progression status.
- Fast-path for single-byte locales (`locale_mb_cur_max == 1`).
- UTF-8 specific handling via `utf8_mblen`; otherwise uses `mbrlen` with `mbstate_t` carryover.
- Contains memory-throttling logic with `MAX_PROPSIZE` threshold.

## Dependencies in This Chunk

### Internal/runtime dependencies referenced here
- Lexer/parser shared globals and helpers from earlier in file or other modules:
  - token stacks and parse flags (`parser_state`, `last_read_token`, `token_before_that`, etc.)
  - alias hooks (`expanding_alias`, `parser_save_alias`, `parser_restore_alias`)
  - word constructors and expansion functions (`alloc_word_desc`, `make_word_list`, `expand_prompt_string`, `dispose_words`, `string_list`)
  - error/status functions (`parser_error`, `set_pipestatus_from_exit`, `set_exit_status`, `jump_to_top_level`, `top_level_cleanup`)
- Builtin metadata and invocation:
  - `builtin_address_internal`, `exit_builtin`, `ASSIGNMENT_BUILTIN`.
- History/readline functions under compile-time gates:
  - `history_number`, `previous_history`, `using_history`, readline prompt ignore markers.

### Compile-time feature gates active in this chunk
- `TRANSLATABLE_STRINGS`
- `ARRAY_VARS`
- `ALIAS`
- `HISTORY`
- `READLINE`
- `PROMPT_STRING_DECODE`
- `HANDLE_MULTIBYTE`
- `BANG_HISTORY`
- `DPAREN_ARITHMETIC` (in parser-state save/restore pushed strings path)

## Risks and Notable Issues

1. Empty cleanup stub
- `discard_parser_constructs(int error_p)` is empty despite comment indicating intended cleanup responsibilities.
- Risk: hidden reliance on other cleanup paths; future maintainers may assume this function performs reclamation.

2. Non-local control flow complexity
- `parse_string_to_word_list` and `parse_compound_assignment` can call `jump_to_top_level(...)` after manipulating parser/input state.
- Risk: difficult reasoning about ownership/lifetime correctness when extending this path.

3. High context sensitivity in token classification
- `read_token_word` final token type and flags depend on many globals and parser-state bits.
- Risk: small modifications may regress shell grammar edge cases (assignment words, redirection words, alias timing, reserved words).

4. Prompt decoding performs expansion and command substitution
- `decode_prompt_string` intentionally runs expansion logic and temporarily swaps delimiter stack.
- Risk: subtle security/escaping pitfalls if quoting behavior changes; correctness tightly coupled to `Q_DOUBLE_QUOTES` and helper quote functions.

5. Multibyte state and byte-index math
- `set_line_mbstate` mixes UTF-8 special path and generic `mbrlen` path with state carryover and partial-sequence handling.
- Risk: off-by-one/invalid-sequence corner cases are easy to introduce and hard to test.

6. Known inline uncertainty markers (`XXX`)
- Several comments explicitly flag uncertainty or future review points (e.g., reset behavior at EOF in compound assignment parse, mbrlen optimization, parser state restoration notes).
- Risk: these are maintenance hotspots.

## Unresolved Cross-Chunk References

This chunk begins mid-`read_token_word`; therefore it relies on earlier-chunk setup that is not repeated here:
- Entry conditions and local variable initialization for `read_token_word` are defined in chunk `00001`.
- Macros and helpers used heavily here but defined earlier/outside this slice (`CHECK_FOR_RESERVED_WORD`, `MBTEST`, `assignment_acceptable`, `command_token_position`, etc.).

External-module definitions not present in this chunk (must be resolved at full-file or repository level):
- Expansion helpers: `expand_prompt_string`, `ansiexpand`, `locale_expand`, quoting helpers.
- Error/status and unwind functions: `parser_error`, `jump_to_top_level`, `set_pipestatus_from_exit`, `reset_parser`.
- Builtin and alias subsystems: `builtin_address_internal`, alias state APIs.

File-end note:
- This is the terminal chunk and reaches the physical end of `y.tab.c` (`#endif /* HANDLE_MULTIBYTE */`). There is no forward unresolved intra-file continuation after this chunk.

## Merge Notes for Per-File Synthesis
- Do not treat this chunk in isolation for `read_token_word`; merge with chunk `00001` for full lexical function reasoning.
- Consolidate parser-state snapshot semantics from this chunk with input/token management earlier in file.
- Include both chunk findings when summarizing parser error handling and interactive prompt/history behavior.
