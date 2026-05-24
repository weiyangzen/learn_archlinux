# Research: sources/base-system/bash/doc/bash.html

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bash/doc/bash.html`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bash/doc/bash.html/chunk-2481d3ee5a9c-00001-of-00002_research.md` |
| 2 | 262144-426217 | `Docs/researches/chunks/sources/base-system/bash/doc/bash.html/chunk-2481d3ee5a9c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2481d3ee5a9c-00001-of-00002`

# Chunk Research: `sources/base-system/bash/doc/bash.html` (chunk `00001-of-00002`)

## Scope
- Source path: `sources/base-system/bash/doc/bash.html`
- Byte range analyzed: `0-262144`
- Chunk length: `262,144` bytes
- Full file size: `426,217` bytes
- This report covers only this chunk.

## File Type and Role
- HTML-rendered Bash manual page (`BASH(1)`), header date visible in this chunk: `2025 April 7`.
- Documentation artifact (not executable code), but it specifies runtime behavior, CLI surface, grammar, startup contracts, variable semantics, and readline/inputrc interfaces.
- This first chunk includes section headings from `NAME` through `READLINE`; content is truncated mid-`READLINE` entry at chunk end.

## Chunk Structure (Observed Sections)
Visible `<H3>` sections in this range:
1. `NAME`
2. `SYNOPSIS`
3. `COPYRIGHT`
4. `DESCRIPTION`
5. `OPTIONS`
6. `ARGUMENTS`
7. `INVOCATION`
8. `DEFINITIONS`
9. `RESERVED WORDS`
10. `SHELL GRAMMAR`
11. `COMMENTS`
12. `QUOTING`
13. `PARAMETERS`
14. `EXPANSION`
15. `REDIRECTION`
16. `ALIASES`
17. `FUNCTIONS`
18. `ARITHMETIC EVALUATION`
19. `CONDITIONAL EXPRESSIONS`
20. `SIMPLE COMMAND EXPANSION`
21. `COMMAND EXECUTION`
22. `COMMAND EXECUTION ENVIRONMENT`
23. `ENVIRONMENT`
24. `EXIT STATUS`
25. `SIGNALS`
26. `JOB CONTROL`
27. `PROMPTING`
28. `READLINE`

## Visible APIs / Config / Data Contracts

### CLI and Invocation API
Documented options in this chunk include:
- Short options: `-c`, `-D`, `-i`, `-l`, `-n`, `-O`, `-o`, `-r`, `-s`, `-v`.
- Long options: `--debugger`, `--dump-po-strings`, `--dump-strings`, `--help`, `--init-file`, `--login`, `--noediting`, `--noprofile`, `--norc`, `--posix`, `--rcfile`, `--restricted`, `--verbose`, `--version`.
- Separators/specials visible: `-`, `--`.

### Startup File and Mode Contracts
`INVOCATION` defines behavior depending on invocation mode:
- Interactive login shell startup sequence references `/etc/profile`, then one of `~/.bash_profile`, `~/.bash_login`, `~/.profile`.
- Interactive non-login shell reads `~/.bashrc` (unless disabled by options).
- Logout processing references `~/.bash_logout`.
- Non-interactive shell behavior references `BASH_ENV`.
- `sh`/POSIX compatibility behavior references `ENV` and `POSIXLY_CORRECT`.
- Privilege/euid handling references suppression/ignoring of variables like `SHELLOPTS`, `BASHOPTS`, `CDPATH`, `GLOBIGNORE` under documented conditions.

### Grammar and Language Surface
From `DEFINITIONS`, `RESERVED WORDS`, and `SHELL GRAMMAR`:
- Documents token/operator vocabulary and shell parsing model.
- Covers simple commands, pipelines, lists, compound commands, grouping, asynchronous execution, conditionals, loops, and function definitions.
- Defines reserved words and control operators as part of the shell language contract.

### Expansion and Substitution Contracts
From `QUOTING`, `PARAMETERS`, `EXPANSION`, and related sections:
- Documents quoting types and quote-removal semantics.
- Parameter expansion forms and shell variable model.
- Expansion sequencing and interactions across word expansion stages.
- Arithmetic and conditional evaluation syntax/contracts are explicitly documented.

### Redirection and I/O Contracts
From `REDIRECTION`:
- Documents file descriptor redirections, duplication/moves, here-doc/here-string style forms, and redirection ordering significance.
- References special paths/interfaces including `/dev/fd/*`, `/dev/tcp/*`, `/dev/udp/*`.

### Execution and Environment Contracts
From `SIMPLE COMMAND EXPANSION`, `COMMAND EXECUTION`, `COMMAND EXECUTION ENVIRONMENT`, `ENVIRONMENT`, `EXIT STATUS`, `SIGNALS`, `JOB CONTROL`:
- Defines command lookup path including functions, builtins, and `PATH`/hash behavior.
- Includes fallback hook `command_not_found_handle`.
- Defines execution environment components (fds, cwd, traps, variables/options, etc.).
- Defines exit-status conventions including `126`, `127`, and signal-based status conventions.
- Documents signal behavior and job-control model.

### Prompt and Line-Editing Config Surface
From `PROMPTING` and visible `READLINE` content:
- Prompt variables and hook surface includes `PS1` and `PROMPT_COMMAND` (plus prompt escape semantics in section text).
- Readline startup/config files include `$INPUTRC`, `~/.inputrc`, `/etc/inputrc`.
- Readline variable examples visible: `active-region-start-color`, `active-region-end-color`, `bell-style`, `blink-matching-paren`, `colored-completion-prefix`, `colored-stats`, `comment-begin`, `completion-ignore-case`, `completion-query-items`, `editing-mode`, `enable-bracketed-paste`, `force-meta-prefix`, etc.
- Numerous readline editing commands/keybindings are visible in `<DT><B>...` entries (chunk includes 180 such entries before truncation).

### Documented Variable/Data Surface (Visible in this chunk)
`PARAMETERS` enumerates extensive shell variables (112 detected `<DT><B>VAR</B>` names in this chunk portion), including:
- Shell/runtime identity: `BASH`, `BASH_VERSION`, `BASH_VERSINFO`, `BASHPID`, `UID`, `EUID`, `PPID`, `SHLVL`.
- Invocation/compat flags: `BASHOPTS`, `SHELLOPTS`, `POSIXLY_CORRECT`, `BASH_COMPAT`.
- Expansion/globbing/history/prompt/readline/env examples: `IFS`, `PATH`, `CDPATH`, `GLOBIGNORE`, `HISTFILE`, `PROMPT_COMMAND`, `PS0`-`PS4`, `READLINE_LINE`, `READLINE_POINT`, `INPUTRC`, `BASH_XTRACEFD`.

## Control Flow and Behavioral Semantics (Documented)

### Command Lifecycle Flow
The chunk’s `SIMPLE COMMAND EXPANSION` and `COMMAND EXECUTION` sections describe ordered behavior:
1. Parse and classify tokens (assignments/redirections vs arguments).
2. Perform expansions and redirections in documented order.
3. Resolve command name via shell functions, then builtins, then `PATH` search (with hash table behavior).
4. Invoke fallback handler (`command_not_found_handle`) if configured and lookup fails.

### Environment Mutation/Propagation
- Command execution environment is explicitly modeled as inherited state plus shell-managed mutations (fds, cwd, variables, traps, options).
- Distinguishes effects across parent shell, subshell contexts, and interactive job control.

### Status and Error Semantics
- `EXIT STATUS` section specifies status ranges and special values, including not executable (`126`) and not found (`127`) categories.
- Signal interactions and job-control behaviors are described in dedicated sections.

## Dependencies and External Interfaces
- Operating system process and signal primitives are assumed by job-control and signal sections.
- Filesystem and fd semantics are required by redirection and environment behavior.
- Network pseudo-device interfaces (`/dev/tcp`, `/dev/udp`) are referenced as optional shell-supported endpoints.
- Readline/inputrc subsystem is a key external dependency for interactive editing behavior.
- Environment and locale variables influence behavior (sorting/matching/messages), as described in variable and expansion sections.

## Risks / Footguns (From Visible Documentation)
- Startup script loading varies by mode (login/non-login/interactive/non-interactive/posix), creating configuration drift and potential injection surfaces (`BASH_ENV`, `ENV`).
- Privilege-dependent startup differences can surprise operators when euid/uid differ.
- Expansion and redirection ordering is strict; small ordering changes can alter behavior materially.
- `command_not_found_handle` introduces a programmable hook on command lookup failure and can execute arbitrary shell code.
- Readline customization and keybinding interpretation vary with terminal/inputrc settings, creating portability/usability inconsistencies.
- Exit status encoding near signal boundaries (`126/127` and signal-related codes) can be misinterpreted by automation if not normalized.

## Unresolved Cross-Chunk References
- This chunk ends mid-`READLINE` prose (truncated at an `insert-comment` description), so the readline command/variable list and related narrative are incomplete.
- Any sections after the visible `READLINE` continuation are not available in this chunk and must be resolved from `chunk-00002-of-00002`.
- Top link `<A HREF="#index">Index</A>` references anchor `#index`, which is not present in this byte range; target is likely outside this chunk.

## Constraints Compliance
- Analyzed only byte range `0-262144` of `sources/base-system/bash/doc/bash.html`.
- Wrote only the required chunk report output under `Docs/researches/chunks/...` for this chunk.
- Did not create a merged per-file report.

### Chunk 2: `chunk-2481d3ee5a9c-00002-of-00002`

# Chunk Research: `sources/base-system/bash/doc/bash.html` (chunk `00002-of-00002`)

## Scope
- Source path: `sources/base-system/bash/doc/bash.html`
- Byte range analyzed: `262144-426217`
- Chunk length: `164,073` bytes
- This report covers only this chunk.

## File Type and Role
- This chunk is the second half of the Bash manpage rendered as HTML (`bash(1)`), not executable source code.
- It documents runtime interfaces and behavior contracts for Bash 5.3, including programmable completion, history and history expansion, shell builtins, compatibility mode, restricted mode, and footer metadata.
- Primary role in repository context: normative behavioral reference for shell semantics and user-facing APIs.

## Section Boundaries Visible in This Chunk
Anchors/headings present in this byte range:
- `lbCW`: `Programmable Completion`
- `lbCX`: `HISTORY`
- `lbCY`: `HISTORY EXPANSION`
- `lbCZ`: `Event Designators`
- `lbDA`: `Word Designators`
- `lbDB`: `Modifiers`
- `lbDC`: `SHELL BUILTIN COMMANDS`
- `lbDD`: `SHELL COMPATIBILITY MODE`
- `lbDE`: `RESTRICTED SHELL`
- `lbDF`: `SEE ALSO`
- `lbDG`: `FILES`
- `lbDH`: `AUTHORS`
- `lbDI`: `BUG REPORTS`
- `lbDJ`: `BUGS`

## Visible Interfaces (APIs / Config / Data Contracts)

### 1) Readline and Programmable Completion Surface

#### Completion specification (`complete`) and runtime contract
Documented compspec generation pipeline and option interface:
- Matching sources: `-A action`, `-G globpat`, `-W wordlist`, `-F function`, `-C command`.
- Filtering/format: `-X filterpat`, `-P prefix`, `-S suffix`.
- Target classes: command-specific, default (`-D`), empty-line (`-E`), and initial-word (`-I`) completions.
- Completion behavior modifiers via `-o`: `bashdefault`, `default`, `dirnames`, `filenames`, `fullquote`, `noquote`, `nosort`, `nospace`, `plusdirs`.

#### Completion execution environment data contract
When completion functions/commands run, Bash supplies:
- Scalars: `COMP_LINE`, `COMP_POINT`, `COMP_KEY`, `COMP_TYPE`.
- For shell function completion (`-F`): `COMP_WORDS`, `COMP_CWORD`.
- Positional args to completion hooks: `$1` command name, `$2` current word, `$3` previous word.
- Output contract:
- `-F function`: must write candidates into `COMPREPLY` array.
- `-C command`: prints candidates one-per-line to stdout.

#### Completion helper builtins
- `compgen`: generates candidates using most `complete` options; `-V varname` stores into an indexed array variable.
- `compopt`: adjusts completion options for named compspecs or currently running completion.

#### Readline interactions
Documented integration points:
- Readline receives the final candidate set.
- Quoting/sorting/spacing behavior controlled through completion options.
- Directory completion and slash-appending behavior interplay with readline vars `mark-directories` and `mark-symlinked-directories`.

### 2) History and History Expansion Interface

#### History persistence/config variables
Visible variables and files:
- `HISTSIZE`: in-memory history length.
- `HISTFILE`: on-disk file (default `~/.bash_history`).
- `HISTFILESIZE`: truncation limit of history file.
- `HISTCONTROL`, `HISTIGNORE`: entry filtering.
- `HISTTIMEFORMAT`: timestamp formatting and persistence behavior.
- Related file path references: `~/.bash_history`.

#### History builtin (`history`) options
Documented options include:
- listing control: `[n]`, `-c`, `-d offset`, `-d start-end`.
- file sync: `-a`, `-n`, `-r`, `-w` with optional filename.
- expansion utility: `-p` preview expansion, `-s` append supplied args as one history entry.

#### History expansion language
- Trigger char default: `!`.
- Event designators: `!!`, `!n`, `!-n`, `!string`, `!?string[?]`, `!#`, quick substitution `^old^new^`.
- Word designators: `0`, `n`, `^`, `$`, `%`, ranges, `*`, `x*`, `x-`.
- Modifiers: `h`, `t`, `r`, `e`, `p`, `q`, `x`, `s/old/new/`, `&`, `g`/`a`, `G`.

#### Relevant shell options affecting history expansion
- `set +H` disables history expansion.
- `shopt` options visible here: `histverify`, `histreedit`, `cmdhist`, `lithist`, `histappend`.

### 3) Shell Builtin Command API Surface (in this slice)

This chunk contains a large portion of builtin specs, including signatures, option semantics, and return-status contracts. Notable builtins fully/partially documented in this chunk:
- parsing/source/env: `.`, `source`, `eval`, `exec`, `command`, `builtin`, `enable`, `type`, `hash`.
- directory/job control: `cd`, `pwd`, `pushd`, `popd`, `dirs`, `jobs`, `bg`, `fg`, `disown`, `wait`, `suspend`.
- completion/readline: `bind`, `compgen`, `complete`, `compopt`.
- variables/scope/attrs: `declare`, `typeset`, `local`, `readonly`, `export`, `unset`, `set`, `shift`.
- history and editing flow: `history`, `fc`, `read`, `mapfile`/`readarray`.
- expression/runtime control: `test`/`[`, `let`, `trap`, `times`, `kill`, `ulimit`, `umask`.
- trivial commands: `:`, `true`, `false`, `echo`, `printf`, `return`, `exit`, `logout`, `help`, `alias`, `unalias`, `continue`, `break`, `caller`, `getopts`.

Key data contracts and variables exposed by builtins in this slice:
- `bind -x` command hook variables: `READLINE_LINE`, `READLINE_POINT`, `READLINE_MARK`, `READLINE_ARGUMENT`.
- option parsing variables in `getopts`: `OPTIND`, `OPTARG`, `OPTERR`.
- array defaults/behavior: `MAPFILE` default target for `mapfile`.
- special-variable caveat under `unset`: unsetting variables like `RANDOM`, `SECONDS`, `LINENO`, `BASHPID`, etc., can remove special behavior.

### 4) `set` and `shopt` option surface visible in this chunk

#### `set` options (attribute toggles)
Visible options include (not exhaustive):
- `-a/-o allexport`, `-b/-o notify`, `-e/-o errexit`, `-f/-o noglob`, `-h/-o hashall`, `-k/-o keyword`, `-m/-o monitor`, `-n/-o noexec`, `-p/-o privileged`, `-t/-o onecmd`, `-u/-o nounset`, `-v/-o verbose`, `-x/-o xtrace`, plus `-B`, `-C`, `-E`, `-H`, `-P`, `-T`, `-o pipefail`, `-o posix`, `-o vi`, `-o emacs`.

#### `shopt` options listed in this chunk
Visible runtime toggles include:
- compatibility and mode: `compat31`, `compat32`, `compat40`, `compat41`, `compat42`, `compat43`, `compat44`, `restricted_shell`, `login_shell`.
- expansion/completion: `extglob`, `dotglob`, `globstar`, `globskipdots`, `nullglob`, `failglob`, `nocaseglob`, `nocasematch`, `complete_fullquote`, `progcomp`, `progcomp_alias`, `direxpand`, `dirspell`, `hostcomplete`, `no_empty_cmd_completion`, `force_fignore`, `patsub_replacement`.
- history/prompt: `histappend`, `histreedit`, `histverify`, `cmdhist`, `lithist`, `promptvars`.
- error/debug behavior: `extdebug`, `inherit_errexit`, `gnu_errfmt`, `execfail`.
- misc: `checkwinsize`, `checkhash`, `checkjobs`, `interactive_comments`, `sourcepath`, `varredir_close`, `xpg_echo`, `lastpipe`, `localvar_inherit`, `localvar_unset`, `autocd`, `cdspell`, `cdable_vars`, `bash_source_fullpath`.

### 5) Compatibility and Restricted-Mode Contracts

#### `BASH_COMPAT` / compatibility levels
- Compatibility-level mechanism documented as modern replacement for per-level `shopt compatNN` options.
- Visible levels with behavior gates: `compat31`, `compat32`, `compat40`, `compat41`, `compat42`, `compat43`, `compat44`, `compat50`, `compat51`, `compat52`.
- Contractual implication: shell behavior for parsing, expansion, string collation, arithmetic expansion multiplicity, `unset`/`test`/`bind` edge semantics can intentionally vary by compatibility level.

#### Restricted shell (`rbash`, `bash -r`)
Explicit restrictions listed, including prohibitions on:
- `cd`.
- mutating/unsetting `SHELL`, `PATH`, `HISTFILE`, `ENV`, `BASH_ENV`.
- command names containing `/`.
- path-containing filenames for `.`/`history`/`hash -p` contexts.
- `exec`, enabling disabled builtins, turning off restricted mode, and several redirection operators.
- importing function definitions and parsing `BASHOPTS`/`SHELLOPTS` from environment at startup.

### 6) Footer metadata/data points
- Manpage identifies release/timeframe: `GNU Bash 5.3`, date string `2025 April 7`.
- Generated-from and tooling metadata present at end (`man2html` conversion note).
- Documentation references include POSIX URL and Bash project URLs.

## Control Flow and Behavioral Semantics

### A) Programmable completion flow (explicit staged pipeline)
Documented order:
1. Identify command word and applicable compspec (`name` / `-D` / `-E` / `-I`, with full-path fallback and alias-expansion fallback).
2. If no compspec: do default Bash completion.
3. If compspec exists:
- run `-A/-f/-d` style action generation (prefix-matched; `FIGNORE` may filter).
- run `-G` glob generation (not required to prefix-match; filtered by `FIGNORE`, not `GLOBIGNORE`).
- process `-W` wordlist: `IFS` split + shell expansions + word splitting + prefix match.
- execute `-F` function then `-C` command and merge results.
- apply `-X` filter (including `!` negation and `&` substitution).
- apply `-P` prefix and `-S` suffix.
4. Fallback enrichment: `-o dirnames`, `-o plusdirs`.
5. If empty result and configured: `-o bashdefault`, then `-o default`.

Dynamic-reload control path:
- Completion function returning status `124` after changing compspec triggers restart from step 1 (dynamic loading pattern shown).

### B) History lifecycle flow
- On startup: read history file.
- During session: maintain in-memory list up to `HISTSIZE`.
- On exit: append or overwrite history file depending on `histappend`; truncate by `HISTFILESIZE` as applicable.
- Timestamp semantics:
- history comment-prefixed numeric lines interpreted as timestamps when reading.
- if `HISTTIMEFORMAT` set, timestamps are written and become entry delimiters for multiline history.

### C) History expansion flow
- Expansion timing: after full line read, before lexical word splitting by shell parser.
- Two-phase model: choose event, then choose words, then apply modifiers.
- Expansion inhibition rules: quoting and disallowed-following-character rules constrain `!` expansion.
- Interactive safety paths:
- `histverify`: expanded line reloaded into readline buffer before execution.
- `histreedit`: failed substitution reloaded for correction.

### D) Builtin control-flow patterns with notable semantics
- `set -e` and `ERR trap` conditions align on many exception contexts (`if` tests, `while` tests, non-final pipeline components, `&&/||` list positions, `!` inversion).
- `wait -n/-p/-f` introduces non-deterministic completion order and status/result-channel split via assigned identifier variable.
- `trap` provides branch behavior for `DEBUG`, `RETURN`, `ERR`, and signal-specific setup/reset/listing.
- `read` has separate character-count (`-n`/`-N`) and delimiter-driven paths, with timeout branch behavior (`>128` status on timeout with partial capture).

## Dependencies and External Interfaces

### Runtime/library dependencies documented or implied
- GNU Readline integration (`bind`, line editing state, completion behavior).
- History subsystem and on-disk history file conventions.
- POSIX shell semantics (explicit references in compatibility and behavior notes).
- Locale-sensitive behavior through collation and matching (notably in compatibility descriptions).
- C-library/system functions referenced in semantics text (e.g., `strftime(3)`, string collation behavior via `strcoll` vs `strcmp` in compatibility notes).

### External file/system dependencies listed
- Binary/runtime paths: `/bin/bash`.
- Startup files: `/etc/profile`, `~/.bash_profile`, `~/.bashrc`, `~/.bash_logout`.
- History/inputrc files: `~/.bash_history`, `~/.inputrc`.
- Optional completion-loading example path: `/etc/bash_completion.d/$1.sh`.

## Risks, Footguns, and Behavioral Hazards (from this chunk)

- Completion hook trust boundary:
- `complete -F/-C` executes arbitrary shell/function/command logic during tab completion.
- dynamic reload (`return 124`) can mutate completion behavior at runtime and complicate debugging.

- Quoting and expansion hazards in completion:
- `-W` performs multiple expansion phases; improperly quoted wordlists can execute substitutions or split unexpectedly via `IFS`.
- `-X` filter patterns and `nocasematch` interaction can silently over/under-filter candidates.

- History leakage/integrity:
- persistence behavior depends on `histappend`, `HISTFILE`, `HISTFILESIZE`; misconfiguration may overwrite or lose history.
- timestamp delimiter behavior can affect multiline entry boundaries.

- History expansion safety:
- `!` expansion occurs pre-parse and can transform commands in surprising ways, especially in interactive usage without `histverify`.

- Compatibility mode regressions:
- setting `BASH_COMPAT`/`compatNN` alters semantics of parsing, arithmetic expression re-expansion, `test`, `unset`, `bind`, and locale comparison behavior.
- scripts that depend on modern behavior may regress under older compatibility levels and vice versa.

- Restricted shell assumptions:
- restrictions apply after startup files are read.
- executing a shell script from restricted shell spawns a shell for script execution with restrictions turned off in that spawned shell; policy assumptions can fail if this nuance is overlooked.

- `unset` of special variables:
- documented that unsetting certain special vars removes their special behavior even after re-assignment.

- `read` timeout/partial input semantics:
- timeouts can leave partial data in target variable with non-zero `>128` exit status; scripts must branch carefully.

## Unresolved Cross-Chunk References
This is chunk `00002-of-00002`, and several references point to sections located in chunk `00001-of-00002` (or earlier within the full file), so full interpretation requires cross-chunk context:

- `Completing`, `READLINE`, `EXPANSION`, `Word Splitting`, `Pathname Expansion`, `Shell Variables`, `COMMAND EXECUTION`, `SHELL GRAMMAR`, `COMMAND EXECUTION ENVIRONMENT`, `PROMPTING`, and other “described above” sections.
- Some formulas/examples in history designator/modifier text are partially elided by HTML rendering artifacts and require earlier context for exact literal forms.
- `SHELL BUILTIN COMMANDS` section starts in this chunk but references prior definitions and grammar primitives that were introduced before this byte range.

No per-file merged report is produced here; this output is intentionally chunk-local.

## Constraints Compliance
- Research limited to byte range `262144-426217` of `sources/base-system/bash/doc/bash.html`.
- Output written only to:
- `Docs/researches/chunks/sources/base-system/bash/doc/bash.html/chunk-2481d3ee5a9c-00002-of-00002_research.md`
- No other repository files modified.
