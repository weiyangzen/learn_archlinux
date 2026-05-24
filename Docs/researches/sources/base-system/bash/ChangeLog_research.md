# Research: sources/base-system/bash/ChangeLog

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bash/ChangeLog`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bash/ChangeLog/chunk-7994392de9f4-00001-of-00002_research.md` |
| 2 | 262144-419632 | `Docs/researches/chunks/sources/base-system/bash/ChangeLog/chunk-7994392de9f4-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7994392de9f4-00001-of-00002`

# Chunk Research: `sources/base-system/bash/ChangeLog` (chunk-7994392de9f4-00001-of-00002)

## Scope
- Source file: `sources/base-system/bash/ChangeLog`
- Byte range analyzed: `0-262144` only
- Approximate coverage inside this chunk: from dated entry `12/6/2020` (`[bash-5.1 released]`) through `6/29` (year implied by sequence; chunk ends mid-entry)
- Chunk boundary status: **truncated at end** (last bytes show an incomplete continuation after `arrayfunc.c`/`find_or_make_array_variable` bullet)

## What This File Is (within this chunk)
- This is a chronological maintenance/change ledger for Bash and bundled components (readline, glob, build/autoconf, docs, examples).
- Content is structured as:
  - date heading
  - one or more file path headers
  - bullet points describing behavioral fixes, new flags/options, API adjustments, and build-system changes.
- It is not executable code, but it documents externally visible behavior and internal contracts that downstream packagers/integrators rely on.

## Visible APIs / Config / Data Changes Documented in This Chunk

### CLI/user-visible options and behaviors
- `examples/loadables/stat`:
  - `-F fmt` format option added to `stat_builtin`; format propagated to `stattime` (strftime-based).
- `declare` behavior updates:
  - Invalid option combinations made explicit errors (e.g. `-f` with `-a/-A/-i/-n`).
  - Later in chunk, assignment to `noassign` variables is ignored instead of raising assignment error.
- `ulimit` POSIX compatibility tweak:
  - Remaining operand may be interpreted as argument to last option under specific parse conditions.
- `suspend`:
  - `-f` forces suspend even if job control disabled.
- `trap`:
  - new `-P` option (print action only; documented semantics around subshell behavior).
- `compgen`:
  - new `-V VARNAME` option to store matches into indexed array variable.
- networking builtin path in this period includes mention of `-b bindaddr` option to bind specific IP.

### Shell options (`shopt`) and compatibility toggles
- `varredir_close`: new shell option mirroring `varassign_redir_autoclose` (name marked tentative at introduction).
- `patsub_replacement`: new shell option exposing replacement behavior control.
- `globskipdots`: new shell option exposing skip-`.`/`..` behavior.
- `array_expand_once`: introduced as new option replacing `assoc_expand_once`.
- Multiple entries adjust behavior conditioned on shell compatibility level (`<= 5.1` vs `> 5.1`), especially in arithmetic/subscript and unset/expansion semantics.

### New/changed internal flags and parser/executor knobs (documented contract signals)
- `SUBSHELL_IGNTRAP` (new `command.h` flag value) with coordinated changes across child creation, command execution, substitution, and trap handling.
- Additional new flags surfaced in this chunk include:
  - `SHTIMER_ALRMSET`
  - `W_ARRAYREF`
  - `ARRAYREF_BUILTIN`
  - `AV_ATSTARKEYS`
  - `GX_NEGATE`
  - `PF_BACKQUOTE`
  - `SEVAL_NOOPTIMIZE`
  - `CASEFOLD_SEARCH`
  - `SX_FUNSUB`
  - `ASS_NOTEMPENV`
- Readline/search/history internals add variables and struct-level contracts:
  - `READLINE_ARGUMENT` documented as available variable for commands.
  - `_rl_search_case_fold`, `trap_variable_context`, `ssh_run_startup_files` introduced/recorded.
  - `complete_sigcleanarg_t` added for SIGINT cleanup ownership.

### Build/configure-system data
- Platform/config detection and macro updates include:
  - MidnightBSD handled like FreeBSD in configuration logic.
  - Large autoconf modernization/removal pass (`AC_HEADER_TIME`, `AC_HEADER_STDC`, custom long long probes/macros, etc.) and migration to system extension macros.
  - Placeholder/config option mention: `--enable-alt-array-implementation`.
  - Added `--enable-translatable-strings` configuration option and associated conditional CLI wiring.
  - Version bump entry to `bash-5.2-devel` appears in this chunk.

### Documentation contract updates
- Variable mutability clarifications: `BASH_ARGC`, `BASH_ARGV`, `BASH_SOURCE`, `BASH_LINENO` may not be assigned/unset.
- Several new options and shell behaviors were documented alongside implementation (e.g., `varredir_close`, `patsub_replacement`, `globskipdots`, `array_expand_once`, trap/compgen updates).

## Control-Flow / Behavior Evolution Patterns (from changelog evidence)
- **Signal/trap flow hardening**:
  - Multiple entries coordinate child process state flags and trap resend logic to reduce race windows and preserve intended signal semantics.
- **Substitution/parser state safety**:
  - Many fixes for command substitution, here-doc interactions, parser state restoration, and compatibility-mode parse behavior.
- **Expansion/array semantics normalization**:
  - Repeated fixes around nameref, array subscript expansion, `[@]/[*]`, key-value associative assignments, and compound assignment correctness.
- **Error-path and cleanup flow**:
  - Numerous memory/resource cleanup fixes on failure branches (freeing temp buffers/AST fragments/match lists).
- **Readline callback/signal integration**:
  - Cleanup and signal-display behavior split conditioned on callback mode and persistent handler settings.

## Dependencies and Coupling Observed
- High coupling across core interpreter units:
  - parser/executor/substitution (`parse.y`, `execute_cmd.c`, `subst.c`, `trap.c`, `jobs.c`, `eval.c`).
- Tight integration with bundled libraries:
  - `lib/readline/*`, `lib/glob/*`, `lib/sh/*` changes are frequent and behaviorally significant.
- Build pipeline dependency surface:
  - `configure.ac`, `aclocal.m4`, `config.h.in`, `m4/*`, and multiple `Makefile.in` entries indicate nontrivial toolchain/autoconf coupling.
- Docs are maintained in lockstep for many user-visible deltas, reducing spec drift risk but implying dependency on doc sync discipline.

## Risks Identified (from this chunk only)
- **Regression risk in compat-mode gates**:
  - Many conditionals branch on compatibility level; subtle behavior drift is likely if downstream patches cherry-pick incompletely.
- **Signal/trap race sensitivity**:
  - Recurrent fixes in trap/signal/subshell code indicate historically fragile areas with hard-to-reproduce races.
- **Parser-state corruption edge cases**:
  - Entries about resetting parser state during unusual trap/substitution contexts suggest potential latent edge-path instability.
- **Memory ownership complexity**:
  - Frequent leak/double-free-prevention updates imply ownership contracts are intricate across expansion, completion, and redirection flows.
- **Build-system portability churn**:
  - Autoconf macro removals and platform probes can impact older or atypical build environments.

## Unresolved Cross-Chunk References
- This chunk ends mid-entry at `6/29` on:
  - `arrayfunc.c` / `find_or_make_array_variable` new flag `4` behavior note.
- Required follow-up in chunk `...00002-of-00002`:
  - completion of this `6/29` entry and any immediately following bullets that define side effects/call-site expectations;
  - subsequent dates likely continue API/config changes that could refine or supersede semantics recorded near this boundary.

## Notes for Final Merge (not produced here)
- Preserve chronology from this chunk as `bash-5.1 release onward` segment.
- Reconcile flag/option introductions against later chunk for renames, rollbacks, or compatibility-default flips.

### Chunk 2: `chunk-7994392de9f4-00002-of-00002`

# Chunk Research: `sources/base-system/bash/ChangeLog` (chunk-7994392de9f4-00002-of-00002)

## Scope
- Source file: `sources/base-system/bash/ChangeLog`
- Byte range analyzed: `262144-419632`
- This chunk begins and ends in the middle of the full file chronology; date headings are month/day only in-slice (no explicit year labels visible).

## Chronology Visible In This Chunk
- Starts at a mid-entry fragment, then continues from `6/30` through multiple cycles up to `6/12` near EOF.
- Two release freeze markers appear in-slice:
  - `[bash-5.3-alpha frozen]`
  - `[bash-5.3-rc1 frozen]`
- Release-management entries include “changed release status to bash-5.3-alpha” and “update release to rc1, update CHANGES and NEWS”.

## Visible APIs / Interfaces

### User-facing shell behavior and options
- `read` builtin:
  - New `-E` option (readline with Bash completion semantics); docs updated.
- `bash_source_fullpath` feature:
  - New variable and shell option behavior for how `BASH_SOURCE` is pushed.
  - New configure switch documented: `--enable-bash-source-default`.
- `cd` semantics:
  - Changes around `OLDPWD` handling and null pathname behavior (POSIX-related).
- `test`/`[` behavior:
  - `-t` optional-argument handling narrowed in POSIX mode; non-numeric arg errors improved.
- `history` docs/behavior:
  - Clarifications for `history -d start-end`, HISTFILE/HISTFILESIZE multiline behavior.
- Readline bindables/variables:
  - `rl_reparse_colors` documented/public.
  - Additional bindable command/variable documentation updates (including export-completions format notes).

### Internal C-level API surface changes
- New/changed exported or quasi-public functions/identifiers include:
  - `strregerror` (new)
  - `sh_regmatch` signature extended (extra error-message output argument)
  - `cond_test` (new helper)
  - `bash_variable_assignment_error` / `posix_variable_assignment_error` (new)
  - `posix_unbind_tempvar` (new)
  - `free_color_ext_list` / `rl_reparse_colors` updates
  - `save_lastarg`, `find_bashrc_file`, `check_bgpids`, `procsub_reap`, `push_source`, `zungetc`, `flush_parser_state`, `valid_seqterm` (new in-slice)
  - `process_exit_status` changed from static to public
  - `currently_executing_command` no longer static
- Renames:
  - `legal_number` -> `valid_number`
  - `legal_identifier` -> `valid_identifier`
  - `legal_alias_name` -> `valid_alias_name`
  - `_evalfile` -> `evalfile_internal`
- Signature/contract updates:
  - `assign_compound_array_list` return type changed to success/failure signaling, with caller-side error propagation.
  - `brace_gobbler` takes an additional out-argument (brace-expression type classification).

## Configuration / Build / Data / Documentation Changes
- Build-system macros and toolchain handling:
  - `configure.ac`, `aclocal.m4`, `Makefile.in` updates for install-strip/install tool substitution (`AM_PROG_INSTALL_SH`, `AM_PROG_INSTALL_STRIP`, `AC_CHECK_TOOL` interactions).
  - `support/install-sh` imported/renamed from coreutils.
  - `buildconf.h.in`/cross-compilation hardening for conservative ISO C/POSIX env and C23 bool detection (`HAVE_C_BOOL`).
  - Cross-compile path cleanup: removal of cached-file support in one area; explicit feature defines (`_POSIX_C_SOURCE`, `_XOPEN_SOURCE`) noted.
  - `--enable-static-link` behavior changed (inject `-static` into `LDFLAGS` under Linux conditions).
  - `--enable-year2038` mention for large `time_t`.
- Imported dependency metadata and macro files:
  - Multiple gnulib and gettext-related m4/import updates.
- Documentation stream is substantial in-slice:
  - `doc/bash.1` and `doc/bashref.texi` receive many conformance clarifications, new option docs, and behavior caveats.

## Control Flow / Semantic Behavior Changes
- Parser and tokenization (`parse.y`, `y.tab.c` related entries):
  - Safety around delimiter depth under parser resets.
  - Sticky EOF handling in interactive read paths.
  - Arithmetic-command/subshell synchronization and pushback behavior refinements.
  - POSIX rule handling adjustments (`in` token expectation, function-name restrictions placeholder, etc.).
- Expansion/assignment flow:
  - Compound-array assignment now short-circuits on first invalid assignment and signals hard failure upstream.
  - Nameref + unset-array + `nounset` behavior tightened.
  - Multiple brace-expansion fixes (`brace_gobbler`, sequence/comma classification, invalid-range handling).
- Here-doc/read paths:
  - Deferred here-doc printing order fixes in command-string generation.
  - Multiple here-doc parsing/line-number/FD-path fixes.
  - `zread`/`zungetc` pushback redesign for multibyte+delimiter recovery correctness.
- Jobs/process control:
  - `J_ASYNC` flag handling corrected when foreground/background transitions occur.
  - POSIX-oriented jobs display changes via new print format arguments.
  - Process-substitution reaping and status tracking tightened.
- Regex and condition execution:
  - Regex compile failure text now allocatable/propagated to condition execution error surfaces.

## Dependencies and Platform Touchpoints
- libc/POSIX/system APIs explicitly touched in this slice:
  - `shm_open`/`shm_mkstemp` for anonymous files
  - `nanosleep`, `select`/`pselect`, `sleep`
  - `setresuid`/`setresgid` and privilege-drop logic
  - `nl_langinfo(CODESET)` / `<langinfo.h>`
  - `regcomp`/`regerror`
  - `fcntl(F_GETPIPE_SZ)` in here-doc pipe sizing path
- Platform-specific branches called out:
  - Android privilege-mode behavior fix
  - macOS Unicode/NFC filename normalization for globbing (noted POSIX tension)
  - ncurses/ncursesw + termcap probing adjustments
  - `__gnu_hurd__` termcap/extern symbol handling

## Risks / Regression Potential
- POSIX conformance shifts may intentionally break historical corner cases:
  - Function name quoting permissiveness rolled back (`back out change from 2/4/2023`).
  - `test -t` historical optional-arg parsing constrained in POSIX mode.
- Globbing normalization on macOS (`fnx_fromfs`/NFC) is explicitly documented as POSIX-violating tradeoff; could alter matching outcomes.
- Cross-compilation/build changes are broad (autoconf/m4/install-strip/imported scripts); risk is toolchain-specific regressions.
- Parser and here-doc control-flow changes touch synchronization-sensitive code paths; likely high value but high regression surface.
- Readline public/internal behavioral adjustments can affect scripted `bind -v` reuse and completion hook memory ownership expectations.

## Unresolved / Cross-Chunk References
- Chunk starts in the middle of an entry (`assign_array_from_string...`), so the initiating date/header for that change is outside this slice.
- Several entries explicitly reference earlier/later chronology not fully self-contained here:
  - `[SUPERSEDED BY CHANGE OF 10/4/2023]`
  - Multiple “back out change from 2/4/2023” notes
  - Reports/discussions tied to prior dates (e.g., 11/14/2022) and POSIX interpretation threads
- Year boundaries are not visible in this byte range; only month/day headings appear. Exact year mapping for each subsection requires adjacent chunks or full-file context.

## Coverage Notes
- High-frequency touched components in this chunk include `subst.c`, `parse.y`, `jobs.c`, `execute_cmd.c`, `bashline.c`, `variables.c`, `builtins/read.def`, `builtins/printf.def`, and many `lib/readline/*` files.
- This report is intentionally scoped to visible content in the specified byte range and does not merge with other chunk outputs.
