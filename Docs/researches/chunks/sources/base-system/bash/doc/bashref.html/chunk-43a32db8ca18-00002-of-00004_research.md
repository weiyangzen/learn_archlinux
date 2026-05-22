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
