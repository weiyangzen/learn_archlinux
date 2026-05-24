# Research: sources/base-system/bash/doc/bashref.info

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bash/doc/bashref.info`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.info/chunk-0683d360b313-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.info/chunk-0683d360b313-00002-of-00003_research.md` |
| 3 | 524288-640289 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.info/chunk-0683d360b313-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0683d360b313-00001-of-00003`

# Chunk Research Report

- Worker slot: 4
- Chunk id: `chunk-0683d360b313-00001-of-00003`
- Source: `sources/base-system/bash/doc/bashref.info`
- Byte range analyzed: `0-262144`
- Scope note: this chunk begins at file start and ends mid-entry in `Node: Bash Variables` (truncated at the `COLUMNS` variable description).

## 1) Chunk Coverage Map (Info nodes seen)

This chunk contains complete or near-complete coverage of the following top-level manual regions:

- Front matter, `Top`, `Introduction`, `Definitions`
- `Basic Shell Features`
  - `Shell Syntax` (`Shell Operation`, `Quoting`, `Comments`)
  - `Shell Commands` (`Reserved Words`, `Simple Commands`, `Pipelines`, `Lists`, `Compound Commands`, `Coprocesses`, `GNU Parallel`)
  - `Shell Functions`
  - `Shell Parameters` (`Positional Parameters`, `Special Parameters`)
  - `Shell Expansions` (brace/tilde/parameter/cmd/arithmetic/process substitution/word splitting/filename expansion/pattern matching/quote removal)
  - `Redirections`
  - `Executing Commands` (search/environment/exit status/signals)
  - `Shell Scripts`
- `Shell Builtin Commands`
  - `Bourne Shell Builtins`
  - `Bash Builtins`
  - `Modifying Shell Behavior` (`set`, `shopt`)
  - `Special Builtins`
- `Shell Variables`
  - `Bourne Shell Variables`
  - beginning of `Bash Variables` (partial list in this chunk)

## 2) Visible APIs / Interfaces

The source is documentation, but it specifies concrete externally-visible Bash interfaces (language syntax + builtins + options + variables). Treat these as the effective API surface.

### 2.1 Language and syntax API

- Reserved words include: `if then elif else fi for in until while do done case esac coproc select function { } [[ ]] ! time`.
- Command forms:
  - Simple commands
  - Pipelines: `[time [-p]] [!] cmd1 [| |& cmd2 ...]`
  - Lists: `;`, `&`, `&&`, `||`
  - Compound commands: loops, conditionals, grouping (`( list )`, `{ list; }`), `coproc`
- Conditional constructs:
  - `[[ ... ]]` pattern and regex matching (`==`, `!=`, `=~`)
  - `(( ... ))` arithmetic command
  - `case ... in ... ;; ;& ;;&`
- Function definitions:
  - `name () compound-command`
  - `function name [()] compound-command`

### 2.2 Expansion pipeline API

Documented expansion order and semantics:

1. Brace expansion
2. Tilde expansion
3. Parameter/variable expansion, arithmetic expansion, command substitution (left-to-right)
4. Word splitting
5. Filename expansion
6. Quote removal

Additional supported expansion at same phase as parameter/command/arithmetic: process substitution (`<(list)`, `>(list)`) where OS support exists.

Parameter expansion operators covered in this chunk include:

- Default/assign/error/alternate: `${p-word}`, `${p:-word}`, `${p=word}`, `${p:=word}`, `${p?word}`, `${p:?word}`, `${p+word}`, `${p:+word}`
- Substrings: `${p:offset[:length]}` with negative-offset behavior
- Indirection: `${!name}`
- Name/key listings: `${!prefix*}`, `${!name[@]}`
- Length: `${#p}`
- Prefix/suffix trim: `${p#word}`, `${p##word}`, `${p%word}`, `${p%%word}`
- Substitution: `${p/pat/repl}`, `${p//pat/repl}`, anchored variants
- Case conversion: `${p^pat}`, `${p^^pat}`, `${p,pat}`, `${p,,pat}`
- Transform operators: `${p@U}`, `${p@u}`, `${p@L}`, `${p@Q}`, `${p@E}`, `${p@P}`, `${p@A}`, `${p@K}`, `${p@a}`, `${p@k}`

### 2.3 Redirection API

Operators and semantics documented:

- Input/output: `<`, `>`, `>|`, `>>`, `<>`
- Combined stdout/stderr: `&>`, `>&`, `&>>`
- Here docs/strings: `<<`, `<<-`, `<<<`
- FD duplication/move: `<&`, `>&`, `<&digit-`, `>&digit-`
- Named FD allocation via `{varname}` prefix
- Special path handling: `/dev/fd/N`, `/dev/stdin`, `/dev/stdout`, `/dev/stderr`, `/dev/tcp/HOST/PORT`, `/dev/udp/HOST/PORT`

### 2.4 Builtin command API surface in chunk

- Bourne family builtins documented here include at least:
  - `:`, `.`, `break`, `cd`, `continue`, `eval`, `exec`, `exit`, `export`, `false`, `getopts`, `hash`, `pwd`, `readonly`, `return`, `shift`, `test`/`[`, `times`, `trap`, `true`, `umask`, `unset`
- Bash-specific/extended builtins covered in chunk include at least:
  - `alias`, `bind`, `builtin`, `caller`, `command`, `declare`/`typeset`, `echo`, `enable`, `help`, `let`, `local`, `logout`, `mapfile`/`readarray`, `printf`, `read`, `source`, `type`, `ulimit`, `unalias`
- Behavior toggles:
  - `set` short flags and `set -o` option names
  - `shopt` options list (large subset in this chunk)

### 2.5 Variable/configuration API (visible in this chunk)

- Bourne-style vars documented: `CDPATH`, `HOME`, `IFS`, `MAIL`, `MAILPATH`, `OPTARG`, `OPTIND`, `PATH`, `PS1`, `PS2`
- Bash vars documented (partial list due chunk boundary): `_`, `BASH`, `BASHOPTS`, `BASHPID`, `BASH_ALIASES`, `BASH_ARGC`, `BASH_ARGV`, `BASH_ARGV0`, `BASH_CMDS`, `BASH_COMMAND`, `BASH_COMPAT`, `BASH_ENV`, `BASH_EXECUTION_STRING`, `BASH_LINENO`, `BASH_LOADABLES_PATH`, `BASH_MONOSECONDS`, `BASH_REMATCH`, `BASH_SOURCE`, `BASH_SUBSHELL`, `BASH_TRAPSIG`, `BASH_VERSINFO`, `BASH_VERSION`, `BASH_XTRACEFD`, `CHILD_MAX`, and start of `COLUMNS`.

## 3) Control Flow and Execution Semantics

### 3.1 Shell operation flow (core)

The chunk explicitly describes the processing pipeline:

1. Read input (file, `-c` string, or terminal)
2. Lex into words/operators (with quoting and alias expansion)
3. Parse into simple/compound commands
4. Apply expansions
5. Apply redirections and remove redirection syntax from argv
6. Execute command
7. Optionally wait and collect exit status

### 3.2 Simple command expansion/control order

For simple commands:

1. Save assignment words and redirections
2. Expand non-assignment/non-redirection words and determine command name
3. Perform redirections
4. Expand assignment RHS and apply assignment

Special case behavior:

- If no command name remains, assignments affect current shell; redirections run but do not persist to shell env.
- Assignment errors (e.g., readonly target) force non-zero exit.

### 3.3 Process model and environment propagation

- External commands run in separate execution environments.
- Subshell contexts include command substitution, `( ... )`, async jobs, and pipeline elements (except possible `lastpipe` optimization).
- Function calls run in current shell process, with dynamic scoping and temporarily replaced positional parameters.
- Traps/options inheritance behavior is nuanced (`functrace`, `errtrace`, `inherit_errexit`, POSIX mode distinctions).

### 3.4 Exit/signals model

- Success convention: `0` success, non-zero failure.
- Special exit codes: `127` command not found, `126` found but not executable, `128+N` for fatal signal `N`.
- Detailed `SIGINT` behavior differs with/without job control and interactivity.
- SIGHUP forwarding and `huponexit` behavior documented.

## 4) Dependencies and External Couplings

### 4.1 Standards / runtime dependencies

- POSIX shell semantics and special builtins
- C/POSIX interfaces referenced semantically:
  - `waitpid` for status model
  - `regcomp`/`regexec` for `[[ ... =~ ... ]]`
  - `strftime` for `printf %(...)T`
  - `isspace()` and locale classes for whitespace handling

### 4.2 OS feature dependencies

- Process substitution requires FIFOs or `/dev/fd`
- Redirection special files depend on OS-provided `/dev/*` behavior (or Bash emulation)
- Shebang processing behavior varies by OS and interpreter-line limits
- `ulimit` resources and units are platform-dependent

### 4.3 Library/tool dependencies

- Readline integration via `bind` and `read -e/-E`
- Optional dynamic loadable builtins via `enable -f` and shared objects (`BASH_LOADABLES_PATH`)
- GNU Parallel is explicitly external to Bash core

## 5) Risks / Footguns Identified in Chunk

- Quoting and regex interactions in `[[ ... =~ ... ]]` are error-prone; quoted patterns change semantics to literal matching.
- `set -e` behavior has many exceptions (lists/pipelines/conditionals/subshell contexts), leading to surprising non-exits or exits.
- Redirection order is significant (`2>&1 >file` vs `>file 2>&1`).
- `BASH_XTRACEFD` can accidentally close stderr if set to `2` then unset.
- Function dynamic scoping and `unset` across scopes can produce hidden state coupling.
- `GLOBIGNORE` implicitly enabling `dotglob` changes match set in non-obvious ways.
- Extended glob (`extglob`) affects parsing and must be enabled before parsing affected constructs.
- Non-portability risks:
  - Bash-only constructs (`[[`, `coproc`, `${var@Q}`, arrays, process substitution)
  - OS-dependent shebang parsing limits and `/dev/tcp` support
- Using FDs `>9` may conflict with shell internals.

## 6) Data / State Surfaces

Key mutable state surfaces described in this chunk:

- Shell option state (`set` + `shopt`)
- Trap table (`trap`, inherited/reset rules)
- Hash table of commands (`hash`, `BASH_CMDS` mirror)
- Alias table (`alias`, `BASH_ALIASES` mirror)
- Function table (`declare -f/-F`, export/unset function definitions)
- Execution environment layers:
  - current shell variables/functions/options
  - per-command exported environment
  - subshell copies with selected resets

## 7) Unresolved / Cross-Chunk References

This chunk contains many forward references (`*note ...::`) to sections not fully present here or only partially represented at boundary. These should be resolved by later chunks before generating merged per-file research.

High-impact unresolved references include:

- `Arrays` (required for full correctness of many parameter expansion and variable semantics)
- `Shell Arithmetic` (referenced by `(( ))`, `$(( ))`, integer attributes)
- `Bash Conditional Expressions` (full `test`/`[[` primaries)
- `Job Control`, `Job Control Builtins`, `Job Control Variables`
- `Command Line Editing`, `Readline Init File`, programmable completion chapters
- `Aliases`, `Directory Stack`, `Bash History Facilities`, `History Interaction`
- `Invoking Bash`, `Bash Startup Files`, `Bash POSIX Mode`, `Restricted Shell`
- `Shell Compatibility Mode` (for `compatXX`, `BASH_COMPAT`)
- Remaining `Shell Variables` entries past `COLUMNS` (chunk truncates mid-entry)
- Entire `Bash Features` chapter and subsequent manual chapters

## 8) Chunk Boundary Observations

- This chunk starts at byte 0 and includes full header metadata (Bash 5.3, manual updated 18 May 2025).
- The chunk ends mid-paragraph in `Node: Bash Variables`, on the `COLUMNS` description (`"Autom..."`), so variable catalog is incomplete in this slice.
- No code modifications or inferred implementation internals were used; findings are limited to visible text in this byte range.

### Chunk 2: `chunk-0683d360b313-00002-of-00003`

# Chunk Research Report

- Worker slot: 36
- Chunk id: `chunk-0683d360b313-00002-of-00003`
- Source: `sources/base-system/bash/doc/bashref.info`
- Byte range analyzed: `262144-524288`
- Scope note: this chunk starts mid-entry in `Node: Bash Variables` and ends mid-entry in `Node: Optional Features` (Installing Bash).

## 1) Chunk Coverage Map (Info nodes seen)

This chunk includes the tail of `Shell Variables`, then full major sections spanning Bash features, job control, readline/completion/history, and start of installation docs.

- Tail of `Shell Variables` (`Bash Variables` continuation)
- `Bash Features`
  - `Invoking Bash`
  - `Bash Startup Files`
  - `Interactive Shells` (`What is`, `Is this shell interactive?`, `Interactive Shell Behavior`)
  - `Bash Conditional Expressions`
  - `Shell Arithmetic`
  - `Aliases`
  - `Arrays`
  - `The Directory Stack` + `Directory Stack Builtins`
  - `Controlling the Prompt`
  - `The Restricted Shell`
  - `Bash POSIX Mode` (large behavior delta list)
  - `Shell Compatibility Mode`
- `Job Control`
  - `Job Control Basics`
  - `Job Control Builtins`
  - `Job Control Variables`
- `Command Line Editing`
  - Intro + interaction basics
  - `Readline Init File` (+ syntax, conditional constructs, sample)
  - `Bindable Readline Commands`
  - `Readline vi Mode`
  - `Programmable Completion`
  - `Programmable Completion Builtins`
  - `A Programmable Completion Example`
- `Using History Interactively`
  - `Bash History Facilities`
  - `Bash History Builtins`
  - `History Interaction` + `Event Designators` + `Word Designators` + `Modifiers`
- `Installing Bash` (partial)
  - `Basic Installation`
  - `Compilers and Options`
  - `Compiling For Multiple Architectures`
  - `Installation Names`
  - `Specifying the System Type`
  - `Sharing Defaults`
  - `Operation Controls`
  - start of `Optional Features` (truncated)

## 2) Visible APIs / Config / Data Surfaces

This source is documentation text, but it defines Bash’s user-visible operational API.

### 2.1 Shell variables and runtime knobs (visible in this chunk)

- Completion/runtime variables: `COMP_CWORD`, `COMP_KEY`, `COMP_LINE`, `COMP_POINT`, `COMP_TYPE`, `COMP_WORDBREAKS`, `COMP_WORDS`, `COMPREPLY`
- Process/navigation/runtime: `COPROC`, `DIRSTACK`, `OLDPWD`, `PWD`, `PIPESTATUS`, `SHLVL`, `UID`, `EUID`, `PPID`
- Time/random: `EPOCHREALTIME`, `EPOCHSECONDS`, `SECONDS`, `RANDOM`, `SRANDOM`, `TIMEFORMAT`
- History/mail/interaction: `HIST*` family, `histchars`, `MAILCHECK`, `TMOUT`, `IGNOREEOF`
- Locale/env and startup behavior: `LANG`, `LC_*`, `ENV`, `BASH_ENV`, `POSIXLY_CORRECT`, `SHELLOPTS`
- Prompt/readline glue: `PROMPT_COMMAND` (string or array), `PROMPT_DIRTRIM`, `PS0`, `PS3`, `PS4`, `READLINE_LINE`, `READLINE_POINT`, `READLINE_MARK`, `READLINE_ARGUMENT`
- Path/lookup filtering: `EXECIGNORE`, `GLOBIGNORE`, `GLOBSORT`, `FIGNORE`, `HOSTFILE`, `INPUTRC`, `TMPDIR`

### 2.2 Bash invocation API (`bash ...`)

- Command forms:
  - `bash [long-opt] [short-opts] [arg ...]`
  - `bash ... -c STRING [arg ...]`
  - `bash ... -s [arg ...]`
- Long options documented: `--debugger`, `--dump-po-strings`, `--dump-strings`, `--help`, `--init-file/--rcfile`, `--login`, `--noediting`, `--noprofile`, `--norc`, `--posix`, `--restricted`, `--verbose`, `--version`
- Extra single-char invocation options beyond `set`: `-c`, `-i`, `-l`, `-r`, `-s`, `-D`, and `[-+]O [shopt_option]`
- Script loading behavior includes current-directory open attempt then `PATH` search if needed.

### 2.3 Startup file policy API

Decision matrix by invocation mode:

- Interactive login / `--login`: `/etc/profile` then first readable of `~/.bash_profile`, `~/.bash_login`, `~/.profile`; logout runs `~/.bash_logout`
- Interactive non-login: `~/.bashrc` (or `--rcfile FILE`)
- Non-interactive: source path in `BASH_ENV` (without using `PATH` search)
- Invoked as `sh`: use `sh`-style startup (`/etc/profile`, `~/.profile`, `ENV`) and enter POSIX mode
- POSIX mode invocation: use `ENV`-driven startup only
- Remote shell daemon mode: non-interactive network-connected shell may source `~/.bashrc`
- EUID/UID mismatch without `-p`: disable startup inheritance paths and several env-derived behaviors

### 2.4 Bash language/operator APIs added or fully enumerated here

- `[[`/`test` file/string/integer primaries
- Arithmetic syntax/operators and precedence for `((...))`, `$((...))`, `declare -i`, arithmetic `for`
- Alias lifecycle (`alias`, `unalias`) and parse-time expansion model
- Array model:
  - Indexed (`declare -a`) and associative (`declare -A`)
  - Compound assignments
  - Negative indices for indexed arrays
  - Key/value expansion patterns `${name[@]}`, `${!name[@]}`
  - Unset semantics for indexed vs associative arrays
- Directory stack builtins and interfaces:
  - `dirs [-clpv] [+N|-N]`
  - `pushd [-n] [+N|-N|dir]`
  - `popd [-n] [+N|-N]`
- Prompt escape grammar (`\a`, `\d`, `\D{fmt}`, `\w`, `\W`, `\!`, `\#`, `\$`, `\[`, `\]`, etc.)

### 2.5 Mode/compatibility APIs

- Restricted shell trigger: `rbash` name or `-r`/`--restricted`
- POSIX mode trigger: `--posix` or `set -o posix` or `sh` invocation path
- Compatibility selection:
  - legacy `shopt compatNN` (older versions)
  - `BASH_COMPAT` (preferred and required in newer versions)
  - documented compat levels through `compat52`

### 2.6 Job-control APIs

- Jobspec grammar: `%n`, `%string`, `%?substring`, `%%`, `%+`, `%-`, `%`
- Builtins:
  - `bg`, `fg`, `jobs` (`-lnprs`, `-x`)
  - `kill` (`-s`, `-n`, `-l|-L`)
  - `wait` (`-f`, `-n`, `-p var`)
  - `disown` (`-a`, `-r`, `-h`)
  - `suspend` (`-f`)
- Data surface: `auto_resume` variable (`exact`, `substring`, prefix mode)

### 2.7 Readline/inputrc APIs

- Inputrc load chain: `INPUTRC` -> `~/.inputrc` -> `/etc/inputrc`
- Syntax:
  - `set variable value`
  - key bindings (`KEYNAME: FUNCTION`, `"KEYSEQ": FUNCTION/MACRO`)
  - conditional directives `$if/$else/$endif/$include`
- Large set of configurable Readline variables (e.g., completion display/color/case, keymaps, meta handling, prompt mode strings, bracketed paste, search behavior)
- Bindable command catalog (movement/history/text/kill/args/completion/macros/misc)

### 2.8 Programmable completion APIs

- Algorithm and sources:
  - compspec lookup by command, full-path fallback, `-D/-E/-I` fallbacks
  - actions (`-A`), glob (`-G`), wordlist (`-W`), function (`-F`), command (`-C`), filter (`-X`), prefix/suffix (`-P/-S`)
  - completion options (`-o ...`: `bashdefault`, `default`, `dirnames`, `filenames`, `fullquote`, `noquote`, `nosort`, `nospace`, `plusdirs`)
- Builtins:
  - `compgen`
  - `complete`
  - `compopt`
- Function protocol:
  - Inputs via `$1/$2/$3` and `COMP_*` vars
  - Outputs via `COMPREPLY`
  - Special retry mechanism via return code `124`

### 2.9 History interaction APIs

- Builtins:
  - `fc [-e ename] [-lnr] [first] [last]` and `fc -s`
  - `history` with `-c`, `-d`, `-a`, `-n`, `-r`, `-w`, `-p`, `-s`
- History expansion grammar:
  - Events: `!!`, `!n`, `!-n`, `!string`, `!?string?`, `!#`, quick substitution `^old^new^`
  - Word designators: `^`, `$`, `%`, ranges, `*`
  - Modifiers: `h`, `t`, `r`, `e`, `p`, `q`, `x`, `s/old/new/`, `&`, `g`, `a`, `G`

### 2.10 Build/install configuration APIs (partial)

- `configure` workflow and generated outputs: `Makefile`s, `config.h`, `config.status`, `config.cache`, `config.log`
- Build controls and env override (`CC`, `CFLAGS`, `CPPFLAGS`, `LDFLAGS`, `LIBS`)
- Install path controls: `--prefix`, `--exec-prefix`, `DESTDIR`, `make install prefix=...`
- Operation options: `--cache-file`, `--help`, `--quiet/--silent/-q`, `--srcdir`, `--version`
- Optional feature flags begin in this chunk (`--with-*` / `--enable-*`) but end truncated.

## 3) Control Flow and Behavioral Logic

### 3.1 Startup control flow

Documented branches are effectively a runtime decision tree keyed on:

- interactive vs non-interactive
- login vs non-login
- invocation name (`bash` vs `sh`)
- POSIX mode
- remote-shell detection
- effective-vs-real uid/gid mismatch

Each branch changes which files are sourced and which inherited environment settings are honored.

### 3.2 Interactive-shell behavior delta

When interactive, Bash changes defaults in many subsystems:

- job control enabled and terminal signals handled differently
- prompt command arrays executed pre-prompt
- readline enabled
- history and alias expansion defaults change
- non-fatal treatment of several classes of errors that may be fatal in non-interactive/posix contexts
- timeout (`TMOUT`) can terminate the shell at prompt-read boundary

### 3.3 Completion pipeline flow

From the programmable completion chapter, completion control flow is:

1. Resolve command context and compspec (`full path` -> `basename` -> `-D/-E/-I`)
2. Generate initial matches from actions/glob/wordlist
3. Invoke `-F` function then `-C` command
4. Apply `-X` filter
5. Apply `-P` prefix and `-S` suffix
6. If empty, fallback logic based on `-o` (`dirnames`, `plusdirs`, `bashdefault`, `default`)
7. Return final list to Readline

### 3.4 Job-control state flow

- Shell tracks pipelines as jobs with current/previous markers
- Foreground/background transitions driven by `fg/bg`, terminal signals, and suspend/resume
- Notification timing depends on `set -b`, interactivity, and POSIX mode nuances
- Exiting shell with running/stopped jobs involves warning + possible forced termination path

### 3.5 History expansion flow

- Expansion occurs after full line read, before word splitting
- Phase 1: event selection
- Phase 2: word selection
- Phase 3: optional modifier transforms
- Optional read-edit cycle changes via `histverify`/`histreedit`

## 4) Dependencies and External Couplings

- GNU Readline is a primary dependency for line editing and programmable completion behavior.
- Locale variables (`LC_*`, `LANG`) alter sorting, classification, and display behavior (including conditional/string comparisons and completion behavior).
- POSIX semantics are a major compatibility target; POSIX mode toggles many execution/parse/runtime details.
- OS/kernel facilities:
  - process groups, controlling terminal, job-control signals
  - signal delivery and wait behavior
  - filesystem metadata for tests/sorting
  - entropy providers (`/dev/urandom`, `arc4random`) for `SRANDOM`
- Startup and completion data depend on environment and local files (`/etc/profile`, `~/.bashrc`, `~/.inputrc`, `/etc/inputrc`, history files, host files).
- Build/install section depends on Autoconf/Make toolchain conventions and filesystem layout variables.

## 5) Risks and Footguns Observed

- Startup file ambiguity/security:
  - `BASH_ENV`/`ENV` can inject commands in non-interactive/`sh`/POSIX contexts.
  - remote-shell startup behavior may unexpectedly source user rc files.
- Restricted shell is not a complete sandbox:
  - docs explicitly note restrictions are lifted for spawned script shells and recommend external isolation mechanisms.
- Alias expansion timing is parse-time, not execution-time:
  - same-line/compound-command/function-definition behavior is non-obvious and often misread.
- POSIX mode behavior changes are extensive and include fatal-exit differences in non-interactive shells.
- History expansion is enabled by default interactively and can be surprising inside double quotes if not escaped.
- Prompt expansion can trigger side effects (parameter/command/arithmetic expansion), especially with `promptvars`.
- Completion functions run shell code with broad capability; mis-specified completions can execute expensive or unsafe operations.
- Array and `unset` semantics differ sharply between indexed and associative arrays, including special handling of `*`/`@`.

## 6) Unresolved Cross-Chunk References

### 6.1 Backward boundary (from chunk 1)

This chunk begins mid-description in `Bash Variables` (`LINES` entry tail and onward). Full early variable definitions and preceding `Shell Variables` context are partly in chunk 1.

### 6.2 Forward boundary (to chunk 3)

This chunk ends in `Installing Bash -> Optional Features` mid-entry (`--with-installed-readline` description truncates). Remaining installation options, later chapters (`Reporting Bugs`, appendix/index content, etc.) are unresolved and should be completed from chunk 3.

### 6.3 Internal cross-node unresolved references (within manual graph)

The text repeatedly references other nodes (`*note ...::`) outside this exact byte range (for example, `The Set Builtin`, `The Shopt Builtin`, `Signals`, `Filename Expansion`, `Shell Expansions`, `Bash Builtins`). These are partially satisfied by chunk 1 and/or chunk 3 and should be reconciled in the merged per-file report.

## 7) Chunk Boundary Observations

- Start boundary is not aligned to a node boundary; first visible text starts mid-word (`...atically set if the checkwinsize...`).
- End boundary cuts off `Node: Optional Features` before that option list completes.
- No attempt made here to generate merged per-file conclusions; this report is chunk-local by design.

### Chunk 3: `chunk-0683d360b313-00003-of-00003`

# Chunk Research Report

- Worker slot: 80
- Chunk id: `chunk-0683d360b313-00003-of-00003`
- Source: `sources/base-system/bash/doc/bashref.info`
- Byte range: `524288-640289`
- Scope note: this chunk begins mid-node (tail of `Optional Features`) and then contains complete nodes for `Reporting Bugs`, `Major Differences From The Bourne Shell`, `GNU Free Documentation License`, `Indexes`, plus the file `Tag Table`.

## 1) Visible APIs / Config / Data

### 1.1 Build-time configure surface (tail of `Optional Features`)
This range exposes a large compile-time feature matrix for Bash configuration.

- `--with-*` style options visible:
  - `--with-libintl-prefix[=PREFIX]`
  - `--with-libiconv-prefix[=PREFIX]`
  - (tail context indicates Readline prefix behavior and fallback to bundled `lib/readline`)
- Meta build/profile/install options:
  - `--enable-minimal-config`
  - `--enable-largefile`
  - `--enable-profiling` (gprof output)
  - `--enable-separate-helpfiles`
  - `--enable-static-link`
- Feature toggles visible in this chunk (selected full list):
  - parsing/execution/features: `--enable-alias`, `--enable-arith-for-command`, `--enable-array-variables`, `--enable-bang-history`, `--enable-brace-expansion`, `--enable-command-timing`, `--enable-cond-command`, `--enable-cond-regexp`, `--enable-coprocesses`, `--enable-dparen-arithmetic`, `--enable-extended-glob`, `--enable-function-import`, `--enable-history`, `--enable-job-control`, `--enable-multibyte`, `--enable-net-redirections`, `--enable-process-substitution`, `--enable-progcomp`, `--enable-readline`, `--enable-restricted`, `--enable-select`, `--enable-translatable-strings`.
  - default-behavior flags: `--enable-bash-source-fullpath-default`, `--enable-direxpand-default`, `--enable-extended-glob-default`, `--enable-glob-asciiranges-default`, `--enable-strict-posix-default`, `--enable-xpg-echo-default` (and synonym `--enable-usg-echo-default`).
  - implementation/storage flags: `--enable-alt-array-implementation`, `--enable-single-help-strings`, `--enable-help-builtin`, `--enable-disabled-builtins`, `--enable-dev-fd-stat-broken`.
- Static config mention:
  - `config-top.h` has non-`configure` `#define` settings with warning about side effects.

### 1.2 Bug reporting API/process
`Appendix A Reporting Bugs` provides the operational reporting interface:

- command entrypoint: `bashbug`
- project reporting form: Savannah project page
- mailboxes: `bug-bash@gnu.org`, `help-bash@gnu.org`
- required bug payload fields:
  - Bash version
  - hardware + OS
  - compiler used
  - behavior description
  - reproducer script/recipe

### 1.3 Behavioral API inventory (Bash vs Bourne shell)
`Appendix B` enumerates exposed language/runtime capabilities and compatibility differences; this is effectively a normative feature inventory.

Major surfaced API/semantics include:
- grammar/runtime constructs (`[[`, `(( ))`, arithmetic `for`, `select`, `coproc`, `time`, `!` pipeline negation)
- expansions (`$'...'`, `$"..."`, `${#var}`, substring expansion, replacement expansion, indirect expansion, `${var@X}`, process substitution, advanced globbing)
- redirection features (`<<<`, `<>`, `&>`, FD moving, `{var}<word`, `/dev/tcp` and `/dev/udp` handling)
- variable model differences (arrays, auto-export behavior, many Bash-specific vars)
- builtin surface differences (`help`, `mapfile`, enhanced `read`, `printf`, `enable`, `shopt`, enhanced `wait`, etc.)
- trap/pseudo-signal semantics (`DEBUG`, `ERR`, `RETURN`) and inheritance controls
- implementation-difference subsection (`B.1`) with SVR4.2 behavior contrasts (forking, quote handling, signals, option parsing, builtin-failure behavior, `lastpipe`).

### 1.4 License/legal data model
`Appendix C` is the GNU Free Documentation License v1.3 text.
- Defines terms and policy objects: Document, Modified Version, Secondary Section, Invariant Sections, Cover Texts, Transparent/Opaque copy, etc.
- Defines redistribution/modification constraints and conditions (Sections 2-11).

### 1.5 Index datasets and navigational metadata
`Appendix D` and subsequent nodes provide structured indexes:
- `Builtin Index` (builtin -> node/line)
- `Reserved Word Index`
- `Variable Index` (special parameters, shell variables, Readline init variables)
- `Function Index` (bindable Readline functions)
- `Concept Index`

The chunk ends with a `Tag Table` mapping `Node: <name><offset>` entries across the full `.info` file. This behaves like an internal symbol/offset table for node lookup.

## 2) Control Flow / Execution Logic (documented behavior)

Although this is documentation, it encodes important flow/control semantics:

- Configure-time control flow:
  - `--enable-minimal-config` processed first, then specific `--enable-FEATURE` can re-enable individual capabilities.
  - many options are default-on unless platform support is absent.
- Runtime shell control and evaluation model (from Appendix B):
  - pipeline status behavior via `!` and `set -o pipefail`
  - trap dispatch order and inheritance rules (`DEBUG`, `ERR`, `RETURN`)
  - optional behavior driven by `set`/`shopt` toggles (e.g., `extglob`, `lastpipe` interaction)
  - command lookup/execution differences across builtins/functions/path search.
- Document structural flow in this chunk:
  - install options tail -> bug reporting workflow -> compatibility matrix -> license terms -> indexes -> tag table.

## 3) Dependencies

Dependencies explicitly visible in this chunk:

- Build/link dependencies:
  - Readline (bundled or external)
  - `libintl` (optional external prefix)
  - `libiconv` (optional external prefix; not bundled)
- Toolchain/runtime:
  - `gcc` (static link note)
  - `gprof` (profiling build)
  - platform facilities for job control, multibyte, process substitution, large files
  - `/dev/fd` correctness assumptions (`stat` vs `fstat` workaround flag)
  - network redirection special paths (`/dev/tcp`, `/dev/udp`)
- Project/process dependencies:
  - Savannah bug tracker/forms and mailing lists.

## 4) Risks and Footguns

Observed risks from this chunk content:

- `--enable-function-import` broadens trust boundary to environment-provided functions; historically sensitive area.
- `--enable-net-redirections` permits shell-level outbound connections through redirection syntax, increasing exfiltration/SSRF-style misuse risk in scripts.
- `--enable-alt-array-implementation` trades memory for speed and may balloon memory usage for sparse arrays.
- `--enable-static-link` root-shell use case can complicate patch cadence and dependency updates.
- `--enable-strict-posix-default` and `--enable-xpg-echo-default` can cause script behavior regressions in ecosystems expecting GNU/Bash defaults.
- `--enable-disabled-builtins` can weaken assumptions made by hardening policies that rely on disabled builtins.
- `--enable-dev-fd-stat-broken` indicates platform inconsistency risk around file test semantics.
- Legal redistribution risk: GFDL obligations are substantial when modifying/redistributing documentation.

## 5) Unresolved Cross-Chunk References

This chunk contains numerous `*note ...::` references to nodes whose detailed definitions are in earlier byte ranges/chunks. Unresolved items for this chunk alone:

- Detailed semantics of referenced nodes such as:
  - `The Shopt Builtin`, `The Set Builtin`, `Bash Builtins`, `Redirections`, `Shell Parameter Expansion`, `Pattern Matching`, `Command Substitution`, `Bash Variables`, `Job Control Builtins`, `Conditional Constructs`, `Bash POSIX Mode`, etc.
- Start-of-chunk truncation:
  - chunk begins in the middle of the `Optional Features` node; preceding context for the Readline prefix discussion and earlier option descriptions is outside this range.
- Index targets:
  - Appendix D indexes reference line locations in nodes not included in this chunk.
- Tag table provides absolute node offsets for full-file traversal; validation of each mapping requires full file or other chunks.

## 6) Notable Structural Markers in This Range

- First complete node header in range: `File: bashref.info,  Node: Reporting Bugs`
- Subsequent node headers in-range:
  - `Major Differences From The Bourne Shell`
  - `GNU Free Documentation License`
  - `Indexes`
  - `Builtin Index`
  - `Reserved Word Index`
  - `Variable Index`
  - `Function Index`
  - `Concept Index`
- Terminal metadata block:
  - `Tag Table` ... `End Tag Table`
  - local variable footer (`coding: utf-8`)

## 7) Chunk Completeness Assessment

- This appears to be the terminal chunk (`00003-of-00003`) and includes end-of-file structural metadata.
- No merged per-file report generated here (per contract); only this chunk report has been written.
