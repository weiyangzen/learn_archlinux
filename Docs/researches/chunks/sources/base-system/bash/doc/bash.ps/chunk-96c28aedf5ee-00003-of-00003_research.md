# Chunk Research: `sources/base-system/bash/doc/bash.ps` (chunk `chunk-96c28aedf5ee-00003-of-00003`)

## Scope
- Source path: `sources/base-system/bash/doc/bash.ps`
- Byte range analyzed: `524288-663561`
- Chunk length: `139,273` bytes
- Analysis limited strictly to this range.

## File Type and Interpretation Notes
- This is PostScript-rendered manpage content for `bash(1)` (GNU Bash 5.2, dated 2022-09-19 in footer text).
- The extracted text includes PostScript glyph encodings (`<ad..>` etc.) where many short-option hyphens/flags appear as encoded glyphs rather than plain ASCII. Meaning is still inferable from surrounding command synopses.
- This chunk starts mid-paragraph (tail end of `getopts` behavior) and ends at file trailer (`%%EOF`).

## Visible APIs / Config / Data Contracts

### Builtin command interfaces documented in this chunk
This chunk includes full or partial documentation for these shell builtins:
- `getopts` (tail section only in this chunk)
- `hash`
- `help`
- `history`
- `jobs`
- `kill`
- `let`
- `local`
- `logout`
- `mapfile` / `readarray`
- `popd`
- `printf`
- `pushd`
- `pwd`
- `read`
- `readonly`
- `return`
- `set`
- `shift`
- `shopt`
- `suspend`
- `test` / `[`
- `times`
- `trap`
- `type`
- `ulimit`
- `umask`
- `unalias`
- `unset`
- `wait`

### Key option/argument contracts surfaced

#### `mapfile` / `readarray`
- Reads lines into indexed array (default `MAPFILE`).
- Supports delimiter override, line count limits, origin index, skipping lines, trimming delimiter, FD input, periodic callback with quantum.
- Callback receives next index and line before assignment.
- If no explicit origin is provided, target array is cleared before assignment.

#### `read`
- Supports reading from stdin or explicit FD.
- Supports array assignment, delimiter control (including NUL delimiter with empty string), readline integration (`-e` semantics), initial edit buffer text, character-count modes (`-n` vs `-N`), prompt emission, raw backslash behavior (`-r`), silent mode, timeout (including fractional seconds), and FD selection.
- Timeout behavior includes partial-input preservation and distinct status signaling (`>128` on timeout exceed).

#### `set`
- Canonical shell-option setter/unsetter interface (`-` to enable, `+` to disable).
- Long option names via `-o`/`+o` are listed.
- Handles positional-parameter reset with `--` and `-` end-of-options behavior.
- Important behavior docs include:
  - `-e` (`errexit`) exceptions and non-trivial suppression contexts.
  - `-u` unset-variable treatment.
  - `-x` tracing semantics with `PS4` expansion.
  - `-p` privileged mode effects on inherited environment-driven shell behavior.
  - `-r` restricted mode non-unsettable once enabled.

#### `shopt`
- Toggle/query optional shell behaviors (`-s`, `-u`, `-q`, `-p`, `-o`).
- Large option set documented in this chunk, including completion/globbing/history/debugging and compatibility settings.

#### `trap`
- Trap assignment/reset/ignore per signal spec; signal names or numbers.
- Special pseudo-signals/events documented:
  - `EXIT`/`0`
  - `DEBUG`
  - `RETURN`
  - `ERR`
- Documents inheritance/reset behavior in subshells and conditions under which `ERR` trap is suppressed (aligned with `errexit` suppression conditions).

#### `ulimit`
- Resource limit read/write interface with soft/hard limit control.
- Supports printing all limits and resource-specific limits.
- Distinct units by resource type (1024-byte blocks default, seconds, microseconds, unscaled counts, 512-byte blocks for some flags).
- Accepts symbolic values `hard`, `soft`, `unlimited`.

#### `unset`
- Variable/function unsetting with `-v`/`-f` and nameref handling via `-n`.
- Explicitly documents special variables that lose special behavior after unset.

#### `wait`
- Wait by PID/jobspec/all jobs; supports waiting for first completion (`-n`), storing completed job id (`-p varname`), and termination-only semantics under job control (`-f`).

### Shell compatibility mode interface
- Dedicated section describes compatibility levels and their purpose.
- Interfaces:
  - `shopt` compatibility toggles (`compat31`, `compat32`, …).
  - `BASH_COMPAT` variable (preferred and eventually required in newer versions).
- Per-level behavior deltas documented for:
  - regex quoting behavior
  - interrupt handling in command lists
  - ASCII vs locale collation behavior in `[[ < > ]]`
  - POSIX parsing subtleties
  - pattern substitution quote removal
  - word-expansion fatality behavior
  - loop-state inheritance across function/subshell boundaries
  - command hash informational output differences
  - `RANDOM` generation changes
  - `unset` handling around `@`/`*` array subscripts

### Restricted shell interface
- Section specifies conditions enabling restricted mode (`rbash` or `-r`) and immutable nature of restriction toggles.
- Enumerates disallowed operations (e.g., `cd`, changing key env vars, slash-containing path arguments to selected builtins, output redirection operators, `exec`, enabling/disabling builtins, disabling restricted mode).
- Restriction enforcement timing: after startup files are read.
- Notable escape boundary: running a shell script disables restrictions in the spawned shell used to execute that script.

### Metadata / references / support channels
- `SEE ALSO` references include Bash reference/readline/history manuals, POSIX shell utilities spec, and related tools (`sh`, `ksh`, `csh`, `emacs`, `vi`, `readline(3)`).
- `FILES` section enumerates standard bash startup/history/inputrc paths.
- `AUTHORS`, `BUG REPORTS`, and `BUGS` sections define reporting channels and known limitations.

## Control Flow and Behavioral Semantics

### Builtin control-flow effects
- `return`:
  - Stops function execution and returns status.
  - Also affects sourced scripts (`.`/`source`) when used outside function but inside sourced context.
  - Interacts with `RETURN` trap.
- `break`/`continue` behavior is indirectly discussed via compatibility-mode notes (loop-state handling changed across versions).
- `wait` modifies script synchronization flow based on child process/job state transitions.

### Error/exit flow contracts
- `set -e` (`errexit`) semantics are extensively conditioned; many contexts suppress automatic exit.
- `ERR` trap follows similar suppression matrix.
- `read` timeout and invalid FD/assignment errors provide distinct exit statuses.
- `shift`, `history`, `mapfile`, `type`, `ulimit`, `unset`, and `trap` all specify explicit failure conditions.

### Parsing/evaluation rules within command interfaces
- `test`/`[` describes argument-count-driven parse/evaluation strategy (0/1/2/3/4/5+ argument modes), operator precedence, and special-case parsing behaviors.
- `printf` defines bash-specific format extensions (`%b`, `%q`, `%Q`, `%(datefmt)T`) and argument conversion behavior.

## Dependencies and External Interfaces
- C/POSIX runtime interfaces explicitly referenced:
  - `strftime(3)`
  - `signal.h`
  - POSIX shell/utilities specification
- Bash feature dependencies:
  - job control machinery
  - readline/history libraries
  - locale/collation behavior (compatibility impacts)
- System resource limit interfaces (OS-dependent): `ulimit` options vary by platform support; several limits may be unsettable or ignored depending on system.

## Risks and Footguns
- `set -e` and `ERR` trap behavior is non-intuitive due to numerous suppression contexts; scripts can silently behave differently than expected.
- Compatibility toggles can alter parsing, expansion, and control-flow semantics globally; mixed-version script behavior can drift.
- Restricted shell has a notable caveat: executing shell scripts can drop restrictions in spawned execution context.
- `read` with `-N` intentionally bypasses delimiter semantics and IFS splitting, which can surprise consumers expecting line-based parsing.
- `unset` on special variables removes special behavior, potentially causing latent script breakage after re-assignment.
- `ulimit` unit differences by flag/resource are easy to misuse (seconds vs microseconds vs blocks vs raw counts).
- `printf` extensions (`%q`, `%Q`, `%(...)T`) are bash-specific and may reduce portability to other shells.

## Unresolved / Cross-Chunk References
- This chunk begins in the middle of `getopts`; complete `getopts` contract starts in previous chunk.
- Multiple builtin descriptions reference earlier manpage sections not present in this range, including:
  - `ARITHMETIC EVALUATION`
  - `WORD SPLITTING`
  - `READLINE`
  - `SHELL GRAMMAR`
  - `REDIRECTION`
  - `SIGNALS`
  - `COMMAND EXECUTION ENVIRONMENT`
  - `PATTERN MATCHING`
  - `PARAMETER EXPANSION`
  - `HISTORY`
- Some short-option glyphs appear as encoded PostScript tokens (`<ad..>`), so exact short-flag text occasionally relies on inference from synopsis/context.

## End-of-file Coverage
- This chunk reaches document trailer lines (`%%Trailer`, `end`, `%%EOF`) and includes terminal sections (`SEE ALSO`, `FILES`, `AUTHORS`, `BUG REPORTS`, `BUGS`).
