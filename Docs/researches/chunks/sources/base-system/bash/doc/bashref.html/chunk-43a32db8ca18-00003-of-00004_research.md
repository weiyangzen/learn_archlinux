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
