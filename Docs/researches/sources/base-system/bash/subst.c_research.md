# Research: sources/base-system/bash/subst.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bash/subst.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bash/subst.c/chunk-000e3c92d432-00001-of-00002_research.md` |
| 2 | 262144-383471 | `Docs/researches/chunks/sources/base-system/bash/subst.c/chunk-000e3c92d432-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-000e3c92d432-00001-of-00002`

# Chunk Research: `sources/base-system/bash/subst.c` (chunk `chunk-000e3c92d432-00001-of-00002`)

## Scope
- Source path: `sources/base-system/bash/subst.c`
- Byte range analyzed: `0-262144`
- Chunk length: `262,144` bytes
- Full file size: `383,471` bytes
- This report covers only this chunk and does not infer implementation details beyond this range.

## High-Level Role of This Chunk
This chunk contains most of Bash's substitution engine plumbing, including:
- lexical/quote-aware scanners,
- extraction for `${...}`, `$(...)`, `` `...` ``, `$'...'`, process substitution text capture,
- assignment RHS expansion and binding logic,
- conversion between `WORD_LIST` and strings,
- `$@`/`$*` semantics across quoting/splitting contexts,
- pattern removal/substitution helpers,
- command substitution and process-substitution runtime machinery,
- major portions of `${parameter...}` operation handling (length, substring, transforms, indirection, `:=` RHS assignment).

The chunk ends in the middle of `parameter_brace_patsub()`.

## Visible APIs / Symbols

### Global state/config exported in this chunk
- Command substitution state:
  - `pid_t last_command_subst_pid`
  - `pid_t current_command_subst_pid`
  - `int last_command_subst_status`
- IFS state:
  - `SHELL_VAR *ifs_var`
  - `char *ifs_value`
  - `unsigned char ifs_cmap[UCHAR_MAX + 1]`
  - `int ifs_is_set, ifs_is_null`
  - multibyte first-char cache: `ifs_firstc`, `ifs_firstc_len` (or single-byte `ifs_firstc`)
- behavioral toggles:
  - `int inherit_errexit`
  - `int assigning_in_environment`
  - `WORD_LIST *subst_assign_varlist`
  - `int no_longjmp_on_fatal_error`
  - `int allow_null_glob_expansion`
  - `int fail_glob_expansion`
  - `int patsub_replacement`
  - `int executing_funsub`

### Important public/non-static functions visible in this chunk
- Extraction/parsing helpers:
  - `extract_command_subst`, `extract_function_subst`, `extract_arithmetic_subst`
  - `extract_process_subst` (when `PROCESS_SUBSTITUTION`)
  - `extract_dollar_brace_string`
  - `skip_to_delim`, `skip_to_histexp` (history enabled)
  - `skipsubscript` (array builds)
- Assignment API:
  - `do_assignment`, `do_word_assignment`, `do_assignment_no_expand`
- Word/string expansion APIs:
  - `expand_string_to_string`, `expand_string_unsplit_to_string`, `expand_assignment_string_to_string`
  - `expand_arith_string`, `expand_string_dollar_quote`
  - `expand_string_unsplit`, `expand_string_assignment`, `expand_prompt_string`, `expand_string`
  - `expand_word`, `expand_word_unsplit`, `expand_word_leave_quoted`
- Quote/dequote APIs:
  - `quote_escapes`, `quote_nosplit`, `dequote_escapes`, `quote_string`, `dequote_string`
  - `dequote_word`, `dequote_list`, `remove_quoted_escapes`, `remove_quoted_nulls`
- Positional parameter helpers:
  - `list_rest_of_args`, `get_dollar_var_value`, `string_rest_of_args`, `string_list_pos_params`
- Splitting/list conversion:
  - `split_at_delims` (readline builds), `list_string`, `get_word_from_string`
- Pattern helpers:
  - `pat_subst`
- Substitution executors:
  - `function_substitute`, `command_substitute`

### Key static/internal entry points (partial)
- quote-aware scanners/extractors: `string_extract*`, `skip_*_quoted`, `extract_delimited_string`, `extract_heredoc_dolbrace_string`, `skip_matched_pair`
- assignment internals: `do_assignment_internal`, `do_compound_assignment`
- brace ops: `parameter_brace_expand_word`, `parameter_brace_expand_indir`, `parameter_brace_expand_rhs`, `parameter_brace_expand_length`, `parameter_brace_substring`, `parameter_brace_transform`, `parameter_brace_remove_pattern`, `parameter_brace_patsub` (truncated)

## Compile-Time Feature Gates in This Chunk
- `ARRAY_VARS`: array/assoc variable handling, subscripts, array assignment/substring/transforms
- `HANDLE_MULTIBYTE`: multibyte-safe indexing, `wchar_t` match/remove code paths
- `PROCESS_SUBSTITUTION`: `<(...)` / `>(...)` extract + runtime setup
- `BANG_HISTORY`: history expansion delimiter scanning
- `READLINE`: completion-oriented splitting/quote detection helpers
- `COND_COMMAND`: `[[ ... ]]` operand expansion helpers
- `TRANSLATABLE_STRINGS`: `$"..."` locale translation path
- `JOB_CONTROL`, `HAVE_DEV_FD`, `__CYGWIN__`, `EXTENDED_GLOB`: platform/feature variants

## Data and Control-Flow Architecture

### 1) Quote-aware lexical extraction layer
Core scanners (`string_extract`, `string_extract_double_quoted`, `skip_double_quoted`, `string_extract_single_quoted`, `string_extract_verbatim`) perform quote-sensitive traversal and return substrings or updated indices.

Control-flow characteristics:
- All scanners are state-machine style and must preserve shell quoting semantics.
- `CHECK_STRING_OVERRUN` macro is used to clamp recursion/parser jumps to input bounds.
- Nested constructs recurse through `extract_delimited_string` / `extract_dollar_brace_string`.
- Error strategy is bifurcated:
  - fatal path: report + `exp_jump_to_top_level(...)`
  - soft path when `no_longjmp_on_fatal_error`: return `NULL`/error sentinel.

### 2) Delimited expansion parser layer
`extract_delimited_string` and `extract_dollar_brace_string` implement matching of nested delimiters while skipping quoted regions and nested command/parameter substitution.

Notable logic:
- tracks `nesting_level`
- supports alternate openers (e.g., nested `$(...)` inside command context)
- in `${...}` parsing, tracks `dolbrace_state` state machine (`PARAM`, `OP`, `WORD`, `QUOTE`, etc.) and mirrors parser logic comments (`parse.y` consistency requirement)
- here-doc `${...}` path has dedicated fast/semantic alignment helper: `extract_heredoc_dolbrace_string`

### 3) Tokenization/splitting and list<->string conversion
Functions like `split_at_delims`, `list_string`, `get_word_from_string`, `string_list_internal`, `string_list_dollar_at`, `string_list_dollar_star`, `string_list_pos_params` encode POSIX field splitting and Bash-specific `$@/$*` rules.

Important behavior encoded here:
- separator handling distinguishes IFS whitespace vs non-whitespace delimiters
- quoted null preservation via `CTLNUL` conventions
- positional parameter serialization changes with quote context, `PF_ASSIGNRHS`, and `expand_no_split_dollar_star`

### 4) Assignment handling flow
`do_assignment_internal`:
1. parse assignment operator (`assignment(...)`, optional `+=`)
2. optionally expand RHS (`expand_string_if_necessary(..., expand_string_assignment)`)
3. dispatch to:
   - array element assignment,
   - compound assignment (`do_compound_assignment`) under `ARRAY_VARS`,
   - scalar `bind_variable`
4. apply side effects (`stupidly_hack_special_variables`)
5. compute status respecting readonly/noassign semantics.

### 5) General expansion orchestration
`call_expand_word_internal` is a central adapter around `expand_word_internal` that normalizes error sentinels to longjmp behavior.

Expansion variants differ by post-processing and flags:
- split vs unsplit,
- dequoted vs quoted,
- assignment RHS mode,
- arithmetic mode,
- prompt-safe mode (`expand_prompt_string` suppresses longjmp and falls back to original string).

### 6) Process substitution runtime subsystem
When enabled, this chunk includes full process substitution lifecycle:
- tracking open FIFOs or `/dev/fd` endpoints,
- child creation and pipe/FIFO setup,
- cleanup/reap helpers (`unlink_fifo_list`, `reap_some_procsubs`, `delete_procsubs`, etc.),
- execution path in `process_substitute` with signal and job-control adjustments.

Two implementation branches:
- no `/dev/fd`: named FIFO table (`struct temp_fifo`)
- with `/dev/fd`: fd table (`dev_fd_list`)

### 7) Command substitution runtime flow
`command_substitute` (forking path) and `function_substitute` (nofork `${ ...; }` style path) manage:
- parse/execute in child/subshell context,
- signal and job-control state adjustments,
- pipe/anonfile capture,
- output quoting via `read_comsub` / `comsub_quote_string`,
- trailing newline stripping semantics,
- propagation of last substitution pid/status globals.

### 8) Parameter expansion operators implemented in chunk
Visible implementations include:
- `${#...}` length: `parameter_brace_expand_length`
- `${!...}` indirection path: `parameter_brace_expand_indir`
- `${name:-word}`, `${name:=word}`, `${name:+word}` RHS expansion/assignment: `parameter_brace_expand_rhs`
- `${name:offset[:len]}` substring: `parameter_brace_substring`
- case/quote/attribute transforms `${name@X}`: `parameter_brace_transform`
- pattern removal `${name#...}`/`${name%...}` family: `parameter_brace_remove_pattern`
- pattern substitution `${name/pat/repl}` begins in `parameter_brace_patsub` but is truncated.

## Dependencies (Intra-Repo and External)

### Internal module dependencies (examples visible via includes/calls)
- parser/executor: `parser.h`, `execute_cmd.h`, `parse_and_execute`, `xparse_dolparen`
- variable subsystem: `bind_variable`, `find_variable`, nameref helpers, array/assoc helpers
- redirection/job/signal/trap infrastructure: `redir.h`, `jobs.h`, `trap.h`
- glob/pattern: `glob/strmatch.h`, `quote_string_for_globbing`, `strmatch/wcsmatch`
- shell options/state: numerous globals (`posixly_correct`, `shell_compatibility_level`, `interactive`, etc.)

### C library / system deps
- process ops: `pipe`, `dup2`, `close`, `kill`, `open`, `mkfifo`, `lseek`
- locale/mb: `mbrtowc`, `wcsrtombs`, `mbstate_t` flows
- stdio and platform-specific buffering (`fpurge`, cygwin hooks)

## Error Handling Model
- Heavy use of distinguished sentinel objects (`expand_word_error`, `expand_param_error`, etc.).
- Many deep helpers rely on `exp_jump_to_top_level`/`setjmp_nosigs` conventions instead of local error returns.
- `no_longjmp_on_fatal_error` toggles many helpers from hard-fail to nullable soft-fail behavior.
- Command/function substitution logic explicitly guards against non-local exits and maps them to exit codes.

## Memory/Ownership Conventions (Visible Patterns)
- Frequent transfer semantics: some helpers may free passed strings during error paths (explicitly documented near `lpatsub` allocation).
- `WORD_LIST` ownership is often moved/rewrapped; callers commonly `dispose_words` after stringification.
- Quote/dequote helpers often allocate new strings and free old payloads in-place (`list_quote_escapes`, `dequote_list`, etc.).
- Many branches rely on sentinel static storage addresses as special error values; callers must pointer-compare.

## Risks / Maintenance Hotspots
- Global mutable state coupling:
  - expansion behavior depends on shared globals (`expand_no_split_dollar_star`, `ifs_*`, `no_longjmp_on_fatal_error`, compatibility flags).
- Non-local control flow:
  - `setjmp`/`longjmp` style error exits complicate local reasoning and resource cleanup.
- Parser consistency risk:
  - comments note required lockstep with `parse.y` state logic; divergence can cause subtle quoting/brace bugs.
- Quoted-null (`CTLNUL`) protocol is fragile:
  - many conversions rely on flags (`W_HASQUOTEDNULL`, `W_SAWQUOTEDNULL`) and special byte conventions.
- Multibyte and single-byte dual paths:
  - duplicated algorithms (`remove_upattern` vs `remove_wpattern`, `match_upattern` vs `match_wpattern`) raise drift risk.
- Process substitution cleanup complexity:
  - distinct FIFO and `/dev/fd` tracking implementations with asynchronous reap state transitions.
- Security/robustness considerations:
  - complex string expansion paths plus mutable parsing indices are sensitive to off-by-one and malformed-input handling.

## Unresolved / Cross-Chunk References
Because this is chunk `00001-of-00002`, several items remain unresolved and continue in the next chunk:
- `parameter_brace_patsub()` is truncated mid-statement at:
  - `if (lpatsub[delim] ==`
- Downstream completion of pattern substitution behavior for `${parameter/pat/repl}` is not visible here.
- Remaining functions declared near top but not fully seen by byte limit include later expansion-core entrypoints and any trailing cleanup/dispatch logic beyond line ~9409.

## Notes on In-Chunk Constants and Contracts
- Expansion-trigger macros:
  - `EXP_CHAR`, `ARITH_EXP_CHAR`
- Match/remove ops:
  - `RP_LONG_LEFT`, `RP_SHORT_LEFT`, `RP_LONG_RIGHT`, `RP_SHORT_RIGHT`
- Variable type tags used across parameter operation dispatch:
  - `VT_VARIABLE`, `VT_POSPARMS`, `VT_ARRAYVAR`, `VT_ARRAYMEMBER`, `VT_ASSOCVAR`, `VT_STARSUB`
- Parsing helpers include delimiter-state flags (`SD_*`, `SX_*`, `Q_*`, `PF_*`) passed through many APIs; behavior is heavily flag-driven.

## Constraints Compliance
- Researched only `sources/base-system/bash/subst.c` bytes `0-262144`.
- Wrote only this chunk report output file.
- Did not generate any merged per-file report.
- Did not use web browsing.

### Chunk 2: `chunk-000e3c92d432-00002-of-00002`

# Chunk Research: `sources/base-system/bash/subst.c` (chunk-000e3c92d432-00002-of-00002)

## Scope
- Source file: `sources/base-system/bash/subst.c`
- Byte range analyzed: `262144-383471`
- Approximate line span in full file: `9409-13280`
- Analysis boundary notes:
  - Chunk starts mid-function inside parameter pattern substitution finalization.
  - Chunk covers the remainder of `subst.c` (this is `00002-of-00002`).

## High-Level Role Of This Chunk
This chunk implements the core tail of Bash word/parameter expansion. It contains:
- `${...}` operator parsing and semantics (substring, pattern substitution, case modification, attribute transforms, `:-`, `:=`, `:?`, `:+`, indirect expansion, length expansion).
- Simple `$var`/`$@`/`$*`/`$?`/`$#`/`$!`/`$$` and command/arithmetic substitution (`$(...)`, ``...``, `$((...))`, legacy `$[...]`) via `param_expand`.
- The main expansion engine `expand_word_internal`, including quote handling, quoted-null propagation, splitting preparation, and process substitution.
- Post-expansion phases: quote removal, IFS setup/splitting, brace/pathname expansion, and assignment handling for command prefixes and declaration builtins.

This is effectively the execution path for shell expansions from tokenized words to final argv/environment-ready word lists.

## Visible APIs, Config, And Data

### Exported/non-static entry points visible in this chunk
- `expand_subscript_string(const char *string, int quoted)` (~11063)
- `invalidate_cached_quoted_dollar_at(void)` (~11196)
- `string_quote_removal(const char *string, int quoted)` (~12199)
- `setifs(SHELL_VAR *v)` (~12316)
- `getifs(void)` (~12368)
- `word_split(WORD_DESC *w, char *ifs_chars)` (~12377)
- `expand_words(WORD_LIST *list)` (~12582)
- `expand_words_no_vars(WORD_LIST *list)` (~12590)
- `expand_words_shellexp(WORD_LIST *list)` (~12596)

### Core static workhorse functions
- Parameter expansion parser/evaluator:
  - `parameter_brace_expand(...)` (~9777)
  - `param_expand(...)` (~10464)
- Main per-word expansion engine:
  - `expand_word_internal(...)` (~11229)
- List-level expansion pipeline:
  - `shell_expand_word_list(...)` (~13062)
  - `expand_word_list_internal(...)` (~13219)

### Static config/data/macro surfaces
- `abstab[256]` (~11059): lazily initialized quote-table for array-subscript escaping.
- Local state defines in expansion loop:
  - `UNQUOTED`, `PARTIALLY_QUOTED`, `WHOLLY_QUOTED`.
- Expansion-stage bitmasks:
  - `WEXP_VARASSIGN`, `WEXP_BRACEEXP`, `WEXP_TILDEEXP`, `WEXP_PARAMEXP`, `WEXP_PATHEXP`
  - aggregate masks `WEXP_ALL`, `WEXP_NOVARS`, `WEXP_SHELLEXP`.

## Control Flow And Semantics

### 1) End of pattern substitution and case-mod helpers
- Chunk entry closes pattern substitution logic for `${parameter/pat/rep}` variants:
  - Expands replacement using compatibility-sensitive paths (`shell_compatibility_level`, `patsub_replacement`).
  - Supports anchor semantics (`#` beginning, `%` end, global replacement flags).
  - Handles variable/positional/array forms with different quoting paths.
- `pos_params_modcase` and `parameter_brace_casemod` implement `${var^...}`, `${var,...}`, and optional toggle `~` forms with pattern constraints and context-specific quoting.

### 2) `parameter_brace_expand`: parser and dispatcher for `${...}`
- Reads variable token with extended stop sets that depend on compile-time case-mod support.
- Detects and routes special forms:
  - Length: `${#name}` with validation and unbound handling.
  - Indirection: `${!name}`, `${!prefix*}`, `${!array[@]}`.
  - Substring, pattern substitution, case modification, attribute transform (`@a/@A`), pattern removal (`#`/`%`), and default/assign/error/alt operators (`:-`, `:=`, `:?`, `:+` plus non-`:` forms).
- Preserves special `$@` state (`quoted_dollar_atp`, `contains_dollar_at`) so later splitting semantics remain correct.
- Handles strict errors:
  - Bad substitution syntax jumps to shared error path with `report_error` and compatibility/posix-sensitive fatality.
  - Unbound variable logic respects `unbound_vars_is_error`, interaction mode, and array all-element exceptions.

### 3) `param_expand`: `$`-form expansion router
- Fast-switches by char after `$`:
  - Positional digits, `$$`, `$#`, `$?`, `$-`, `$!`, `$*`, `$@`, `${...}`, `$(...)`, `$((...))`, `$[...]`, and `$name`.
- `$*` and `$@` logic is highly branchy and driven by:
  - quote state (`Q_DOUBLE_QUOTES`, `Q_HERE_DOCUMENT`),
  - context flags (`PF_ASSIGNRHS`, `PF_NOSPLIT2`),
  - IFS status (`ifs_is_set`, `ifs_is_null`, `ifs_firstc`),
  - `expand_no_split_dollar_star` and POSIX interp 888 behavior notes.
- Arithmetic path:
  - Distinguishes arithmetic substitution from command substitution using `chk_arithsub` and parenthesis balance heuristics.
  - Evaluates with `evalexp`; fatality depends on interactive/posix state.
- Nameref and array-reference handling:
  - Resolves nameref chains and validates referenced identifiers.
  - For namerefs to array refs, delegates back into `parameter_brace_expand_word` and enforces nounset edge cases.

### 4) `expand_word_internal`: main character scanner and expander
- Iterates raw word text, building `istring` with CTLESC/CTLNUL protocol.
- Handles, in-loop:
  - process substitution `<(...)`/`>(...)` (if enabled),
  - array subscript expansion in arithmetic contexts,
  - assignment-context tilde expansion rules around `=` and `:`,
  - parameter/command/backquote substitution,
  - backslash behavior sensitive to heredoc/double-quote/`${...}` rules,
  - nested quoted string extraction and recursive expansion.
- Tracks critical state:
  - `quoted_dollar_at`, `has_dollar_at`, `split_on_spaces`, `had_quoted_null`, `has_quoted_ifs`, `quoted_state`.
- Finalization branches:
  - Empty expansion can become dropped word or quoted-null argument depending on quote/null flags.
  - `W_NOSPLIT`, `W_ASSIGNRHS`, and `W_NOSPLIT2` alter splitting and joining behavior.
  - Propagates word flags (`W_QUOTED`, `W_ASSIGNMENT`, `W_COMPASSIGN`, `W_NOGLOB`, `W_NOBRACE`, `W_ARRAYREF`) into result list.

### 5) Quote removal and IFS splitting
- `string_quote_removal` removes shell quotes with different escape rules in double-quoted/heredoc modes; includes arithmetic-array bracket exceptions.
- `setifs` updates global IFS-derived state:
  - `ifs_value`, `ifs_is_set`, `ifs_is_null`, `ifs_cmap`, and first-char multibyte metadata.
- `word_split` and `word_list_split` apply splitting while preserving quoted-null semantics (via `W_SAWQUOTEDNULL`) and some `W_ARRAYREF` propagation.

### 6) List-level expansion pipeline
- `separate_out_assignments` extracts assignment words into `subst_assign_varlist`; supports `set -k` (`place_keywords_in_env`) by scanning remainder for assignment tokens.
- `shell_expand_word_list` applies `expand_word_internal` per word, then conditionally splits each expanded result.
- `glob_expand_word_list` performs pathname expansion unless inhibited; controls no-match behavior via `fail_glob_expansion` and `allow_null_glob_expansion`.
- `brace_expand_word_list` performs brace expansion (if enabled) while preserving or recomputing word flags.
- `expand_word_list_internal` orchestrates all stages and performs pre-command assignments via `do_assignment_statements`.

### 7) Declaration builtin compound-assignment path (array-enabled)
- `expand_declaration_argument` handles `declare`/`local`-style `NAME[+]=( ... )` args with special sequencing:
  - infer attribute toggles from builtin options,
  - pre-expand and single-quote compound assignment payload,
  - internally call `declare_builtin` via `make_internal_declare`,
  - perform assignment using `do_word_assignment`.
- This avoids double-evaluation and preserves assignment-like expansion semantics for declaration builtins.

## Dependencies Observed In This Chunk

### Internal helpers/types/macros (strong coupling)
- Expansion/parsing helpers: `string_extract*`, `extract_*sub*`, `parameter_brace_*`, `quote_*`, `dequote_*`, `list_string`, `string_list_*`, `pat_subst`, `sh_modcase`, `evalexp`, `command_substitute`, `function_substitute`, `process_substitute`, `shell_glob_filename`, `brace_expand`.
- Variable/runtime subsystem: `find_variable*`, `value_cell`, `nameref_cell`, `do_word_assignment`, `assign_in_env`, `declare_builtin`, `find_special_builtin`, `find_shell_builtin`, `find_function`.
- Error/flow control: `report_error`, `err_unboundvar`, `set_exit_status`, `jump_to_top_level`, `top_level_cleanup`.
- Compile-time feature gates significantly alter behavior:
  - `ARRAY_VARS`, `CASEMOD_EXPANSIONS`, `CASEMOD_TOGGLECASE`,
  - `PROCESS_SUBSTITUTION`, `BRACE_EXPANSION`,
  - `HANDLE_MULTIBYTE`, `STRICT_POSIX`, `ASSOC_KVPAIR_ASSIGNMENT`.

### Shared global state read/written heavily
- Expansion/splitting controls: `expand_no_split_dollar_star`, `ifs_value`, `ifs_is_set`, `ifs_is_null`, `ifs_firstc`.
- Shell mode and compatibility: `shell_compatibility_level`, `posixly_correct`, `interactive_shell`.
- Execution/error state: `last_command_exit_value`, `this_command_name`, `tempenv_assign_error`, `assigning_in_environment`, `expanding_redir`.
- Assignment staging: `subst_assign_varlist`, `garglist`.
- Cached optimization: `cached_quoted_dollar_at`.

## Risks And Fragility Points
- Semantic complexity around `$@`/`$*`:
  - Many conditional branches depend on quote/context flags and IFS state. Regressions here can silently break argv semantics.
- Quoted-null (`CTLNUL`) lifecycle:
  - Multiple flags (`W_HASQUOTEDNULL`, `W_SAWQUOTEDNULL`) and cleanup points; easy to mishandle and lose empty-argument correctness.
- Compatibility and standards toggles:
  - Behavior varies by `shell_compatibility_level`, POSIX mode, and compile-time macros; testing matrix is large.
- Error paths use non-local jumps:
  - `exp_jump_to_top_level` can unwind through many callers; resource ownership assumptions must remain exact.
- Array/declaration special path:
  - Internal declare+assignment sequencing is subtle; malformed option parsing or quoting changes risk double expansion or wrong attributes.
- Globbing no-match policy:
  - Three-way behavior (error, keep pattern, remove word) can affect script compatibility and security assumptions.

## Unresolved Cross-Chunk References
Even though this is the final chunk of `subst.c`, several referenced symbols and semantics are defined outside this chunk (earlier in `subst.c` or other compilation units):
- Called-but-not-defined-here expansion primitives:
  - `parameter_brace_expand_word`, `parameter_brace_expand_indir`, `parameter_brace_expand_rhs`, `parameter_brace_substring`, `parameter_brace_patsub`, `parameter_brace_transform`, `parameter_brace_remove_pattern`, `parameter_brace_expand_length`.
- Utilities/macros that govern CTLESC/CTLNUL behavior and quoting tables are defined elsewhere.
- Global variables and constants (`ifs_*`, `dollar_vars`, `W_*`, `Q_*`, `PF_*`, execution state globals) are external to this slice.
- Chunk begins mid-function, so full setup for initial pattern-substitution routine is in chunk `00001-of-00002` and should be read with this report for complete function-level traceability.

## Key Anchors (Full-File Line Numbers)
- `parameter_brace_expand`: ~`9777`
- `param_expand`: ~`10464`
- `expand_word_internal`: ~`11229`
- `string_quote_removal`: ~`12199`
- `setifs`/`word_split`: ~`12316` / `12377`
- `glob_expand_word_list`: ~`12602`
- `expand_declaration_argument`: ~`12949`
- `shell_expand_word_list`: ~`13062`
- `expand_word_list_internal`: ~`13219`

## Chunk-Only Conclusion
This chunk contains Bash’s core expansion execution machinery and the list-level orchestration that turns parsed words into final command arguments and assignment environments. The implementation is highly stateful and compatibility-sensitive, with correctness hinging on subtle interactions among quoting flags, IFS behavior, `$@/$*` semantics, and non-local error control flow.
