# Research: sources/base-system/bash/doc/bash.1

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bash/doc/bash.1`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bash/doc/bash.1/chunk-3ed9475c8971-00001-of-00002_research.md` |
| 2 | 262144-392678 | `Docs/researches/chunks/sources/base-system/bash/doc/bash.1/chunk-3ed9475c8971-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3ed9475c8971-00001-of-00002`

# Chunk Research Report

- Worker slot: `40`
- Chunk id: `chunk-3ed9475c8971-00001-of-00002`
- Source: `sources/base-system/bash/doc/bash.1`
- Byte range: `0-262144`
- Scope note: analysis is limited strictly to this byte slice.

## 1) Slice Overview

This chunk contains the beginning and middle of the Bash 5.3 manpage source (`bash(1)`), with troff markup and macro preamble, from file start through the beginning of `HISTORY EXPANSION`.

The visible `.SH` sections in this chunk are:

- `NAME`, `SYNOPSIS`, `COPYRIGHT`, `DESCRIPTION`
- `OPTIONS`, `ARGUMENTS`, `INVOCATION`
- `DEFINITIONS`, `"RESERVED WORDS"`, `"SHELL GRAMMAR"`
- `COMMENTS`, `QUOTING`, `PARAMETERS`, `EXPANSION`, `REDIRECTION`
- `ALIASES`, `FUNCTIONS`, `"ARITHMETIC EVALUATION"`, `"CONDITIONAL EXPRESSIONS"`
- `"SIMPLE COMMAND EXPANSION"`, `"COMMAND EXECUTION"`, `"COMMAND EXECUTION ENVIRONMENT"`
- `ENVIRONMENT`, `"EXIT STATUS"`, `SIGNALS`, `"JOB CONTROL"`
- `PROMPTING`, `READLINE`, `HISTORY`, `"HISTORY EXPANSION"` (truncated in-sentence at chunk end)

Section start byte offsets (for anchoring) include:

- `OPTIONS` at byte `2727`
- `INVOCATION` at byte `7645`
- `PARAMETERS` at byte `39378`
- `EXPANSION` at byte `96027`
- `REDIRECTION` at byte `134804`
- `READLINE` at byte `188567`
- `HISTORY` at byte `255196`
- `HISTORY EXPANSION` at byte `258737`

## 2) Visible APIs / Config / Data Contracts

## 2.1 CLI and invocation interface

Documented Bash invocation options in this chunk:

- Short: `-c`, `-i`, `-l`, `-r`, `-s`, `-D`, `[+-]O [shopt_option]`, `--`, `-`
- Long: `--debugger`, `--dump-po-strings`, `--dump-strings`, `--help`, `--init-file file`, `--rcfile file`, `--login`, `--noediting`, `--noprofile`, `--norc`, `--posix`, `--restricted`, `--verbose`, `--version`

Invocation mode contracts defined here:

- Login shell detection (`argv[0]` leading `-` or `--login`).
- Interactive shell definition (`isatty(3)` on stdin/stderr or `-i`).
- Startup-file matrix:
- Login: `/etc/profile`, then first readable of `~/.bash_profile`, `~/.bash_login`, `~/.profile`.
- Interactive non-login: `~/.bashrc` (unless `--norc`, override via `--rcfile`).
- Non-interactive: expand and source `BASH_ENV` (without `PATH` lookup).
- Invoked as `sh`: historical `sh` startup behavior with `ENV` semantics.
- POSIX mode startup differences (`--posix`, `POSIXLY_CORRECT`).
- Remote-shell heuristic behavior (`rshd`/`sshd`) sourcing `~/.bashrc` under specific non-interactive conditions.
- Privilege transition behavior when euid != ruid (or egid != rgid): startup and inherited shell-state restrictions unless `-p` is supplied.

## 2.2 Grammar, execution, and expansion interfaces

The chunk defines user-visible shell language contracts:

- Token/control vocabulary: metacharacters, control operators (`||`, `&&`, `;`, `;;`, `;&`, `;;&`, `|`, `|&`, newline).
- Grammar forms: simple commands, pipelines, lists, compound commands, coprocesses, functions.
- Pipeline behavior:
- `|&` shorthand for `2>&1 |` with explicit redirection ordering.
- `pipefail` status behavior.
- `!` logical negation on pipeline status.
- `time [-p]` reserved word behavior including POSIX mode caveat.
- Asynchronous/background execution model and job-control interactions.

Quoting and expansion contracts documented:

- Quote types and effects: escape, single quotes, double quotes, ANSI-C `$'...'`, locale translation `$"..."`.
- Expansion order: brace -> tilde/parameter/arithmetic/command substitution (and process substitution where supported) -> word splitting -> pathname expansion -> quote removal.
- Parameter expansion families including defaulting, assignment, alternate value, substring slicing, pattern remove/replace, case mods, and attribute/query operators.
- Arithmetic evaluation semantics and conditional expression syntax.

## 2.3 Redirection API surface

Documented redirection operators and behavior include:

- Input/output: `[n]<word`, `[n]>word`, `[n]>>word`, `[n]<>word`
- Here-doc/here-string: `<<`, `<<-`, `<<<`
- FD duplication/move/close forms via `<&`, `>&` patterns
- Combined stdout/stderr redirection forms including `&>word` and append variants
- `{varname}`-based dynamic fd allocation contract (persistent unless closed, affected by `varredir_close` option)
- Special filenames recognized for fd and socket semantics:
- `/dev/fd/N`, `/dev/stdin`, `/dev/stdout`, `/dev/stderr`
- `/dev/tcp/host/port`, `/dev/udp/host/port`

## 2.4 Documented variable/data surface

The `PARAMETERS` and related sections expose major runtime data contracts. Variables explicitly documented in this chunk include (non-exhaustive but concrete):

- Bash identity/version/process: `BASH`, `BASH_VERSION`, `BASH_VERSINFO`, `BASHPID`, `BASH_SUBSHELL`, `SHLVL`, `UID`, `EUID`, `PPID`
- Shell state and options: `BASHOPTS`, `SHELLOPTS`, `BASH_COMPAT`, `POSIXLY_CORRECT`
- Debug/stack/introspection: `BASH_ARGC`, `BASH_ARGV`, `BASH_ARGV0`, `BASH_COMMAND`, `BASH_EXECUTION_STRING`, `BASH_LINENO`, `BASH_SOURCE`, `FUNCNAME`, `LINENO`
- Completion/readline bridge: `COMP_*`, `COMPREPLY`, `READLINE_LINE`, `READLINE_POINT`, `READLINE_MARK`, `READLINE_ARGUMENT`
- History and prompt: `HIST*`, `PROMPT_COMMAND`, `PROMPT_DIRTRIM`, `PS0`, `PS1`, `PS2`, `PS3`, `PS4`
- Environment/localization/I/O: `PATH`, `HOME`, `SHELL`, `IFS`, `LANG`, `LC_*`, `MAIL*`, `TMPDIR`, `INPUTRC`, `BASH_ENV`, `ENV`, `BASH_XTRACEFD`

`HISTORY` section contracts:

- `HISTSIZE` controls in-memory list length.
- `HISTFILE` and `HISTFILESIZE` govern persistence/truncation.
- `HISTTIMEFORMAT` enables timestamp serialization and multiline entry delimiting.
- `HISTCONTROL` and `HISTIGNORE` filter saved commands.
- `histappend`, `cmdhist`, `lithist` options alter history write/layout behavior.

## 2.5 Readline configuration and command interfaces

The chunk includes a large `READLINE` section with:

- Initialization-file contracts: `$INPUTRC` -> `~/.inputrc` -> `/etc/inputrc` fallback.
- Inputrc syntax classes: comments, conditionals (`$`), key bindings, variable settings.
- Key notation/data encoding contracts (`C-`, `M-`, escape sequences, symbolic key names).
- Bind/map mechanics (`set keymap`, mode-specific bindings, macros vs function bindings).

Visible readline tunables/commands in this chunk include examples such as:

- Variables/behavior controls: `active-region-start-color`, `active-region-end-color`, `bell-style`/visible bell preference, `enable-meta-key`, `force-meta-prefix`, `editing-mode`, `keymap`, completion-related toggles.
- Exposed command names in bindings: `history-search-backward`, `history-search-forward`, `history-substring-search-backward`, `history-substring-search-forward`, `magic-space`, `menu-complete`, `menu-complete-backward`, `dabbrev-expand`, `unix-filename-rubout`, `dump-functions`, `dump-variables`, `dump-macros`.

(Full catalog is not complete within this chunk; see cross-chunk notes.)

## 3) Control Flow and Behavioral Logic (from docs)

This chunk documents the core shell execution pipeline and decision points:

- Parse pipeline:
- Lex/tokenize with quoting rules and reserved-word recognition.
- Build grammar forms (simple/pipeline/list/compound).
- Expansion pipeline in fixed order.
- Redirections applied with left-to-right semantics where relevant.
- Execute via function/builtin/external resolution.

- Command execution flow:
- Simple command may start with assignment words and redirections.
- Command search and dispatch behavior is covered under `COMMAND EXECUTION`.
- Exit status rules for normal completion, signal termination (`128+n`), and special conditions (`126`, `127`) are defined.

- Environment and subshell flow:
- `COMMAND EXECUTION ENVIRONMENT` explains which state is inherited/isolated.
- Subshell contexts (pipeline segments, grouping, async jobs) are explicitly distinguished.

- History/readline flow:
- History expansion occurs immediately after a full line is read, before word parsing.
- `histverify` and `histreedit` alter whether failed or expanded history lines are reloaded into readline instead of immediate parse/execute.

## 4) Dependencies and External Integration

Dependencies made explicit in this chunk:

- Runtime/system dependencies:
- Terminal detection and behavior via `isatty(3)`.
- Prompt timestamp formatting via `strftime(3)`.
- Signal and process-group semantics for job control.
- Filesystem and descriptor behavior for startup files/history files/redirections.

- Optional pseudo-files/features:
- `/dev/tcp` and `/dev/udp` special redirections depend on system support compiled into Bash behavior.

- GNU Readline dependency:
- Interactive line editing, keymaps, and inputrc semantics rely on readline library behavior unless `--noediting` is set.

- Locale dependency:
- Translation/export options (`-D`/`--dump-po-strings`) and locale-sensitive shell behavior are documented.

- Build/doc toolchain dependency (for this file as source text):
- troff/groff macro processing (`.TH`, `.SH`, `.TP`, `.if`, string/register definitions).
- Conditionalized rendering markers (`zZ`, `zY`) used to derive alternative docs (`bash_builtins`, `rbash`) from shared source.

## 5) Risks and Footguns Visible in This Chunk

Operational and security-sensitive risks explicitly implied by the documented contracts:

- Startup-file injection surface:
- `BASH_ENV`/`ENV` sourcing in non-interactive or `sh` invocation paths can execute unexpected code.

- Mode-dependent behavior drift:
- Login vs non-login, interactive vs non-interactive, `bash` vs `sh`, and POSIX mode each alter startup and semantics.

- Redirection ordering pitfalls:
- `|&` and fd-duplication order can silently change stdout/stderr routing.

- Persistent descriptor risk:
- `{varname}` fd allocation can leak descriptors across command boundaries if not explicitly closed.

- Prompt-command side effects:
- `PROMPT_COMMAND` executes on each prompt render; changes can impact state/performance/security.

- History privacy and integrity:
- History persistence behavior depends on writeability and option state; timestamps and multiline delimiting can surprise downstream tooling.

- History expansion surprises:
- Expansion happens before parse; quoting and inhibition rules are subtle, and failed expansions can re-enter interactive buffer flows.

## 6) Unresolved Cross-Chunk References

This chunk ends mid-section in `HISTORY EXPANSION`, with an incomplete sentence at EOF:

- Ends at `... shell option is enabled, a failed history substitution is reloaded`

So the following are unresolved and must be completed from `chunk-00002-of-00002`:

- Remainder of `HISTORY EXPANSION` syntax details (event designators, word designators, modifiers, full edge-case rules).
- Any sections located after `HISTORY EXPANSION` in the source (commonly includes builtin-command details, restricted shell, compatibility, files, bug reporting, etc., depending on this manpage’s layout).
- Cross-references in this chunk that point “below” to sections not yet visible in byte range `0-262144`.

## 7) Notes for Per-File Synthesis Later

For merged reporting, this chunk should be treated as the primary specification block for:

- invocation/startup semantics,
- shell grammar and expansion order,
- redirection contracts,
- variable interface surface,
- prompt/readline/history behavior.

But merge must incorporate chunk 2 to complete history-expansion details and any trailing sections/references.

### Chunk 2: `chunk-3ed9475c8971-00002-of-00002`

# Chunk Research: `sources/base-system/bash/doc/bash.1` (chunk `00002-of-00002`)

## Scope
- Source path: `sources/base-system/bash/doc/bash.1`
- Byte range analyzed: `262144-392678`
- Chunk length: `130,534` bytes
- This report covers only this chunk and does not infer details from other ranges.

## What This Chunk Contains
- Tail of the `HISTORY` discussion (history expansion mechanics), beginning mid-sentence.
- `Event Designators`, `Word Designators`, and `Modifiers` for history substitution.
- Large `SHELL BUILTIN COMMANDS` reference block.
- `SHELL COMPATIBILITY MODE` behavior matrix (`compat31` .. `compat52`, `BASH_COMPAT`).
- `RESTRICTED SHELL` (`rbash`) constraints.
- Terminal metadata sections: `SEE ALSO`, `FILES`, `AUTHORS`, `BUG REPORTS`, `BUGS`.

## Visible APIs / Config / Data Contracts

### 1) History Expansion Surface
- Event designators exposed:
  - `!`, `!n`, `!-n`, `!!`, `!string`, `!?string[?]`, quick substitution `^old^new^`, and `!#`.
- Word designators exposed:
  - `0`, `n`, `^`, `$`, `%`, ranges (`x-y`, `*`, `x*`, `x-`).
- Modifiers exposed:
  - Path/name modifiers: `h`, `t`, `r`, `e`.
  - Execution/quoting modifiers: `p`, `q`, `x`.
  - Substitution modifiers: `s/old/new/`, `&`, `g`/`a`, `G`.
- Data/control variables explicitly referenced:
  - `histchars` behavior linkage.
  - History comment char used for timestamps in history file.

### 2) Builtin Command API Surface (documented in this chunk)
- General builtin parsing contract:
  - Most builtins accept `--` as end-of-options unless explicitly exempted.
  - `:`, `true`, `false`, `test`/`[` do not treat `--` specially.
  - Some builtins process leading `-` arguments without needing `--` (`exit`, `return`, `break`, `continue`, `let`, `shift`, etc.).
- Builtins covered include (non-exhaustive category view):
  - Execution/context: `:`, `.`, `source`, `builtin`, `command`, `eval`, `exec`, `type`.
  - Control flow: `break`, `continue`, `return`, `exit`, `wait`, `suspend`.
  - Process/job control: `bg`, `fg`, `jobs`, `kill`, `disown`, `wait`.
  - State/options: `set`, `shopt`, `trap`, `times`, `umask`, `ulimit`.
  - Namespace/variables: `declare`/`typeset`, `local`, `readonly`, `export`, `unset`.
  - History/lookup: `history`, `hash`, `fc`, `help`.
  - Completion/readline: `bind`, `complete`, `compgen`, `compopt`.
  - I/O and data utilities: `read`, `mapfile`/`readarray`, `printf`, `echo`, `pwd`, `pushd`/`popd`.
  - Boolean/test: `test`, `[`, `true`, `false`.

### 3) High-Value Builtin Option/Data Contracts
- `bind`:
  - Keymap selection (`-m`), query/list/unbind/rebind forms, file load (`-f`), and shell-hook bindings (`-x keyseq[: ]shell-command`).
  - Exposes runtime bridge variables for `-x` handlers: `READLINE_LINE`, `READLINE_POINT`, `READLINE_MARK`, optional `READLINE_ARGUMENT`.
- `complete` / `compgen` / `compopt`:
  - Completion specs by command or mode (`-D`, `-E`, `-I` with precedence rules).
  - Actions (`-A` classes), generators (`-W`, `-G`, `-F`, `-C`), filters (`-X`), affixes (`-P`, `-S`), behavior modifiers (`-o` options such as `filenames`, `nosort`, `nospace`, `plusdirs`).
  - Function-based completion contract uses `COMPREPLY`; function receives command/word context in positional params.
- `declare`/`typeset`:
  - Attribute control including arrays, integer, readonly, export, nameref, global/local behavior (`-g`, `-I`, etc.).
  - `-F` with `extdebug` reveals function definition file/line metadata.
- `set`:
  - Core shell mode controls (`-e`, `-u`, `-x`, `-C`, `-P`, `-T`, `-E`, `-o ...`) and positional parameter assignment behavior.
  - `-p` privileged mode contract: ignore/inhibit environment-driven startup influences (`ENV`, `BASH_ENV`, inherited functions, `SHELLOPTS`, `BASHOPTS`, `CDPATH`, `GLOBIGNORE`).
  - `-r` restricted mode cannot be unset.
- `shopt`:
  - Optional behavior toggles and query modes (`-s`, `-u`, `-q`, `-p`, `-o`).
  - This chunk includes a long option catalog (examples: `array_expand_once`, `extglob`, `nullglob`, `failglob`, `globstar`, `inherit_errexit`, `lastpipe`, `sourcepath`, `varredir_close`, `restricted_shell`).
- `trap`:
  - Signal/action registration and introspection (`-l`, `-p`, `-P`), with `EXIT`, `DEBUG`, `RETURN`, `ERR` pseudo-signals and explicit exception cases for `ERR` firing.
- `wait`:
  - Wait by PID/jobspec, any-child mode (`-n`), identifier capture (`-p varname`), termination-vs-status-change (`-f`).
  - Distinct exit-code contracts (notably `127` and signal-interrupted `>128`).
- `ulimit`:
  - Hard/soft limit control (`-H`, `-S`) plus resource-specific selectors and unit semantics.
- `unset`:
  - Variable/function unset modes (`-v`, `-f`, `-n`) and caveat that unsetting certain special variables removes special behavior even after reassign.

### 4) Compatibility-Level Configuration API
- Compatibility mode mechanism documented:
  - Historic `shopt compatNN` flags (mutually exclusive behavior model).
  - `BASH_COMPAT` variable as preferred/required mechanism in newer versions.
- Chunk includes behavior deltas for:
  - `compat31`, `compat32`, `compat40`, `compat41`, `compat42`, `compat43`, `compat44`, `compat50`, `compat51`, `compat52`.
- Data contract:
  - `BASH_COMPAT` accepts dotted versions (e.g., `4.2`) or integer aliases (e.g., `42`).

### 5) Restricted-Shell (`rbash`) Policy Contract
- Entry modes: invocation as `rbash` or `-r`.
- Restrictions documented include prohibitions on:
  - `cd`, mutating/unsetting selected env vars (`SHELL`, `PATH`, `HISTFILE`, `ENV`, `BASH_ENV`), slash-containing command names/selected args, selected redirections, `exec` replacement, enabling/disabling builtins via `enable`, `command -p`, and turning off restricted mode.
- Important semantic caveat:
  - Restrictions are enforced after startup files are read.
  - Executing a shell script causes spawned shell for that script to run without restrictions.

### 6) File/Data References Exposed at End of Manpage
- Startup/history/readline file locations listed:
  - `/bin/bash`, `/etc/profile`, `~/.bash_profile`, `~/.bashrc`, `~/.bash_logout`, `~/.bash_history`, `~/.inputrc`.
- Bug-report submission channel and required metadata fields are specified.

## Control Flow and Behavioral Semantics

### 1) Parsing and dispatch behavior embedded in builtins
- `. filename` / `source filename` executes in current shell context (no subprocess boundary), with path lookup behavior controlled by `sourcepath` and `-p` rules.
- `command` and `builtin` explicitly alter normal lookup precedence.
- `exec` replaces shell process image if successful; failure behavior differs by interactivity and `shopt execfail`.

### 2) Loop/function flow primitives
- `break n` / `continue n` unwind or resume across nested loops with numeric depth validation.
- `return [n]` ends function or sourced script context, including trap interaction semantics.
- `exit [n]` shell termination path is documented in builtins section.

### 3) Error and trap flow
- `set -e` (`errexit`) and `trap ERR` share exception conditions (if/while tests, non-final pipeline elements unless `pipefail`, boolean lists, negation with `!`, etc.).
- Trap inheritance changes with `set -E` (`ERR`) and `set -T` (`DEBUG`/`RETURN`), and with `extdebug` mode.

### 4) Asynchronous/job flow
- `wait` supports per-id and any-child synchronization patterns.
- Job-control builtins (`bg`, `fg`, `jobs`, `disown`, `kill`) expose foreground/background and job-table workflow.

### 5) Completion engine flow
- Completion resolution path is programmable and composable: action generation, function/command hooks, filtering, post-processing, and fallback/default routing (`-D/-E/-I`, `-o` behaviors).

### 6) Compatibility level as runtime branch selector
- `BASH_COMPAT`/`compatNN` settings act as global behavior gates that alter parsing, expansion, arithmetic, and builtin behavior to emulate older semantics.

## Dependencies and External Interfaces
- Readline dependency:
  - `bind` and completion behavior rely on readline keymaps/functions/variables and interactive line state.
- POSIX/system interfaces:
  - Signal model and signal naming from `<signal.h>` (`trap`, `kill`).
  - Process and job control facilities (`wait`, `bg`, `fg`, `jobs`, `suspend`).
  - Kernel/OS resource limits for `ulimit` resources and hard/soft constraints.
- Filesystem/environment dependencies:
  - Startup/profile/history/inputrc file paths.
  - `PATH`-based lookup, `CDPATH`, and environment propagation rules.
- Locale/collation dependence (documented in `test`/`[[` comparisons and compat notes).

## Risks / Footguns
- `set -e` complexity:
  - Exception-heavy semantics can produce surprising non-exits or exits depending on command context.
- Trap side effects:
  - `DEBUG`/`ERR`/`RETURN` traps can alter control flow and are affected by inheritance toggles (`-E`, `-T`, `extdebug`).
- Completion execution surface:
  - `complete -C` runs commands in subshell; `-F` runs shell functions in current shell; both can execute arbitrary code during tab completion.
- `bind -x` command hooks:
  - Keystrokes can trigger shell command execution with mutable editing-buffer variables, increasing accidental or malicious execution risk in shared configs.
- `unset` of special variables:
  - Certain names lose special semantics permanently for the session once unset.
- Compatibility mode drift:
  - Setting older compatibility levels can silently alter parsing/expansion/comparison behavior, impacting script portability and test reproducibility.
- Restricted shell limitations:
  - Restrictions are not absolute sandboxing; startup scripts run before enforcement and script execution path can drop restrictions in spawned shell.
- History expansion hazards:
  - `!` substitutions can rewrite commands unexpectedly; safer preview paths (`history -p`) are documented but optional.
- `source` path behavior:
  - Search rules vary with mode/options; unintended file sourcing is possible if path assumptions are wrong.

## Unresolved Cross-Chunk References
- This chunk starts mid-paragraph (tail end of earlier `HISTORY`/readline discussion), so the opening context for the first visible lines is in chunk `00001-of-00002`.
- Multiple references point to earlier sections not present in this byte range:
  - `Shell Variables`, `SHELL GRAMMAR`, `COMMAND EXECUTION`, `PROMPTING`, `READLINE`, `Programmable Completion`, `HISTORY`, `Pathname Expansion`, `Pattern Matching`, and related “above” anchors.
- No forward unresolved content remains inside this file from this range: this chunk reaches the terminal `BUGS` section and file end markers.

## Notes on Interpretation Boundaries
- This is manpage specification text, not implementation source code.
- “Control flow” and “dependencies” in this report refer to documented shell/runtime semantics and external interfaces, not C call graphs.
