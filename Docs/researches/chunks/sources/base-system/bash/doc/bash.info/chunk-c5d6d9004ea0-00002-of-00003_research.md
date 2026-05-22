# Chunk Research: `sources/base-system/bash/doc/bash.info` (chunk `chunk-c5d6d9004ea0-00002-of-00003`)

## Scope
- Source path: `sources/base-system/bash/doc/bash.info`
- Byte range analyzed: `262144-524288`
- Chunk length: `262,144` bytes
- Full file size: `639,890` bytes
- This report covers only this chunk and does not infer content outside this range.

## File Type and Role
- GNU Info manual content for Bash (documentation/specification, not executable source code).
- This chunk documents user-facing contracts for shell behavior, startup modes, job control, readline/editing, programmable completion, interactive history, and installation/build configuration.

## Coverage Map (Nodes Visible in This Chunk)
- Tail of `Shell Variables` node (starts mid-entry).
- `6 Bash Features` and subnodes:
  - `Invoking Bash`
  - `Bash Startup Files`
  - `Interactive Shells`
  - `Bash Conditional Expressions`
  - `Shell Arithmetic`
  - `Aliases`
  - `Arrays`
  - `The Directory Stack` + `Directory Stack Builtins`
  - `Controlling the Prompt`
  - `The Restricted Shell`
  - `Bash POSIX Mode` (including extensive behavior deltas)
  - `Shell Compatibility Mode`
- `7 Job Control`
  - Basics, builtins, variables
- `8 Command Line Editing`
  - Readline interaction, inputrc syntax, conditional constructs
  - Bindable command families
  - Vi mode
  - Programmable completion + builtins + example
- `9 Using History Interactively`
  - Facilities, builtins, expansion/event/word/modifier syntax
- `10 Installing Bash`
  - Basic install through `10.8 Optional Features` (node ends mid-option list)

## Visible APIs / Config / Data Contracts

### 1) Shell Variables (tail subset visible in this chunk)
The chunk begins mid-variable list and includes operational contracts for variables such as:
- Completion/runtime integration: `COMP_KEY`, `COMP_LINE`, `COMP_POINT`, `COMP_TYPE`, `COMP_WORDBREAKS`, `COMP_WORDS`, `COMPREPLY`.
- Execution/environment: `ENV`, `POSIXLY_CORRECT`, `SHELLOPTS`, `SHLVL`, `PPID`, `UID`, `EUID`.
- History controls: `histchars`, `HISTCONTROL`, `HISTFILE`, `HISTFILESIZE`, `HISTIGNORE`, `HISTSIZE`, `HISTTIMEFORMAT`, `HISTCMD`.
- Globbing/sorting/search: `EXECIGNORE`, `FIGNORE`, `GLOBIGNORE`, `GLOBSORT`.
- Readline bridge variables for `bind -x`: `READLINE_LINE`, `READLINE_POINT`, `READLINE_MARK`, `READLINE_ARGUMENT`.
- Prompt/timing/session behavior: `PROMPT_COMMAND` (array or scalar command execution), `PROMPT_DIRTRIM`, `PS0`, `PS3`, `PS4`, `TIMEFORMAT`, `TMOUT`, `SECONDS`, `RANDOM`, `SRANDOM`.
- Locale-dependent behavior: `LANG`, `LC_ALL`, `LC_COLLATE`, `LC_CTYPE`, `LC_MESSAGES`, `LC_NUMERIC`, `LC_TIME`.

Important data-contract details in this chunk:
- Many special variables lose special behavior if unset and later reset.
- `PROMPT_COMMAND` may be array-valued and runs before primary prompt display.
- `GLOBSORT` supports explicit sort keys (`name`, `numeric`, `size`, `mtime`, etc.) and optional reverse with `-`.

### 2) Invocation CLI Surface (`6.1 Invoking Bash`)
Documented invocation forms and options:
- Multi-form syntax including script mode, `-c STRING`, and `-s` stdin mode.
- Long options: `--debugger`, `--dump-po-strings`, `--dump-strings`, `--help`, `--init-file`, `--rcfile`, `--login`, `--noediting`, `--noprofile`, `--norc`, `--posix`, `--restricted`, `--verbose`, `--version`.
- Startup option bridge: `[-+]O [SHOPT_OPTION]`.
- Single-char invocation options emphasized here: `-c`, `-i`, `-l`, `-r`, `-s`, `-D`.
- End-of-options handling: `--` and `-` as option terminators.

### 3) Startup File State Machine (`6.2 Bash Startup Files`)
Mode-dependent startup contracts:
- Interactive login (or `--login`): `/etc/profile`, then first readable of `~/.bash_profile`, `~/.bash_login`, `~/.profile`; logout reads `~/.bash_logout`.
- Interactive non-login: `~/.bashrc` unless `--norc`; override with `--rcfile FILE`.
- Non-interactive: if `BASH_ENV` is set, expanded value is sourced (without `PATH` search).
- Invoked as `sh`: different startup behavior using `ENV`, then enters POSIX mode.
- POSIX mode startup: interactive shells expand/read `ENV` only.
- Remote daemon scenario (`rshd`/`sshd` non-interactive detection): attempts `~/.bashrc` under documented conditions.
- Setuid/setgid mismatch: restrictive startup behavior unless `-p` supplied.

### 4) Interactive Behavior Contract (`6.3`)
Explicit behavior deltas in interactive mode include:
- Default job control on.
- Prompt lifecycle: executes `PROMPT_COMMAND`, expands `PS1`/`PS2`, displays `PS0` pre-exec.
- Readline enabled by default.
- History enabled by default and persisted via `HISTFILE`.
- Signal behavior differences (`SIGTERM`, `SIGINT`, optional `huponexit`).
- Several failure classes do not force shell exit in interactive mode.
- `TMOUT` may auto-exit idle interactive shell.

### 5) Condition and Arithmetic Primitives (`6.4`, `6.5`)
- `[[` / `test` / `[` primaries for file/string/arithmetic checks.
- File-descriptor special paths (`/dev/fd/N`, `/dev/stdin`, `/dev/stdout`, `/dev/stderr`) recognized in conditionals.
- Locale-sensitive ordering for `[[ < > ]]`; `test` uses ASCII ordering note is explicitly called out.
- Arithmetic model:
  - C-like operators and precedence.
  - Fixed-width integer arithmetic.
  - No overflow checking; division by zero trapped.
  - Base syntax supports `base#number` for bases 2-64.

### 6) Aliases and Arrays (`6.6`, `6.7`)
Alias contract:
- Parse-time expansion, not execution-time.
- Not expanded non-interactively unless `expand_aliases` set.
- Same-line/compound command timing caveats are explicitly documented.

Array contract:
- Indexed and associative arrays; indexed are 0-based.
- Negative indices for indexed arrays are relative to max index + 1.
- Compound assignment semantics for both array types.
- `${NAME[@]}` vs `${NAME[*]}` behavior in and out of double quotes.
- `unset` semantics differ for associative vs indexed arrays (especially `[@]` / `[*]`).

### 7) Directory Stack and Builtins (`6.8`)
Documented builtin APIs:
- `dirs [-clpv] [+N|-N]`
- `popd [-n] [+N|-N]`
- `pushd [-n] [+N|-N|DIR]`
Includes success/failure rules and side effects (`dirs` output on success; `cd` coupling unless `-n`).

### 8) Prompt Formatting (`6.9`)
Escape grammar for `PS0/PS1/PS2/PS4` includes `\d`, `\D{format}`, `\h`, `\u`, `\w`, `\!`, `\#`, `\$`, `\[` and `\]`, etc.
- Prompt strings are decoded then expanded (parameter/command/arithmetic/quote removal) depending on `promptvars`.
- Non-printing sequence delimiters `\[` and `\]` are required for terminal control text.

### 9) Restricted Shell (`6.10`)
Restricted mode disallows operations including:
- `cd`, path/env mutation of key vars (`PATH`, `SHELL`, `BASH_ENV`, etc.), slash-containing command names, several redirection forms, `exec`, selected `enable` and `command` options, and disabling restricted mode.
- Restrictions apply after startup files are read.
- Docs explicitly warn restricted shell alone is insufficient as a security boundary.

### 10) POSIX Mode and Compatibility (`6.11`, `6.12`)
- POSIX mode toggles via `--posix`, `set -o posix`, invocation as `sh`, or `POSIXLY_CORRECT`.
- Large enumerated behavior delta list (75 items) covers parsing, aliasing, redirection, lookup order, builtin behavior, history defaults, exit-on-error semantics, and job notification semantics.
- Additional non-default POSIX notes still not fully aligned in specific areas (documented exceptions).
- Compatibility controls:
  - Historical `compatNN` shopt levels and later `BASH_COMPAT` variable.
  - Chunk includes behavior differences for levels including `compat31`, `compat40`, `compat41`, `compat42`, `compat50`, `compat51`, `compat52`.

### 11) Job Control (`7.x`)
APIs and contracts:
- Jobspec grammar (`%n`, `%+`, `%%`, `%-`, `%prefix`, `%?substr`).
- Builtins and signatures:
  - `bg`, `fg`, `jobs`, `kill`, `wait`, `disown`, `suspend`.
- `wait` options and semantics: `-n`, `-p VARNAME`, `-f`, 127 behavior for invalid/non-child sets.
- `auto_resume` variable contract (`exact`, `substring`, prefix behavior).

### 12) Readline and Inputrc (`8.x`)
Configuration surface:
- Inputrc resolution: `INPUTRC` -> `~/.inputrc` -> `/etc/inputrc`.
- `set VARIABLE VALUE` syntax for readline variables.
- `$if/$else/$endif/$include` conditional constructs (`mode`, `term`, `version`, `application`, `variable`).
- Key binding syntaxes:
  - `KEYNAME: FUNCTION-NAME or MACRO`
  - `"KEYSEQ": FUNCTION-NAME or MACRO`
- Escape sequences for key maps (`\C-`, `\M-`, `\e`, octal/hex escapes, etc.).

Bindable command families documented in detail:
- Movement, history navigation/search, text change, kill/yank, numeric args, completion, keyboard macros, miscellaneous.

### 13) Programmable Completion (`8.6`-`8.8`)
Control/data flow and APIs:
- Compspec resolution order includes command-specific, full-path/path-tail, `-D` default, alias fallback.
- Match sources in order: actions (`-A` etc), `-G` glob, `-W` wordlist expansion, `-F` function (`COMPREPLY`), `-C` command output, `-X` filter, then `-P`/`-S` prefix/suffix.
- Retry mechanism: completion function returning `124` can trigger compspec reload/restart.
- Builtins:
  - `compgen [-V VARNAME] [OPTION] [WORD]`
  - `complete ...` with `-o` completion behavior modifiers and action selectors
  - `compopt ...` to modify compspec options
- `complete` `-o` contracts include `bashdefault`, `default`, `dirnames`, `filenames`, `fullquote`, `noquote`, `nosort`, `nospace`, `plusdirs`.

### 14) Interactive History (`9.x`)
- History list lifecycle (`HISTSIZE`, `HISTFILE`, `HISTFILESIZE`, `histappend`, timestamp handling).
- Builtins:
  - `fc` for list/edit/re-exec with forms `fc [-e ENAME] [-lnr] [FIRST] [LAST]` and `fc -s ...`
  - `history` with options `-c`, `-d`, `-a`, `-n`, `-r`, `-w`, `-p`, `-s`
- Expansion grammar:
  - Event designators (`!!`, `!n`, `!-n`, `!?str?`, `!#`, quick substitution)
  - Word designators (`^`, `$`, `*`, ranges)
  - Modifiers (`h`, `t`, `r`, `e`, `p`, `q`, `x`, `s/old/new/`, `g`, `G`, `&`)

### 15) Build/Install Configuration (`10.1`-`10.8` partial)
Documented build pipeline:
- `./configure`, `make`, optional `make tests`, `make install`.
- Out-of-tree build pattern and `VPATH` requirement for multi-arch builds.
- Installation path controls: `--prefix`, `--exec-prefix`, `DESTDIR`, `prefix`/`exec_prefix` variables.
- Configure control options: `--cache-file`, `--help`, `--quiet/--silent/-q`, `--srcdir`, `--version`.
- Optional features section begins and includes `--with-afs`, `--with-bash-malloc`, `--with-curses`, `--with-gnu-malloc`, `--with-installed-readline[=PREFIX]` (last one cut off mid-description).

## Control Flow and Behavioral Semantics

### A) Startup and Mode Selection Flow
- Invocation flags and argv shape determine interactive/login/`sh`/POSIX behavior.
- Startup file loading is multi-branch and mode-dependent with explicit suppression flags (`--noprofile`, `--norc`, `--rcfile`).
- UID/GID mismatch path introduces hardening behavior (ignore inherited functions/options/vars unless `-p`).

### B) Interactive Loop Behavior
- Prompt lifecycle (`PROMPT_COMMAND` -> prompt expansion/display -> command read/execute).
- Signal handling and job notifications diverge between interactive and non-interactive contexts.

### C) Completion Engine Pipeline
- Deterministic staged generation/filtering pipeline for completions.
- External code execution hooks (`-F` functions and `-C` commands) are integral to completion generation.

### D) History Expansion Pipeline
- Happens immediately after full line read and before shell word parsing.
- Expansion is composed from event selection, word selection, then modifier transforms.

### E) Install/Configure Flow
- `configure` produces `Makefile`s, `config.h`, `config.status`, `config.cache`, `config.log`.
- Build/install path behavior changes based on make variables and configure flags.

## Dependencies and External Interfaces
- Readline library and terminfo/terminal capability behavior.
- POSIX shell standard conformance modes and compatibility semantics.
- OS interfaces mentioned or implied:
  - `isatty(3)`, `strftime(3)`, effective/real UID/GID behavior, process groups/signals.
  - Filesystem semantics for startup/history/inputrc paths and install roots.
- Build toolchain dependencies: `configure` (Autoconf), `make` (GNU make/VPATH for multi-arch workflow), optional external Readline.

## Risks / Footguns Highlighted by This Chunk
- Startup-script injection/misconfiguration risk via `BASH_ENV`/`ENV`, especially in non-interactive or POSIX contexts.
- Alias parsing surprises: expansion at read-time can break assumptions in same-line or function-local definitions.
- History expansion (`!`) can trigger unintended substitutions if quoting rules are misunderstood.
- Completion hooks (`complete -F/-C`) execute shell code or commands and can introduce arbitrary side effects.
- POSIX mode materially changes many parser/runtime behaviors; scripts can regress when mode toggles unexpectedly.
- Restricted shell is not a complete sandbox; doc explicitly advises stronger isolation methods.
- Prompt expansion (`PROMPT_COMMAND`, escaped prompt content) can execute code and create side effects/perf/security issues.
- Array negative indexing and `unset` behavior across indexed/associative arrays can cause subtle logic errors.

## Unresolved Cross-Chunk References
- **Chunk start is mid-node**: begins inside `Shell Variables`; earlier variable definitions are missing from this chunk.
- **Chunk end is mid-node**: ends within `10.8 Optional Features`, truncating `--with-installed-readline[=PREFIX]` description and any subsequent options/content.
- Many `*note ...::` references point to topics partially or entirely outside this byte range (e.g., builtins, shell options, earlier/later chapters).
- The next top-level node after `Installing Bash` (`Reporting Bugs`) is referenced but not present in this chunk.

## Constraints Compliance
- Researched only `sources/base-system/bash/doc/bash.info` bytes `262144-524288`.
- Wrote output only to:
  - `Docs/researches/chunks/sources/base-system/bash/doc/bash.info/chunk-c5d6d9004ea0-00002-of-00003_research.md`
- Did not create a merged per-file report.
