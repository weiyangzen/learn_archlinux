# Research: sources/base-system/bash/doc/bashref.html

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bash/doc/bashref.html`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.html/chunk-43a32db8ca18-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.html/chunk-43a32db8ca18-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.html/chunk-43a32db8ca18-00003-of-00004_research.md` |
| 4 | 786432-1040870 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.html/chunk-43a32db8ca18-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-43a32db8ca18-00001-of-00004`

# Chunk Research Report

- Worker slot: 24
- Chunk id: `chunk-43a32db8ca18-00001-of-00004`
- Source: `sources/base-system/bash/doc/bashref.html`
- Byte range: `0-262144`
- Scope note: Findings below are strictly from this byte range only.

## 1) Document coverage in this chunk

This chunk contains:
- Document preamble and full table of contents for the Bash Reference Manual (Version 5.3 shown in header text).
- Full content of:
  - Chapter 1 `Introduction`
  - Chapter 2 `Definitions`
  - Chapter 3 `Basic Shell Features`
- Start of Chapter 4 `Shell Builtin Commands`, section 4.1 (`Bourne Shell Builtins`) through partial `cd` entry.

The chunk ends mid-sentence inside `cd` documentation (`If directory is ...` continuation is outside this chunk).

## 2) Visible APIs / syntax / config surfaces

### 2.1 Shell language and command syntax (explicitly documented)

Major visible forms:
- Pipeline: `[time [-p]] [!] command1 [ | or |& command2 ] ...`
- Lists: `;`, `&`, `&&`, `||`
- Looping:
  - `until test-commands; do consequent-commands; done`
  - `while test-commands; do consequent-commands; done`
  - `for name [ [in words ...] ; ] do commands; done`
  - `for (( expr1 ; expr2 ; expr3 )) [;] do commands ; done`
- Conditionals:
  - `if ... then ... [elif ...] [else ...] fi`
  - `case word in ... esac` with clause terminators `;;`, `;&`, `;;&`
  - `select name [in words ...]; do commands; done`
  - Arithmetic conditional command: `(( expression ))`
  - Extended test command: `[[ expression ]]`
- Grouping:
  - Subshell grouping: `( list )`
  - Same-shell grouping: `{ list; }`
- Coprocess:
  - `coproc [NAME] command [redirections]`
  - Recommended: `coproc NAME { command; }`
- Function definitions:
  - `fname () compound-command [ redirections ]`
  - `function fname [()] compound-command [ redirections ]`

### 2.2 Expansion API surface

Documented order and forms:
- Order: brace -> (tilde, parameter/variable, arithmetic, command substitution, process substitution) -> word splitting -> filename expansion -> quote removal.
- Brace expansion examples and compatibility toggle (`+B`, `set +B`).
- Tilde expansion forms: `~`, `~user`, `~+`, `~-`, `~N`, `~+N`, `~-N`.
- Parameter expansion families visible in chunk:
  - Default/assign/error/alternate forms: `${p-word}`, `${p:-word}`, `${p:=word}`, `${p:?word}`, `${p:+word}`
  - Substring forms: `${p:offset}`, `${p:offset:length}`
  - Indirection: `${!name}`
  - Name/keys expansion: `${!prefix*}`, `${!prefix@}`, `${!name[@]}`, `${!name[*]}`
  - Length: `${#parameter}`
  - Prefix/suffix trimming: `${p#word}`, `${p##word}`, `${p%word}`, `${p%%word}`
  - Pattern substitution: `${p/pat/repl}`, `${p//pat/repl}`, `${p/#pat/repl}`, `${p/%pat/repl}`
  - Case conversion: `${p^pat}`, `${p^^pat}`, `${p,pat}`, `${p,,pat}`
  - Parameter transformation: `${p@operator}` with operators `U,u,L,Q,E,P,A,K,a,k`
- Command substitution:
  - `$(command)`
  - legacy backticks
  - alternate current-environment form `${ command; }`
  - `REPLY` capture variant `${| command; }`
- Arithmetic expansion: `$(( expression ))`
- Process substitution: `<(list)`, `>(list)`

### 2.3 Redirection API surface

Documented operators and special paths:
- Input/output/append: `[n]<word`, `[n]>[|]word`, `[n]>>word`
- Combined stdout+stderr: `&>word`, `>&word`, `&>>word`
- Here-doc / here-string: `[n]<<[-]word`, `[n]<<< word`
- FD duplication/move/open RW:
  - `[n]<&word`, `[n]>&word`
  - `[n]<&digit-`, `[n]>&digit-`
  - `[n]<>word`
- Dynamic FD allocation via `{varname}` prefix and `varredir_close` behavior.
- Special redirection targets:
  - `/dev/fd/<fd>`, `/dev/stdin`, `/dev/stdout`, `/dev/stderr`
  - `/dev/tcp/host/port`, `/dev/udp/host/port`

### 2.4 Builtins visible in this chunk

Chapter 4.1 entries included fully/partially:
- `:` (colon builtin)
- `.` / `source` equivalent, including `-p` path semantics and trap behavior notes with `-T`
- `break [n]`
- `cd` partially shown (`-L`, `-P`, `-e`, `-@`, `CDPATH`, symlink resolution behavior), but entry is truncated before completion

### 2.5 Shell variables, special parameters, options surfaced

Visible variables/parameters (non-exhaustive but explicitly mentioned in-range):
- Locale/i18n: `LANG`, `LC_MESSAGES`, `TEXTDOMAIN`, `TEXTDOMAINDIR`
- Execution/timing/prompt/reply: `TIMEFORMAT`, `PS3`, `REPLY`
- Function/runtime: `FUNCNAME`, `FUNCNEST`, `BASH_REMATCH`, `$PPID`
- Expansion/path/globbing: `IFS`, `HOME`, `PWD`, `OLDPWD`, `PATH`, `MAILPATH`, `CDPATH`, `GLOBIGNORE`, `GLOBSORT`, `LC_COLLATE`, `LC_ALL`
- Special parameters section covers: `$*`, `$@`, `$#`, `$?`, `$-`, `$$`, `$!`, `$0`

Visible option/config flags discussed in behavior:
- Shell options (`set` / shell mode): `-c`, `-i`, `-k`, `-e`, `-f`, `+B`, `pipefail`, `noclobber`
- `shopt` options (mentioned in this chunk):
  - Parsing/expansion/matching: `extglob`, `globstar`, `globasciiranges`, `nocasematch`, `nocaseglob`, `nullglob`, `failglob`, `dotglob`, `globskipdots`, `patsub_replacement`
  - Execution/signal/locals: `lastpipe`, `inherit_errexit`, `huponexit`, `localvar_unset`, `sourcepath`, `varredir_close`, `interactive_comments`, `noexpand_translation`

## 3) Control flow semantics captured in this chunk

### 3.1 High-level shell lifecycle flow

A concrete ordered flow is explicitly defined:
1. Read input (`file`, `-c` string, or terminal).
2. Tokenize into words/operators with quoting rules and alias expansion.
3. Parse into simple/compound commands.
4. Perform expansions.
5. Apply redirections and remove redirection operands from argv.
6. Execute command.
7. Optionally wait and collect exit status.

### 3.2 Command resolution/execution flow

For simple commands without `/` in name:
1. Try shell function.
2. Try builtin.
3. Search `PATH` (with hash table acceleration).
4. Fallback hook: `command_not_found_handle` if defined.
5. Else return 127.

If executable found or command includes `/`:
- Execute in separate environment.
- If file not executable format and not a directory, treat as shell script.

### 3.3 Execution environment boundaries

The text distinguishes:
- Current shell context (functions, `{ list; }`, some builtins).
- Subshell contexts (`(list)`, most pipeline elements, command substitution, async commands), with explicit non-persistence of side effects.
- Export/trap behavior and job-control-dependent signal behavior.

## 4) Data model and definitional content in-range

Chapter 2 provides glossary-style canonical definitions used by later sections:
- `token`, `word`, `operator`, `control operator`, `reserved word`, `metacharacter`, `name`, `signal`, `exit status`, etc.

These definitions act as foundational schema for parsing/execution descriptions in Chapter 3.

## 5) External/runtime dependencies visible in this chunk

- POSIX semantics/features are repeatedly referenced (mode differences and command behavior constraints).
- C/POSIX interfaces explicitly named:
  - `isspace()` for whitespace class semantics.
  - `waitpid` for exit status basis.
  - POSIX regex interfaces (`regcomp`, `regexec`) for `[[ ... =~ ... ]]` behavior context.
- System capabilities required for some features:
  - Named pipes or `/dev/fd` for process substitution.
  - `/dev/tcp` and `/dev/udp` support path handling by Bash.
- External toolchain for i18n workflow:
  - `gettext` infrastructure
  - `msgfmt`
  - `bash --dump-po-strings`
- External utility referenced for parallelization context: GNU Parallel.

## 6) Risks, edge cases, and footguns called out by the text

- Quoting complexity in regex conditions (`[[ ... =~ ... ]]`), especially backslash and quote interactions.
- `BASH_REMATCH` is global scope; local declaration can cause unexpected behavior.
- Redirection order materially changes behavior (`ls >file 2>&1` vs `ls 2>&1 >file`).
- FD values `>9` may conflict with shell internals.
- Here-doc expansion depends on delimiter quoting; easy source of accidental interpolation.
- `GLOBIGNORE` implicitly enables `dotglob` (behavioral surprise); hidden file matching changes.
- `extglob` changes parser behavior; must be enabled before parsing relevant constructs.
- Extended glob against long strings noted as potentially slow.
- POSIX mode toggles semantics in multiple areas (e.g., `time` parsing, function naming constraints, tilde behavior contexts).
- In non-job-control contexts, signal handling behavior differs and can surprise script authors.

## 7) Unresolved cross-chunk references

The chunk contains many forward references whose definitions are outside this byte range. Key unresolved targets:
- Builtin detail sections: `The Set Builtin`, `The Shopt Builtin`, `Bash Builtin Commands`, `Special Builtins`
- Variables/reference chapters: `Bash Variables`, `Arrays`, `Shell Arithmetic`, `Bash Conditional Expressions`
- Behavioral chapters: `Invoking Bash`, `Bash and POSIX`, `Aliases`, `Job Control`, `Job Control Builtins`
- Remaining Chapter 4 entries after partial `cd` (`continue`, `eval`, `exec`, etc.) are outside this chunk.

## 8) Chunk boundary integrity notes

- Start boundary appears clean (document header/metadata included).
- End boundary is mid-HTML-tag and mid-sentence within `cd` builtin documentation (`4.1 Bourne Shell Builtins`), so semantic completion of `cd` and subsequent builtins must be recovered from the next chunk.

### Chunk 2: `chunk-43a32db8ca18-00002-of-00004`

# Chunk Research: `sources/base-system/bash/doc/bashref.html` (chunk `chunk-43a32db8ca18-00002-of-00004`)

## Scope
- Source path: `sources/base-system/bash/doc/bashref.html`
- Byte range analyzed: `262144-524288`
- Chunk length: `262,144` bytes
- This report is strictly limited to this chunk.

## File Type and Role
- This chunk is HTML documentation from the Bash Reference Manual, not executable code.
- It acts as a normative behavior specification for Bash runtime semantics.
- The visible content in this slice spans:
  - Tail of builtin docs (starting mid-`cd` description)
  - `4.2 Bash Builtin Commands` (large portion)
  - `4.3 Modifying Shell Behavior` (`set`, `shopt`)
  - `4.4 Special Builtins`
  - `5 Shell Variables` (`5.1` and `5.2`)
  - `6 Bash Features` from `6.1` through `6.8.1` (ending mid-transition to `Controlling the Prompt`)

## Section/Anchor Coverage Visible in This Chunk
Top-level and subsection anchors detected in-range:
- `Bash-Builtin-Commands` (4.2)
- `Modifying-Shell-Behavior-1` (4.3)
  - `The-Set-Builtin-1` (4.3.1)
  - `The-Shopt-Builtin-1` (4.3.2)
- `Special-Builtins-1` (4.4)
- `Shell-Variables-1` (5)
  - `Bourne-Shell-Variables-1` (5.1)
  - `Bash-Variables-1` (5.2)
- `Bash-Features-2` (6)
  - `Invoking-Bash-1` (6.1)
  - `Bash-Startup-Files-1` (6.2)
  - `Interactive-Shells-1` (6.3)
    - `What-is-an-Interactive-Shell_003f-1`
    - `Is-this-Shell-Interactive_003f-1`
    - `Interactive-Shell-Behavior-1`
  - `Bash-Conditional-Expressions-1` (6.4)
  - `Shell-Arithmetic-1` (6.5)
  - `Aliases-1` (6.6)
  - `Arrays-1` (6.7)
  - `The-Directory-Stack-1` (6.8)
    - `Directory-Stack-Builtins-1` (6.8.1)

## Visible APIs / Config / Data Contracts

### 1) Builtin command API surface visible in this chunk
Builtin entries explicitly documented in this chunk include the following command signatures and behavior contracts:
- Control flow/process/env:
  - `continue [n]`
  - `eval [arguments]`
  - `exec [-cl] [-a name] [command [arguments]]`
  - `exit [n]`
  - `return [n]`
  - `shift [n]`
  - `times`
  - `trap [-lpP] [action] [sigspec ...]`
  - `source [-p path] filename [arguments]`
- Variable and attribute management:
  - `export [-fn] [-p] [name[=value]]`
  - `readonly [-aAf] [-p] [name[=value]] ...`
  - `unset [-fnv] [name]`
  - `declare [-aAfFgiIlnrtux] [-p] [name[=value] ...]`
  - `typeset [-afFgrxilnrtux] [-p] [name[=value] ...]`
  - `local [option] name[=value] ...`
- Option parsing and shell state:
  - `getopts optstring name [arg ...]`
  - `set [...]` and `set -o`, `set +o`
  - `shopt [-pqsu] [-o] [optname ...]`
- Command lookup/introspection:
  - `hash [-r] [-p filename] [-dt] [name]`
  - `builtin [shell-builtin [args]]`
  - `command [-pVv] command [arguments ...]`
  - `type [-afptP] [name ...]`
  - `enable [-a] [-dnps] [-f filename] [name ...]`
  - `help [-dms] [pattern]`
- Directory and stack behavior:
  - `pwd [-LP]`
  - `dirs [-clpv] [+N | -N]`
  - `popd [-n] [+N | -N]`
  - `pushd [-n] [+N | -N | dir]`
- Aliasing and line editing:
  - `alias [-p] [name[=value] ...]`
  - `unalias [-a] [name ...]`
  - `bind [...]`
- I/O and formatting:
  - `printf [-v var] format [arguments]`
  - `read [-Eers] [-a aname] [-d delim] [-i text] [-n nchars] [-N nchars] [-p prompt] [-t timeout] [-u fd] [name ...]`
  - `mapfile` / `readarray` forms
- Other visible builtins:
  - `false`, `true`, `echo`, `let`, `caller`, `logout`, `ulimit`, `umask`, `test`, `[`

Notable behavioral contracts in this chunk:
- `exec` failure behavior differs by shell type:
  - Non-interactive shells may exit unless `execfail` is enabled.
  - Interactive shells return non-zero.
  - Subshell exits unconditionally on `exec` failure.
- `getopts` does not auto-reset `OPTIND`; caller must reset between parsing passes.
- `hash` option precedence when mutually exclusive options are combined:
  - `-t` > `-p` > `-d`.
- `test`/`[` are argument-count sensitive, and `[` requires trailing `]`.
- `return` has trap-context-specific status behavior (`RETURN`, `DEBUG` descriptions are visible).

### 2) `set` builtin option/config surface
Visible as invocation flags at shell startup and runtime toggles:
- Short options including: `-a -b -e -f -h -k -m -n -p -t -u -v -x -B -C -E -H -P -T`
- `-o option-name` / `+o option-name` bridge options.
- Data contract:
  - With no args, `set` prints variables and functions in reusable format.
  - Remaining arguments after option parsing replace positional parameters.

### 3) `shopt` option/config surface
Documented `shopt` interface:
- Enable/disable/query options via `-s`, `-u`, `-q`, and print/query formats via `-p`, `-o`.
- `-o` mode constrains names to `set -o` option universe.

### 4) POSIX special builtin classification
The POSIX special builtins are enumerated in this chunk:
- `break : . source continue eval exec exit export readonly return set shift times trap unset`
Behavioral distinction when Bash runs in POSIX mode:
- Special builtins found before shell functions.
- Failing special builtins may terminate non-interactive shell.
- Preceding assignment statements remain in shell environment.

### 5) Shell variable contracts visible here
`5.1` + `5.2` list many variable APIs. Visible variables include:
- Bourne-compatible: `CDPATH`, `HOME`, `IFS`, `MAIL`, `MAILPATH`, `OPTARG`, `OPTIND`, `PATH`, `PS1`, `PS2`
- Bash-specific (subset): `_`, `BASH`, `BASHOPTS`, `BASHPID`, `BASH_ALIASES`, `BASH_ARGC`, `BASH_ARGV`, `BASH_ARGV0`, `BASH_CMDS`, `BASH_COMMAND`, `BASH_COMPAT`, `BASH_ENV`, `BASH_EXECUTION_STRING`, `BASH_LINENO`, `BASH_LOADABLES_PATH`, `BASH_MONOSECONDS`, `BASH_REMATCH`, `BASH_SOURCE`, `BASH_SUBSHELL`, `BASH_TRAPSIG`, `BASH_VERSINFO`, `BASH_VERSION`, `BASH_XTRACEFD`, `CHILD_MAX`, `COLUMNS`, `COMP_CWORD`, `COMP_KEY`, `COMP_LINE`, `COMP_POINT`, `COMP_TYPE`, `COMP_WORDBREAKS`, `COMP_WORDS`, `COMPREPLY`, `COPROC`, `DIRSTACK`, `ENV`, `EUID`, `EXECIGNORE`, `FIGNORE`, `FUNCNAME`, `FUNCNEST`, `GLOBIGNORE`, `GLOBSORT`, `GROUPS`, `histchars`, `HISTCMD`, `HISTCONTROL`, `HISTFILE`, `HISTFILESIZE`, `HISTIGNORE`, `HISTSIZE`, `HISTTIMEFORMAT`, `HOSTFILE`, `HOSTNAME`, `HOSTTYPE`, `IGNOREEOF`, `INPUTRC`, `LANG`, `LC_ALL`, `LC_COLLATE`, `LC_CTYPE`, `LC_MESSAGES`, `LC_NUMERIC`, `LC_TIME`, `LINENO`, `LINES`, `MACHTYPE`, `MAILCHECK`, `MAPFILE`, `OLDPWD`, `OPTERR`, `OSTYPE`, `PIPESTATUS`, `POSIXLY_CORRECT`, `PPID`, `PROMPT_COMMAND`, `PROMPT_DIRTRIM`, `PS0`, `PS3`, `PS4`, `PWD`, `RANDOM`, `READLINE_ARGUMENT`, `READLINE_LINE`, `READLINE_MARK`, `READLINE_POINT`, `REPLY`, `SECONDS`, `SHELL`, `SHELLOPTS`, `SHLVL`, `SRANDOM`, `TIMEFORMAT`, `TMOUT`, `TMPDIR`, `UID`

Key data contracts exposed in this chunk:
- `PROMPT_COMMAND` may execute commands before prompt display.
- Completion variables (`COMP_*`, `COMPREPLY`) define programmable completion data interchange.
- `READLINE_*` variables are used by `bind -x` hooks.
- Locale variables (`LC_*`, `LANG`) affect sorting/comparison behavior.

### 6) Shell invocation and startup configuration (`6.1`/`6.2`)
CLI/interface contracts documented:
- Invocation forms:
  - `bash [long-opt] ... [argument ...]`
  - `bash ... -c string [argument ...]`
  - `bash ... -s ... [argument ...]`
- Long options include (visible in this chunk):
  - `--debugger`, `--dump-po-strings`, `--dump-strings`, `--help`, `--init-file/--rcfile`, `--login`, `--noediting`, `--noprofile`, `--norc`, `--posix`, `--pretty-print`, `--restricted`, `--verbose`, `--version`, plus others in list.
- Startup-file data flow is explicitly mode-dependent:
  - Login, non-login interactive, non-interactive, `sh`-name invocation, POSIX mode, remote daemon, and unequal euid/ruid paths.

### 7) Interactive behavior contracts (`6.3`)
Visible semantics include:
- Job control defaults and signal-handling differences.
- Prompt lifecycle involving `PROMPT_COMMAND`, `PS1`, `PS2`, `PS0`.
- Readline integration by default.
- History and history expansion default enablement.
- EOF and `ignoreeof` behavior and non-fatal interactive error behavior.

### 8) Expression and language contracts (`6.4`/`6.5`/`6.6`/`6.7`)
- Conditional expressions:
  - `[[` vs `test` ordering behavior note (`[[` locale lexical compare, `test` ASCII ordering note visible).
  - Special file path checks `/dev/fd/N`, `/dev/stdin`, `/dev/stdout`, `/dev/stderr`.
- Arithmetic:
  - Fixed-width integer model, C-like operator precedence, no overflow check, division-by-zero flagged.
- Aliases:
  - Alias substitution occurs at read/parse time, not execution time.
  - Alias expansion timing caveats in compound commands/functions are explicit.
- Arrays:
  - Indexed and associative arrays; indexed are zero-based.
  - Subscript expansion pipeline differs by indexed vs associative keys.
  - Negative index semantics for indexed arrays are documented (relative to max index + 1).
  - `${name[*]}` vs `${name[@]}` double-quote behavior is explicitly specified.
  - `unset` semantics differ between indexed and associative arrays for `*` and `@` keys.

### 9) Directory stack APIs (`6.8.1`)
Explicit builtins and behavior:
- `dirs`, `pushd`, `popd` signatures and option behavior.
- Stack indexing from left/right via `+N`/`-N`.
- `-n` suppresses directory change side effects.
- Successful `pushd`/`popd` invoke `dirs` to show resulting stack.
- `DIRSTACK` variable provides stack visibility.

## Control Flow and Behavioral Semantics

### A) Builtin execution/return control flow
- Builtins define explicit success/failure status contracts; script logic can branch solely via return status.
- Several builtins have mode-dependent paths:
  - `exec` branch behavior by interactive/non-interactive/subshell context.
  - POSIX special builtins can trigger shell exit for non-interactive failures.

### B) Startup mode state machine
- Shell mode detection (interactive, login, `sh` compatibility, POSIX mode, privilege mismatch) controls which startup files are sourced and which environment-derived settings are honored.
- This creates a deterministic but multi-branch boot pipeline with security implications.

### C) Completion and readline data flow
- Completion-related variables (`COMP_*`, `COMPREPLY`) and readline state variables (`READLINE_*`) form an interface boundary between shell core and user-defined completion/key-binding logic.
- `bind` and completion-related builtins participate in event-driven interactive control flow.

### D) Array and expansion flow
- Subscripts undergo staged expansions (parameter/variable, arithmetic, command substitution, quote removal; associative also includes tilde).
- Empty subscript results for indexed arrays are coerced to `0`, creating implicit fallback behavior.

### E) Directory stack mutation flow
- `pushd`/`popd` operations mutate stack first, then optionally call `cd` unless `-n` is used.
- Failure in `cd` after stack operation is an explicit branch returning non-zero.

## Dependencies and External Interfaces
- Readline subsystem dependency:
  - `bind`, prompt interaction, interactive command intake.
- Environment/file-system interfaces:
  - Startup files (`/etc/profile`, `~/.bash_profile`, `~/.bashrc`, etc.).
  - History/path/environment variables (`HIST*`, `PATH`, `HOME`, etc.).
- POSIX semantics dependency:
  - Special builtin semantics and POSIX mode behaviors.
- Locale subsystem dependency:
  - `LC_*`/`LANG` affecting sort/comparison and displayed ordering (including variable listing format and condition evaluation differences).

## Risks / Footguns Identified in This Chunk
- `eval` and `exec` are high-risk control points:
  - `eval` concatenates arguments and executes resulting command text.
  - `exec` can replace shell process or exit on failure depending on context.
- `trap` introduces asynchronous and context-sensitive control paths; incorrect assumptions can alter exit statuses and cleanup sequencing.
- `getopts` requires manual `OPTIND` reset for repeated parsing; omission causes hard-to-debug parser state leaks.
- Alias expansion timing can surprise authors:
  - Parse-time expansion means function-local alias definitions are unavailable until after function execution.
- Array unset syntax can trigger pathname expansion if unquoted (e.g., `unset a[4]`); documentation explicitly warns to quote if needed.
- Startup-file branch complexity can cause inconsistent behavior or accidental command execution across environments.
- `PROMPT_COMMAND`, `bind -x`, and completion hooks can execute arbitrary shell logic during interactive events.
- Locale-dependent comparisons (`[[` vs `test`) can introduce cross-locale behavior divergence.

## Unresolved Cross-Chunk References
This chunk begins and ends mid-stream and contains many references to sections outside this range.

Upstream (prior chunk) dependencies:
- The beginning of `cd` builtin description is truncated at chunk start.
- Earlier builtin entries and foundational command grammar/expansion chapters referenced by links are not fully present here.

Downstream (later chunks) dependencies:
- Chunk ends at start of `6.9 Controlling the Prompt`; prompt escape sequence details are not in this slice.
- Later chapters referenced by this chunk (e.g., full job control, command line editing, completion, history chapters) are outside this byte range.

Intra-document unresolved references visible in this chunk include:
- `Shell Expansions`, `Conditional Constructs`, `Job Control`, `Command Line Editing`, and similar “see ...” links that require other chunks for complete semantics.

## Constraints Compliance
- Only analyzed bytes `262144-524288` from `sources/base-system/bash/doc/bashref.html`.
- Only wrote chunk output file:
  - `Docs/researches/chunks/sources/base-system/bash/doc/bashref.html/chunk-43a32db8ca18-00002-of-00004_research.md`
- No per-file merged report was created.

### Chunk 3: `chunk-43a32db8ca18-00003-of-00004`

# Chunk Research: `sources/base-system/bash/doc/bashref.html` (chunk `chunk-43a32db8ca18-00003-of-00004`)

## Scope
- Source path: `sources/base-system/bash/doc/bashref.html`
- Byte range analyzed: `524288-786432`
- Chunk length: `262,144` bytes
- This report is limited strictly to this chunk.

## File Type and Role
- HTML documentation for the Bash Reference Manual.
- Not executable code; this is behavior/specification content that defines runtime contracts and user-facing command semantics.
- This chunk spans the tail of Bash features and major interactive subsystems:
  - `6.9` prompt control
  - `6.10` restricted shell
  - `6.11` POSIX alignment and POSIX mode behavior deltas
  - `6.12` compatibility mode toggles
  - `7` job control
  - `8` command-line editing / Readline / programmable completion
  - `9` interactive history (through the beginning of event designators)

## Section Coverage in This Chunk
Visible anchors/headings in-range:
- `6.9 Controlling the Prompt`
- `6.10 The Restricted Shell`
- `6.11 Bash and POSIX`
  - `6.11.1 What is POSIX?`
  - `6.11.2 Bash POSIX Mode`
- `6.12 Shell Compatibility Mode`
- `7 Job Control`
  - `7.1 Job Control Basics`
  - `7.2 Job Control Builtins`
  - `7.3 Job Control Variables`
- `8 Command Line Editing`
  - `8.1 Introduction to Line Editing`
  - `8.2 Readline Interaction`
    - `8.2.1` to `8.2.5`
  - `8.3 Readline Init File`
    - `8.3.1 Readline Init File Syntax`
    - `8.3.2 Conditional Init Constructs`
    - `8.3.3 Sample Init File`
  - `8.4 Bindable Readline Commands`
    - `8.4.1` to `8.4.8`
  - `8.5 Readline vi Mode`
  - `8.6 Programmable Completion`
  - `8.7 Programmable Completion Builtins`
  - `8.8 A Programmable Completion Example`
- `9 Using History Interactively`
  - `9.1 Bash History Facilities`
  - `9.2 Bash History Builtins`
  - `9.3 History Expansion`
  - `9.3.1 Event Designators` (truncated at chunk end)

## Visible APIs / Config / Data Contracts

### 1) Prompt expansion contracts (`6.9`)
Prompt escape sequences for `PS0`, `PS1`, `PS2`, `PS4` are explicitly documented here, including:
- Time/date/user/host/path/history expansion (`\d`, `\D{format}`, `\t`, `\A`, `\u`, `\h`, `\w`, `\!`, `\#`, etc.)
- Literal and control escapes (`\\`, `\a`, `\e`, `\n`, `\r`, octal `\nnn`)
- Non-printing span delimiters (`\[` and `\]`) for accurate line editing width accounting

Data/behavior contracts:
- Prompt string is decoded first, then expanded (parameter expansion, command substitution, arithmetic expansion) subject to `promptvars`.
- `\w` uses `PWD` and is affected by `PROMPT_DIRTRIM`.
- Distinction between command number and history number is called out.

### 2) Restricted shell policy surface (`6.10`)
Restricted mode trigger conditions:
- Shell invoked as `rbash`, or invocation option for restricted mode.

Restricted operations listed here include prohibitions on:
- `cd`
- Mutating/unsetting `SHELL`, `PATH`, `HISTFILE`, `ENV`, `BASH_ENV`
- Command names containing `/`
- Filenames containing `/` for `.`, `history`, and `hash -p`
- Output redirection operators (`>`, `>|`, `<>`, `>&`, `&>`, `>>`)
- `exec`
- Enabling/disabling builtins with `enable` options
- `command -p`
- Turning off restricted mode (`set +r`, `shopt -u restricted_shell`)

Security contract notes:
- Restrictions are enforced after startup files are read.
- Running a shell script command turns restrictions off in the spawned shell process.
- Documentation warns this is only one component of containment; stronger OS mechanisms (jails/zones/containers) are recommended.

### 3) POSIX mode behavior switches (`6.11.2`)
Activation API:
- `bash --posix`
- `set -o posix`
- Implicitly when invoked as `sh` (after startup behavior adjustments)

This chunk contains a long normative list of behavior changes in POSIX mode, including:
- Startup/env behavior (`POSIXLY_CORRECT`, `$ENV` startup path)
- Parsing/expansion changes (alias timing, reserved-word handling, `${...}` quoting requirements, redirection expansion constraints)
- Lookup precedence changes (special builtins before functions)
- Job-control/status message formatting changes
- History/prompt behavior differences
- Non-interactive shell stricter exit-on-error cases for expansion/assignment/special builtin failures
- `inherit_errexit`, `shift_verbose`, and `interactive_comments` effects when POSIX mode is enabled
- Builtin-specific behavior adjustments (`cd`, `echo` with `xpg_echo`, `fc`, `kill`, `printf`, `pwd`, `read`, `set` etc.)

Contract shape:
- This section acts as a compatibility matrix from default Bash semantics to POSIX-conforming semantics.

### 4) Compatibility mode toggles (`6.12`)
Configuration interfaces:
- `shopt` compatibility options
- `BASH_COMPAT` for version-targeted behavior

Visible options in this chunk:
- `compat31`, `compat40`, `compat41`, `compat42`, `compat43`, `compat44`, `compat50`, `compat51`, `compat52`

These options re-enable historical behaviors from earlier Bash versions (examples in text include regex quoting behavior, locale/ASCII comparison behavior, `time` parsing edge cases, parameter-expansion quoting/parsing differences).

### 5) Job control APIs (`7.1`, `7.2`, `7.3`)
Concept/data model:
- Foreground/background process groups, job IDs, notifications, suspension/continuation semantics.

Builtins visible in this chunk:
- `bg`, `fg`, `jobs`, `kill`, `wait`, `disown`, `suspend`

`jobs` option surface explicitly listed:
- `-l`, `-n`, `-p`, `-r`, `-s`

Variables/config exposed:
- `auto_resume` (job-control related variable behavior)

### 6) Readline and line-editing interfaces (`8.1`-`8.5`)
Subsystem boundaries:
- Readline provides command-line editing, movement, killing/yanking, history search, keyboard macros, vi/emacs mode behaviors.

Init file syntax/config (`8.3.1`):
- Key/value style `set` entries in inputrc-like files
- Key binding syntax and escape syntax (`\C-`, `\M-`, `\e`, `\xHH`, `\nnn`, etc.)

Visible variable names in this chunk include (sample):
- `keyseq-timeout`
- `mark-directories`
- `prefer-visible-bell`
- `print-completions-horizontally`
- plus many additional Readline knobs (e.g., completion/UI/search/mode indicators)

Conditional config constructs (`8.3.2`):
- `$if` with selectors: `mode`, `term`, `version`, `application`, `variable`
- `$else`, `$endif`, `$include`

Bindable command API (`8.4`):
- Extensive command namespace is documented (movement/history/editing/completion/macro/misc commands), e.g. `beginning-of-line`, `forward-word`, `reverse-search-history`, `kill-word`, `yank`, `possible-completions`, macro commands, etc.

### 7) Programmable completion (`8.6`, `8.7`, `8.8`)
Core builtins (index entries in this chunk):
- `compgen`
- `complete`
- `compopt`

`complete`/`compgen` option contracts visible in this chunk:
- `-o comp-option` with options: `bashdefault`, `default`, `dirnames`, `filenames`, `fullquote`, `noquote`, `nosort`, `nospace`, `plusdirs`
- `-A action` with action values including: `alias`, `arrayvar`, `binding`, `builtin`, `command`, `directory`, `disabled`, `enabled`, `export`, `file`, `function`, `group`, `helptopic`, `hostname`, `job`, `keyword`, `running`, `service`, `setopt`, `shopt`, `signal`, `stopped`, `user`, `variable`
- Additional generation hooks: `-C command`, `-F function`, `-G globpat`, `-P prefix`, `-S suffix`, `-W wordlist`, `-X filterpat`

Data exchange variables used by completion functions (described in chunk example):
- `COMP_WORDS`, `COMP_CWORD`, `COMPREPLY`, plus `IFS` handling behavior.

`compopt` contract:
- Modifies completion behavior for named compspecs or current completion context.
- Supports `-D`, `-E`, `-I` default/context-specific selection precedence.

### 8) History subsystem APIs (`9.1`, `9.2`, `9.3`, start of `9.3.1`)
History facility/config variables:
- `HISTSIZE`, `HISTFILE`, `HISTFILESIZE`, `HISTTIMEFORMAT`, `HISTCONTROL`, `HISTIGNORE`
- Shell options referenced for history behavior include `histappend`, `cmdhist`, `lithist`.

Builtin APIs:
- `fc [-e ename] [-lnr] [first] [last]`
- `fc -s [pat=rep] [command]`
- `history [n]`
- `history -d offset`
- `history -d start-end`
- `history [-anrw] [filename]`
- `history -ps arg`

`history` options visible:
- `-c`, `-d offset`, `-d start-end`, `-a`, `-n`, `-r`, `-w`, `-p`, `-s`

History expansion controls:
- Interactive default enabled; disable with `set +H`, enable with `set -H`
- Uses `histchars`-configured trigger characters
- Mentions `histverify` and `histreedit` interaction with Readline

Event designators (partial, because chunk truncates):
- `!`, `!n`, `!-n`, `!!`, `!string`

## Control Flow and Behavioral Semantics

### A) Prompt evaluation pipeline
- Prompt escapes are decoded first, then standard shell expansions may run on the resulting string.
- `promptvars` controls whether parameter expansion is performed on prompt values.

### B) Mode-dependent execution paths
- Restricted shell, POSIX mode, and compatibility mode each create distinct branch behavior for parsing, lookup precedence, error handling, and builtin semantics.
- POSIX mode contains many non-interactive exit-trigger branches that differ from default Bash behavior.

### C) Interactive event loop hooks
- Readline, completion functions, `PROMPT_COMMAND` (referenced from prompt behavior), and history expansion all execute in the command-reading path, not just command execution path.
- Completion functions execute with structured context variables and return results through `COMPREPLY`.

### D) Job lifecycle control flow
- Process groups/jobs transition among running/stopped/background states and are manipulated by job builtins.
- Notification timing and status strings vary by mode (especially POSIX mode rules).

### E) History lifecycle
- Load on startup from history file.
- In-memory mutation per command acceptance.
- Save/append/truncate behavior on exit and via `history` options.
- Expansion occurs before normal parsing of the resulting command line text.

## Dependencies and External Interfaces
- Readline library and inputrc-style configuration files for editing/keymaps.
- Shell environment variables for behavior toggles (`HIST*`, `BASH_COMPAT`, `POSIXLY_CORRECT`, etc.).
- Filesystem interactions for history files and included Readline config files.
- Locale/C library dependencies implied by formatting/comparison behavior (e.g., `strftime` in prompt and history timestamp formatting).
- OS signal/process model dependency for job control (`kill`, suspended jobs, process groups).

## Risks / Footguns in This Chunk
- Prompt strings can run expansions/command substitutions; unsafe prompt content can execute code at prompt time.
- Restricted shell is not a full sandbox; docs explicitly note bypass risk and recommend stronger containment.
- POSIX mode changes many edge-case semantics; scripts relying on default Bash behavior may silently change behavior under `--posix` or `sh` invocation.
- Compatibility toggles (`compat*`, `BASH_COMPAT`) can create version-fragmented behavior across environments.
- Readline/inputrc and programmable completion run arbitrary shell code during typing/completion events (`-C`, `-F` hooks), increasing attack surface from untrusted configs.
- History expansion (`!`) can cause unintended command substitution if users/scripts do not account for quoting and expansion timing.
- `history -w/-a/-n/-r` and truncation policies can cause data loss/duplication if `HISTFILE*` and `histappend` are misconfigured.

## Unresolved Cross-Chunk References
- This chunk starts after earlier context and includes many links to prior sections (definitions, shell options, variable catalog details) that are not fully in-range.
- `9.3.1 Event Designators` is truncated at the end of this chunk (stops during `!string` description).
  - Continuations needed from next chunk include remaining event designators plus `Word Designators` and `Modifiers` subsections.
- Many behavior references point to sections outside this byte range (shell expansions/options/subsection internals), requiring cross-chunk reconciliation.

## Constraints Compliance
- No web browsing used.
- Analysis restricted to byte range `524288-786432` from `sources/base-system/bash/doc/bashref.html`.
- Only chunk-report output file for this chunk was created/modified.
- No merged per-file report was produced.

### Chunk 4: `chunk-43a32db8ca18-00004-of-00004`

# Chunk Research: `sources/base-system/bash/doc/bashref.html` (bytes `786432-1040870`)

## Scope
- Analyzed only byte range `786432-1040870` from `sources/base-system/bash/doc/bashref.html`.
- This chunk contains:
1. Tail of history expansion docs (`9.3.1` end), plus `9.3.2 Word Designators` and `9.3.3 Modifiers`.
2. `10 Installing Bash` with sections `10.1` through `10.8`.
3. Appendices: `A Reporting Bugs`, `B Major Differences From The Bourne Shell`, `C GNU Free Documentation License`, `D Indexes`.

## Visible APIs / Config / Data

### 1) History expansion grammar-like interfaces (user-facing shell syntax)
- Event designator fragments in this chunk:
  - `!?string[?]`: most recent prior command containing `string`.
  - `^string1^string2^`: quick substitution for last command (`!!:s^string1^string2^`).
  - `!#`: current command line typed so far.
- Word designators (selectors after `:`):
  - `0`, `n`, `^`, `$`, `%`, `x-y`, `*`, `x*`, `x-`.
  - Default event when only word designator is supplied: previous command (`!!`).
- History modifiers (post-word-selection transformations):
  - Path-ish transforms: `h`, `t`, `r`, `e`.
  - Execution/quoting behavior: `p`, `q`, `x`.
  - Substitution operators: `s/old/new/`, `&`, global flags `g`/`a`, per-word flag `G`.

Implication: this is a compact formal mini-language: `event[:word][:modifier[:modifier...]]`.

### 2) Build/install command interfaces
- Primary commands:
  - `./configure`
  - `make`
  - `make tests`
  - `make install`
  - `make clean`
  - `make distclean`
- Out-of-tree build flow examples:
  - `bash /path/to/source/configure`
  - `--srcdir=PATH`
- Multi-arch helper script:
  - `support/mkclone -s SOURCE_DIR BUILD_DIR`

### 3) Configure-time controls (explicit options)
- Installation and target options:
  - `--prefix=PATH`
  - `--exec-prefix=PATH`
  - `--host=TYPE`
- Operation controls:
  - `--cache-file=file`
  - `--help`
  - `--quiet` / `--silent` / `-q`
  - `--srcdir=dir`
  - `--version`

### 4) Build/install variables and environment controls
- Compiler/link flags and toolchain overrides:
  - `CC`, `CFLAGS`, `CPPFLAGS`, `LDFLAGS`, `LIBS`
- Staging/packaging and install path controls:
  - `prefix`, `exec_prefix`, `DESTDIR`
- Configure defaults-sharing:
  - `CONFIG_SITE` env var
  - site scripts: `PREFIX/share/config.site`, `PREFIX/etc/config.site`
- Build topology dependency variable:
  - `VPATH` (requires supporting `make` implementation)

### 5) Optional feature toggles (compile-time feature surface)
#### `--with-*` package/library selectors
- `--with-afs`
- `--with-bash-malloc`
- `--with-gnu-malloc` (synonym)
- `--with-curses`
- `--with-installed-readline[=PREFIX]`
- `--with-libintl-prefix[=PREFIX]`
- `--with-libiconv-prefix[=PREFIX]`
- `--without-PACKAGE` (generic disable)

#### `--enable-*` / `--disable-*` feature selectors
- Baseline/shape:
  - `--enable-minimal-config`
  - `--enable-largefile`
  - `--enable-static-link`
  - `--enable-profiling`
  - `--enable-separate-helpfiles`
  - `--enable-single-help-strings`
- Shell language/runtime features:
  - `--enable-alias`
  - `--enable-array-variables`
  - `--enable-alt-array-implementation`
  - `--enable-arith-for-command`
  - `--enable-brace-expansion`
  - `--enable-casemod-attributes`
  - `--enable-casemod-expansion`
  - `--enable-cond-command`
  - `--enable-cond-regexp`
  - `--enable-coprocesses`
  - `--enable-dparen-arithmetic`
  - `--enable-extended-glob`
  - `--enable-extended-glob-default`
  - `--enable-function-import`
  - `--enable-glob-asciiranges-default`
  - `--enable-help-builtin`
  - `--enable-history`
  - `--enable-job-control`
  - `--enable-multibyte`
  - `--enable-net-redirections`
  - `--enable-process-substitution`
  - `--enable-progcomp`
  - `--enable-prompt-string-decoding`
  - `--enable-readline`
  - `--enable-restricted`
  - `--enable-select`
  - `--enable-strict-posix-default`
  - `--enable-translatable-strings`
  - `--enable-bang-history`
  - `--enable-command-timing`
  - `--enable-directory-stack`
  - `--enable-direxpand-default`
  - `--enable-disabled-builtins`
  - `--enable-bash-source-fullpath-default`
  - `--enable-dev-fd-stat-broken`
  - `--enable-debugger`
  - `--enable-usg-echo-default` (synonym of `--enable-xpg-echo-default`)
  - `--enable-xpg-echo-default`

### 6) Data/config artifacts generated by `configure`
- Generated files/directories documented in this chunk:
  - Per-directory `Makefile`s.
  - `config.h`
  - `config.status`
  - `config.cache`
  - `config.log`
- Mentioned source/config/meta files:
  - `configure.ac`
  - `support/config.sub`
  - `NOTES`

### 7) Non-code/documentation data in this chunk
- Appendix A: bug-reporting metadata requirements:
  - Bash version, hardware/OS, compiler, behavior description, reproduction script.
- Appendix B: compatibility/feature-difference catalog versus historical Bourne shell.
- Appendix C: full GFDL v1.3 legal text.
- Appendix D: index tables (builtin commands, reserved words, parameters/variables, functions, concepts).

## Control Flow / Process Logic

### A) History expansion processing pipeline (documented behavior)
1. Resolve event designator (e.g., `!!`, `!?...`, quick substitution context).
2. Optionally resolve word designator(s) from that event.
3. Apply modifier sequence left-to-right (substitution, quoting, path transforms, print-only).
4. Result inserted into current command line; optionally printed only with `:p`.

### B) Build/install lifecycle control flow
1. Run `configure` to probe host/system and generate build metadata.
2. Run `make` to compile and produce `bash` plus `bashbug`.
3. Optionally run `make tests`.
4. Run `make install` (optionally privileged).
5. Optional cleanup branches:
  - `make clean` for binaries/objects.
  - `make distclean` to remove configure-generated files.

### C) Multi-arch build branching logic
- Preferred branch: VPATH-capable `make` + separate build directories.
- Fallback branch: single-source-tree builds one arch at a time + `make distclean` between targets.
- Symlink-tree branch: `support/mkclone` if symlinks available (requires existing Bash binary).

### D) Configure defaults and overrides precedence (as documented)
- Explicit command-line options and variable assignments influence install/build behavior.
- Site defaults can be injected globally via `config.site` and/or `CONFIG_SITE`.
- `DESTDIR` acts as temporary install root overlay for staging without mutating target system paths.

## Dependencies

### Runtime/build tool dependencies
- POSIX/Bourne-compatible shell to run `configure`.
- `make` (GNU make or VPATH-capable make for multi-arch out-of-tree workflows).
- C compiler/toolchain (GCC preferred if available).
- Optional profiling toolchain via `gprof` when using `--enable-profiling`.

### Optional library/environment dependencies
- Readline (`--with-installed-readline`, or bundled lib/readline).
- curses/termcap behavior (`--with-curses`).
- i18n libraries (`libintl`, `libiconv` via prefix options; chunk notes libiconv not bundled).
- AFS support for `--with-afs`.

### Cross-feature dependencies called out in text
- `--enable-progcomp` is ineffective without Readline enabled.
- `--enable-process-substitution`, `--enable-job-control`, `--enable-multibyte`, `--enable-largefile` depend on OS support.
- `--enable-static-link` note is GCC-conditional in docs.
- `support/mkclone` requires Bash to already exist for initial architecture.

## Risks / Footguns / Behavioral Impact

### Build/release risks
- Misuse of `DESTDIR`/`prefix`/`exec_prefix` can install into unexpected paths.
- Reusing stale `config.cache` may produce incorrect feature detection; docs explicitly allow remove/edit.
- Non-VPATH `make` can break multi-arch strategy unless one-at-a-time + `distclean` is followed.

### Compatibility and behavior-change risks from compile-time flags
- `--enable-function-import` (enabled by default per text) broadens environment-driven behavior surface.
- `--enable-xpg-echo-default` changes default `echo` semantics and can break script assumptions.
- `--enable-strict-posix-default` shifts default shell behavior toward POSIX mode; may alter existing scripts.
- `--enable-alt-array-implementation` trades memory for speed; can materially increase memory usage for sparse arrays.
- `--enable-minimal-config` intentionally removes features and may break scripts expecting modern Bash capabilities.
- `--enable-dev-fd-stat-broken` activates workaround for `/dev/fd/N` stat inconsistencies and can affect conditionals.
- `--enable-static-link` can complicate portability/update/security patch flow (larger, less dynamic linkage).

### Operational/reporting risks
- Appendix A bug reporting references FTP/HTTP locations and expects “latest version” verification; this is procedural, not enforced by code here.
- Appended legal/index sections are mostly non-executable documentation content but can dominate chunk size and obscure technical controls if not filtered.

## Unresolved Cross-Chunk References
- Start of this chunk begins mid-history subsection; full context for all event designators resides in previous chunk(s).
- Many option descriptions reference earlier sections not contained fully in this range, including:
  - `The Shopt Builtin`
  - `Pattern Matching`
  - `Conditional Constructs`
  - `Pipelines`
  - `Process Substitution`
  - `Bash Builtin Commands`
  - `Bash History Facilities`
  - `Bash and POSIX`
  - `Locale-Specific Translation`
  - `The Restricted Shell`
- Appendix B claims “differences explained in greater depth in previous sections”; details are distributed across earlier chunks.
- Index entries in Appendix D are pointers only; they require prior chunk coverage for semantic completion.

## Notes for Merge Stage
- This is the terminal chunk (`00004-of-00004`) and includes document tail (`</body></html>`).
- Contains both high-value build/config interfaces and large low-signal license/index bodies; merger should preserve option inventories but aggressively de-duplicate legal/index boilerplate.
