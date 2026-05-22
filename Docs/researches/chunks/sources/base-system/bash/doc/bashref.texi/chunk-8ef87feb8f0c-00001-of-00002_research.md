# Chunk Research Report

- Worker slot: 20
- Chunk id: `chunk-8ef87feb8f0c-00001-of-00002`
- Source: `sources/base-system/bash/doc/bashref.texi`
- Byte range analyzed: `0-262144`
- Scope note: analysis is limited to this byte range; content is truncated near `@item histchars` in `Bash Variables`.

## 1) Coverage Map (Visible Structure)

### 1.1 Front matter and manual scaffolding
- Texinfo header, title page, license/copyright block.
- `@setfilename bashref.info`, `@settitle Bash Reference Manual`, `@include version.texi`.
- Top-level menu appears with full manual chapter list, but only part is in this chunk.

### 1.2 Nodes/chapters fully or mostly present in this chunk
- `Introduction`
- `Definitions`
- `Basic Shell Features`
  - `Shell Syntax`
    - `Shell Operation`
    - `Quoting` (`Escape Character`, `Single Quotes`, `Double Quotes`, `ANSI-C Quoting`, `Locale-Specific Translation`, `Creating Internationalized Scripts`)
    - `Comments`
  - `Shell Commands`
    - `Reserved Words`
    - `Simple Commands`
    - `Pipelines`
    - `Lists of Commands`
    - `Compound Commands`
      - `Looping Constructs`
      - `Conditional Constructs`
      - `Grouping Commands`
    - `Coprocesses`
    - `GNU Parallel`
  - `Shell Functions`
  - `Shell Parameters`
    - `Positional Parameters`
    - `Special Parameters`
  - `Shell Expansions`
    - `Brace Expansion`
    - `Tilde Expansion`
    - `Shell Parameter Expansion`
    - `Command Substitution`
    - `Arithmetic Expansion`
    - `Process Substitution`
    - `Word Splitting`
    - `Filename Expansion`
      - `Pattern Matching`
    - `Quote Removal`
  - `Redirections`
  - `Executing Commands`
    - `Simple Command Expansion`
    - `Command Search and Execution`
    - `Command Execution Environment`
    - `Environment`
    - `Exit Status`
    - `Signals`
  - `Shell Scripts`
- `Shell Builtin Commands`
  - `Bourne Shell Builtins`
  - `Bash Builtin Commands`
  - `Modifying Shell Behavior`
    - `The Set Builtin`
    - `The Shopt Builtin`
  - `Special Builtins`
- `Shell Variables`
  - `Bourne Shell Variables`
  - `Bash Variables` (partial in this chunk)

## 2) Visible APIs, Config, and Data Surfaces

This file is documentation, but it defines Bash’s public language/runtime interface. The APIs below are directly specified in this chunk.

### 2.1 Language/syntax API surface
- Reserved words explicitly listed: `if then elif else fi time for in until while do done case esac coproc select function { } [[ ]] !`.
- Pipeline syntax: `[time [-p]] [!] command1 [ | or |& command2 ] ...`.
- List operators: `;`, `&`, `&&`, `||`, and newline delimiters.
- Looping constructs: `until`, `while`, `for`, arithmetic `for ((...;...;...))`.
- Conditional constructs: `if`, `case`, `select`, `[[ ... ]]`, `(( ... ))`.
- Grouping forms: `( list )` (subshell) and `{ list; }` (current shell).
- Coprocess syntax: `coproc [NAME] command [redirections]`.

### 2.2 Expansion API surface
- Documented expansion order:
  1. Brace expansion
  2. Tilde expansion
  3. Parameter/variable expansion, arithmetic expansion, command substitution (left-to-right)
  4. Word splitting
  5. Filename expansion
  6. Quote removal
- Process substitution (`<(...)`, `>(...)`) occurs with parameter/command/arithmetic expansion on supporting systems.
- Parameter expansion operators include default/assign/error/alternate (`:-`, `:=`, `:?`, `:+`), substring extraction, indirect expansion (`${!name}`), length (`${#name}`), pattern removal/replacement, case-modification, and transformation operators.

### 2.3 Redirection API surface
- Input/output forms: `<`, `>`, `>|`, `>>`, `<>`.
- Combined stdout+stderr forms: `&>word`, `>&word`, `&>>word`.
- Here docs and strings: `<<`, `<<-`, `<<<`.
- FD duplication/move: `<&`, `>&`, `<&digit-`, `>&digit-`.
- Named-FD form with descriptor variables: `{varname}` prefix.
- Special paths handled by Bash in redirections: `/dev/fd/N`, `/dev/stdin`, `/dev/stdout`, `/dev/stderr`, `/dev/tcp/host/port`, `/dev/udp/host/port`.

### 2.4 Builtin command API surface documented in this chunk
- Bourne-family builtins visible: `:`, `.`, `break`, `cd`, `continue`, `eval`, `exec`, `exit`, `export`, `false`, `getopts`, `hash`, `pwd`, `readonly`, `return`, `shift`, `test`/`[`, `times`, `trap`, `true`, `umask`, `unset`.
- Bash builtins visible (this chunk section): `alias`, `bind`, `builtin`, `caller`, `command`, `declare`, `echo`, `enable`, `help`, `let`, `local`, `logout`, `mapfile`, `printf`, `read`, `readarray`, `source`, `type`, `typeset`, `ulimit`, `unalias`.
- Behavior-control builtins:
  - `set` with short flags, long `-o` options, positional-parameter controls.
  - `shopt` with `-s/-u/-q/-p/-o` and extensive option catalog.

### 2.5 Shell option and optional-behavior catalog (config surface)
- `set`/`set -o` options in this chunk include, among others: `errexit`, `nounset`, `pipefail`, `posix`, `noclobber`, `xtrace`, `verbose`, `monitor`, `physical`, `braceexpand`, `histexpand`, `functrace`, `errtrace`.
- `shopt` options listed include, among others: `extglob`, `extdebug`, `lastpipe`, `globstar`, `nullglob`, `failglob`, `nocaseglob`, `nocasematch`, `sourcepath`, `varredir_close`, `inherit_errexit`, `checkwinsize`, `histappend`, `progcomp`.

### 2.6 Variables/data surfaces described
- Bourne-style variables documented: `CDPATH`, `HOME`, `IFS`, `MAIL`, `MAILPATH`, `OPTARG`, `OPTIND`, `PATH`, `PS1`, `PS2`.
- Bash variable section is substantial in this chunk and includes: `_`, `BASH`, `BASHOPTS`, `BASHPID`, `BASH_ALIASES`, `BASH_ARGC`, `BASH_ARGV`, `BASH_ARGV0`, `BASH_CMDS`, `BASH_COMMAND`, `BASH_COMPAT`, `BASH_ENV`, `BASH_EXECUTION_STRING`, `BASH_LINENO`, `BASH_LOADABLES_PATH`, `BASH_MONOSECONDS`, `BASH_REMATCH`, `BASH_SOURCE`, `BASH_SUBSHELL`, `BASH_TRAPSIG`, `BASH_VERSINFO`, `BASH_VERSION`, `BASH_XTRACEFD`, `CHILD_MAX`, `COLUMNS`, completion variables (`COMP_*`, `COMPREPLY`), `COPROC`, `DIRSTACK`, `ENV`, `EPOCHREALTIME`, `EPOCHSECONDS`, `EUID`, `EXECIGNORE`, `FCEDIT`, `FIGNORE`, `FUNCNAME`, `FUNCNEST`, `GLOBIGNORE`, `GLOBSORT`, `GROUPS`, then partial `histchars` entry where the chunk ends.

## 3) Control Flow and Runtime Behavior Specified

### 3.1 Shell read/execute pipeline
The chunk explicitly defines a high-level execution pipeline:
1. Read input (`-c`, file, or terminal).
2. Tokenize into words/operators with quoting and alias rules.
3. Parse into simple/compound commands.
4. Perform expansions.
5. Apply redirections and remove redirection syntax from argv.
6. Execute command.
7. Optionally wait and collect exit status.

### 3.2 Simple command expansion order
For a simple command, behavior is ordered:
1. Save assignment words and redirections.
2. Expand remaining words and resolve command name/args.
3. Perform redirections.
4. Expand+apply assignment RHS.
Special cases are documented for "no command name" paths and readonly-assignment failures.

### 3.3 Command resolution and dispatch flow
Command search algorithm described:
1. If no slash: check shell function.
2. Else check builtin table.
3. Else search `PATH` with command hash table.
4. If still missing: invoke `command_not_found_handle` function if defined; otherwise return `127`.
5. If found or slash present: execute in separate environment.
6. If not executable format and not directory: treat as shell script.

### 3.4 Execution environment and subshell model
- Distinguishes current shell execution environment vs separate command environment.
- Identifies when subshells are created (command substitution, `(...)`, async commands, most pipeline segments).
- Notes `lastpipe` behavior as a condition where last pipeline element may execute in current shell when job control is off.

### 3.5 Signals and job-control-dependent branches
- Documents different `SIGINT`/keyboard-signal behavior for:
  - job control enabled vs disabled
  - interactive vs non-interactive shells
- Defines SIGHUP forwarding behavior and `huponexit` option effects.

## 4) Dependencies and Integration Points

### 4.1 Standards/runtime dependencies
- POSIX shell model is referenced repeatedly (including special builtins behavior in POSIX mode).
- Semantics align with process and exit-status conventions (`waitpid` model, 8-bit status range, `128+N` for fatal signals).

### 4.2 OS feature dependencies
- Redirection special files and sockets depend on OS support (`/dev/fd`, `/dev/tcp`, `/dev/udp`) with documented fallback/emulation behavior.
- Process substitution availability is system-dependent.
- Resource controls (`ulimit` options and units) are platform-dependent.

### 4.3 Library/tool integration
- Readline integration via `bind` and `read -e/-E`.
- Dynamic builtin loading via `enable -f` and `BASH_LOADABLES_PATH` (shared objects).
- External tooling mentioned explicitly: GNU Parallel (`@command{parallel}`) integration section.

## 5) Risks and Footguns Highlighted by This Chunk

- `set -e` behavior has many exceptions (conditionals/lists/pipelines/subshell contexts), making failure handling non-intuitive.
- Redirection order is semantically significant (`2>&1 >file` vs `>file 2>&1`).
- FD management using `{varname}` plus `varredir_close` can leak or auto-close descriptors depending on option state.
- `BASH_XTRACEFD` misuse can close important descriptors (e.g., setting to stderr fd then unsetting).
- Regex/pattern behavior in `[[ ... =~ ... ]]`, `case`, and globbing is heavily option-dependent (`extglob`, `nocasematch`, locale effects).
- Dynamic scoping of shell variables/functions can create subtle state coupling across function calls.
- `enable -f` introduces runtime-loaded code (shared objects), which is a strong extension point and potential safety/reproducibility risk.
- Many behaviors vary in POSIX mode vs default Bash mode; scripts that assume one mode can regress in the other.

## 6) Unresolved Cross-Chunk References

This chunk includes many `@pxref`/menu references outside the analyzed byte range or only partially present here.

### 6.1 Truncated-in-chunk content
- `Bash Variables` entry for `histchars` is cut mid-description at chunk end.
- Remaining `Bash Variables` entries continue in chunk `00002`.

### 6.2 Referenced chapters not contained in this chunk
Top menu references that are outside this chunk and require chunk `00002` (or later sections in file):
- `Bash Features`
- `Job Control`
- `Command Line Editing`
- `Using History Interactively`
- `Installing Bash`
- `Reporting Bugs`
- `Major Differences From The Bourne Shell`
- `GNU Free Documentation License`
- `Indexes`

### 6.3 Intra-manual links that rely on later sections
Several sections in this chunk point to later/manual-external sections for full semantics, including:
- `Invoking Bash`
- `Bash POSIX Mode`
- `Shell Compatibility Mode`
- `Command Line Editing` / Readline-specific sections
- `Programmable Completion`
- `Job Control` detail chapters

## 7) Notes for Per-File Merge Stage

- This chunk provides the core Bash language and builtin semantic specification plus the beginning of variable catalog.
- Merge stage should join with `chunk-8ef87feb8f0c-00002-of-00002` to complete variable list tail, Bash feature chapters, startup/invocation policy details, and indexing/license sections.
