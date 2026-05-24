# Research: sources/base-system/bash/doc/bashref.texi

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bash/doc/bashref.texi`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.texi/chunk-8ef87feb8f0c-00001-of-00002_research.md` |
| 2 | 262144-415804 | `Docs/researches/chunks/sources/base-system/bash/doc/bashref.texi/chunk-8ef87feb8f0c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8ef87feb8f0c-00001-of-00002`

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

### Chunk 2: `chunk-8ef87feb8f0c-00002-of-00002`

# Chunk Research Report

- Source: `sources/base-system/bash/doc/bashref.texi`
- Chunk: `chunk-8ef87feb8f0c-00002-of-00002`
- Byte range: `262144-415804`
- Approx decoded lines: `4303`

## Scope and Method
This report analyzes only the requested byte range. Findings are extracted from Texinfo structure (`@node`, `@section`, `@subsection`, menus, examples), inline command/variable mentions, and cross-reference markers.

## Visible Structure

### Nodes
- L466: `Bash Features`
- L490: `Invoking Bash`
- L674: `Bash Startup Files`
- L815: `Interactive Shells`
- L826: `What is an Interactive Shell?`
- L843: `Is this Shell Interactive?`
- L872: `Interactive Shell Behavior`
- L982: `Bash Conditional Expressions`
- L1157: `Shell Arithmetic`
- L1281: `Aliases`
- L1356: `Arrays`
- L1562: `The Directory Stack`
- L1582: `Directory Stack Builtins`
- L1709: `Controlling the Prompt`
- L1797: `The Restricted Shell`
- L1871: `Bash POSIX Mode`
- L2380: `Shell Compatibility Mode`
- L2611: `Job Control`
- L2625: `Job Control Basics`
- L2786: `Job Control Builtins`
- L2992: `Job Control Variables`
- L3030: `Installing Bash`
- L3056: `Basic Installation`
- L3162: `Compilers and Options`
- L3185: `Compiling For Multiple Architectures`
- L3226: `Installation Names`
- L3275: `Specifying the System Type`
- L3292: `Sharing Defaults`
- L3308: `Operation Controls`
- L3343: `Optional Features`
- L3653: `Reporting Bugs`
- L3693: `Major Differences From The Bourne Shell`
- L4265: `GNU Free Documentation License`
- L4270: `Indexes`
- L4283: `Builtin Index`
- L4287: `Reserved Word Index`
- L4291: `Variable Index`
- L4295: `Function Index`
- L4299: `Concept Index`

### Sections
- L467: Bash Features
- L491: Invoking Bash
- L675: Bash Startup Files
- L816: Interactive Shells
- L983: Bash Conditional Expressions
- L1158: Shell Arithmetic
- L1282: Aliases
- L1357: Arrays
- L1563: The Directory Stack
- L1710: Controlling the Prompt
- L1798: The Restricted Shell
- L1872: Bash and POSIX
- L2381: Shell Compatibility Mode
- L2612: Job Control
- L2626: Job Control Basics
- L2787: Job Control Builtins
- L2993: Job Control Variables
- L3031: Installing Bash
- L3057: Basic Installation
- L3163: Compilers and Options
- L3186: Compiling For Multiple Architectures
- L3227: Installation Names
- L3276: Specifying the System Type
- L3293: Sharing Defaults
- L3309: Operation Controls
- L3344: Optional Features

### Subsections
- L827: What is an Interactive Shell?
- L844: Is this Shell Interactive?
- L873: Interactive Shell Behavior
- L1583: Directory Stack Builtins
- L1874: What is POSIX?
- L1920: Bash POSIX Mode

### Menu Entries
- L472: * Invoking Bash::		Command line options that you can give
- L474: * Bash Startup Files::		When and how Bash executes scripts.
- L475: * Interactive Shells::		What an interactive shell is.
- L476: * Bash Conditional Expressions::	Primitives used in composing expressions for
- L478: * Shell Arithmetic::		Arithmetic on shell variables.
- L479: * Aliases::			Substituting one command for another.
- L480: * Arrays::			Array Variables.
- L481: * The Directory Stack::		History of visited directories.
- L482: * Controlling the Prompt::	Customizing the various prompt strings.
- L483: * The Restricted Shell::	A more controlled mode of shell execution.
- L484: * Bash POSIX Mode::		Making Bash behave more closely to what
- L486: * Shell Compatibility Mode::	How Bash supports behavior that was present
- L821: * What is an Interactive Shell?::	What determines whether a shell is Interactive.
- L822: * Is this Shell Interactive?::	How to tell if a shell is interactive.
- L823: * Interactive Shell Behavior::	What changes in an interactive shell?
- L1567: * Directory Stack Builtins::		Bash builtin commands to manipulate
- L2618: * Job Control Basics::		How job control works.
- L2619: * Job Control Builtins::	Bash builtin commands used to interact
- L2621: * Job Control Variables::	Variables Bash uses to customize job
- L3041: * Basic Installation::	Installation instructions.
- L3042: * Compilers and Options::	How to set special options for various
- L3044: * Compiling For Multiple Architectures::	How to compile Bash for more
- L3047: * Installation Names::	How to set the various paths used by the installation.
- L3048: * Specifying the System Type::	How to configure Bash for a particular system.
- L3049: * Sharing Defaults::	How to share default configuration values among GNU
- L3051: * Operation Controls::	Options recognized by the configuration program.
- L3052: * Optional Features::	How to enable and disable optional features when
- L4274: * Builtin Index::		Index of Bash builtin commands.
- L4275: * Reserved Word Index::		Index of Bash reserved words.
- L4276: * Variable Index::		Quick reference helps you find the
- L4278: * Function Index::		Index of bindable Readline functions.
- L4279: * Concept Index::		General index for concepts described in

## Visible APIs / Config / Data

### Command-like Interfaces Mentioned (heuristic frequency)
- `command` (198)
- `builtin` (134)
- `set` (94)
- `history` (63)
- `enable` (62)
- `read` (49)
- `exit` (44)
- `jobs` (39)
- `alias` (26)
- `wait` (24)
- `source` (20)
- `trap` (19)
- `cd` (16)
- `kill` (16)
- `type` (15)
- `declare` (15)
- `echo` (14)
- `complete` (13)
- `readonly` (13)
- `shopt` (13)
- `help` (13)
- `fc` (9)
- `bind` (8)
- `exec` (7)
- `export` (7)
- `bg` (7)
- `suspend` (7)
- `disown` (7)
- `hash` (6)
- `fg` (6)
- `unalias` (4)
- `mapfile` (3)
- `printf` (3)
- `times` (2)
- `let` (2)
- `eval` (2)
- `pwd` (2)
- `ulimit` (2)
- `coproc` (2)
- `caller` (2)

### Environment / Shell Variables Mentioned (heuristic frequency)
- `PATH` (16)
- `PS1` (14)
- `HISTIGNORE` (12)
- `HISTCONTROL` (10)
- `HISTFILE` (10)
- `BASH_ENV` (8)
- `PS2` (7)
- `IFS` (7)
- `BASH_COMPAT` (7)
- `PS0` (6)
- `PWD` (6)
- `RANDOM` (6)
- `HISTSIZE` (4)
- `HISTTIMEFORMAT` (4)
- `PS4` (4)
- `SHELLOPTS` (4)
- `TMOUT` (4)
- `BASH_ARGV` (4)
- `BASH_ARGC` (4)
- `BASH_SOURCE` (4)
- `BASH_VERSION` (4)
- `HISTCMD` (3)
- `HOSTFILE` (3)
- `PROMPT_COMMAND` (3)
- `HOME` (3)
- `HISTFILESIZE` (2)
- `HOSTTYPE` (2)
- `LINENO` (2)
- `MACHTYPE` (2)
- `MAILPATH` (2)
- `MAIL` (2)
- `OSTYPE` (2)
- `PIPESTATUS` (2)
- `PROMPT_DIRTRIM` (2)
- `REPLY` (2)
- `SECONDS` (2)
- `UID` (2)
- `GLOBIGNORE` (2)
- `DIRSTACK` (2)
- `BASH_VERSINFO` (2)
- `BASH_XTRACEFD` (2)
- `BASH_LINENO` (2)

### Option Tokens Mentioned (heuristic frequency)
- No repeated option tokens detected by heuristic.

### Config/Data File Paths Mentioned (heuristic frequency)
- `/profile` (3)
- `/readline` (3)
- `/hosts` (2)
- `/fd` (2)
- `/local/build/bash-4.4` (2)
- `/gnu/src/bash-2.0` (2)
- `/local/bin` (2)
- `/local` (2)
- `/bash-install` (2)

## Control Flow and Behavior (Documentation-Level)
The chunk text indicates coverage in these behavior domains:
- History subsystem
- Readline/config binding
- Job control lifecycle
- Signal/trap handling
- Programmable completion
- Prompt expansion/rendering
- Shell invocation/startup

In this manual region, control flow is descriptive rather than executable:
- User invokes builtins/features with flags and shell options.
- Runtime behavior is conditioned by shell variables, options, and startup/history/completion state.
- Signal/job/prompt/completion/history mechanics are presented as state transitions controlled via builtins and option toggles.
- Readline and shell integration points form an input-processing pipeline (keymap/binding -> editing -> command acceptance -> history/completion interaction).

## Dependencies and Integration Points
- Primary dependency is GNU Bash runtime semantics matching this documentation revision.
- Readline linkage is implied where key bindings/completion/editing interfaces are documented.
- Startup/config files and environment variables act as external configuration inputs.
- Job control and signal handling depend on OS process/session capabilities.

## Risks and Ambiguities
- This report is generated from a byte-range slice; section starts/ends may be partial and semantic continuity can be truncated at boundaries.
- Texinfo cross-references may point outside this chunk; unresolved links require neighboring chunks to validate.
- Regex-based API extraction can undercount single-occurrence options/variables and may include incidental tokens.
- Behavior described here is documentation, not executable code; real behavior depends on Bash implementation and version alignment with this manual.

## Unresolved Cross-Chunk References
These references should be resolved against other chunks or the full file context:
- `Bash Builtins` (21)
- `The Shopt Builtin` (13)
- `The Set Builtin` (12)
- `Conditional Constructs` (12)
- `Bourne Shell Builtins` (12)
- `Shell Parameter Expansion` (9)
- `Redirections` (7)
- `Filename Expansion` (5)
- `Bash POSIX Mode` (5)
- `Bash Variables` (5)
- `Locale Translation` (4)
- `Arrays` (4)
- `Controlling the Prompt` (4)
- `Command Line Editing` (4)
- `The Restricted Shell` (4)
- `Bash History Facilities` (4)
- `Signals` (4)
- `Pipelines` (4)
- `Interactive Shells` (3)
- `Bash Startup Files` (3)
- `Shell Scripts` (3)
- `Tilde Expansion` (3)
- `History Interaction` (3)
- `Aliases` (3)
- `Shell Arithmetic` (3)
- `Pattern Matching` (3)
- `Job Control` (2)
- `Shell Functions` (2)
- `Shell Parameters` (2)
- `Looping Constructs` (2)
- `Brace Expansion` (2)
- `The Directory Stack` (2)
- `Process Substitution` (2)
- `Programmable Completion` (2)
- `Invoking Bash` (2)
- `Command Substitution` (2)
- `Shell Commands` (1)
- `Shell Builtin Commands` (1)
- `Shell Expansions` (1)
- `Comments` (1)

## Cross-Chunk Follow-ups
- Verify each listed `@xref/@pxref/@ref` target in adjacent chunk reports.
- Confirm whether first/last visible sections in this chunk are partial continuations.
- Reconcile command/variable token lists with chunk 1 report to avoid duplicates and fill omissions.
