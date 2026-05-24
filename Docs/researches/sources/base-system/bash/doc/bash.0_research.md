# Research: sources/base-system/bash/doc/bash.0

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bash/doc/bash.0`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bash/doc/bash.0/chunk-67f693e69cd7-00001-of-00002_research.md` |
| 2 | 262144-516012 | `Docs/researches/chunks/sources/base-system/bash/doc/bash.0/chunk-67f693e69cd7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-67f693e69cd7-00001-of-00002`

# Chunk Research: `sources/base-system/bash/doc/bash.0` (chunk `00001-of-00002`)

## Scope
- Source path: `sources/base-system/bash/doc/bash.0`
- Byte range analyzed: `0-262144`
- Chunk length: `262,144` bytes
- Full file size: `516,012` bytes
- This report covers only this chunk.

## File Type and Role
- This chunk is the first half of the Bash manpage (`bash(1)`) rendered with overstrike formatting (man-page backspace bold/underline encoding).
- It is specification/documentation content (not executable code), but it defines command-line interfaces, grammar, expansion semantics, runtime behavior, environment contracts, and readline configuration.

## Visible Interfaces (APIs / Config / Data Contracts)

### Invocation CLI Surface
Visible options include:
- Short options: `-c`, `-i`, `-l`, `-r`, `-s`, `-D`, `--`.
- Long options: `--debugger`, `--dump-po-strings`, `--dump-strings`, `--help`, `--init-file`, `--rcfile`, `--login`, `--noediting`, `--noprofile`, `--norc`, `--posix`, `--restricted`, `--verbose`, `--version`.
- Shell-option bridge at startup: `[+-]O [shopt_option]`.

### Startup/Initialization File Contract (Invocation Mode Matrix)
Documented startup file behavior in this chunk:
- Login shell: `/etc/profile`, then first readable of `~/.bash_profile`, `~/.bash_login`, `~/.profile`; logout reads `~/.bash_logout`.
- Interactive non-login shell: `~/.bashrc` (unless `--norc`; override via `--rcfile`).
- Non-interactive shell: `BASH_ENV` expansion and sourcing (`PATH` not used to locate it).
- Invoked as `sh`: `sh`-compat startup behavior with `ENV` and POSIX alignment.
- POSIX mode startup behavior (`--posix` / `POSIXLY_CORRECT`) is explicitly different.
- Privilege-sensitive startup behavior: when effective IDs differ and `-p` is not set, startup files/functions/options/env inputs are suppressed or ignored (`SHELLOPTS`, `BASHOPTS`, `CDPATH`, `GLOBIGNORE`).

### Grammar and Parsing Contracts
Visible grammar primitives include:
- Metacharacters and control operators (`||`, `&&`, `;`, `;;`, `;&`, `;;&`, `|`, `|&`, etc.).
- Reserved words list (e.g., `if`, `then`, `fi`, `case`, `for`, `while`, `[[`, `]]`, `time`, `coproc`, etc.).
- Command forms:
  - Simple commands
  - Pipelines
  - Lists (`&&`, `||`, `;`, `&` precedence)
  - Compound commands (`(...)`, `{ ...; }`, `((...))`, `[[...]]`, loops, `case`, `select`, arithmetic `for`, `coproc`)
  - Function definitions

### Expansion and Evaluation Interfaces
Documented expansion order and forms:
- Order: brace -> tilde/parameter/variable/arithmetic/command substitution (left-to-right) -> word splitting -> pathname expansion -> quote removal.
- Process substitution is available on supporting systems and occurs alongside other early expansions.
- Parameter expansion variants include:
  - Defaulting/assignment/error/alternate forms
  - Substring, length, pattern removal/replacement
  - Case modifications (`^`, `^^`, `,`, `,,`)
  - `${parameter@operator}` transformations (`U`, `u`, `L`, `Q`, `E`, `P`, `A`, `K`, `a`, `k`)
- Arithmetic evaluation model (C-like precedence, fixed-width integers, base syntax, overflow caveat).
- Conditional expression/test operators and file/string/arithmetic predicates.

### Redirection Interface
Visible operators and behaviors:
- Input/output/append: `[n]<word`, `[n]>word`, `[n]>>word`.
- Combined stdout+stderr: `&>word`, `>&word`, append `&>>word`.
- Here-doc/here-string: `<<`, `<<-`, `<<<`.
- FD duplication/move/open: `<&`, `>&`, `<&digit-`, `>&digit-`, `<>word`.
- `{varname}` redirection prefix contract for allocated FDs (`>=10`) and persistent descriptor lifetime semantics (`varredir_close` mention).
- Special path contracts: `/dev/fd/*`, `/dev/stdin`, `/dev/stdout`, `/dev/stderr`, `/dev/tcp/host/port`, `/dev/udp/host/port`.

### Command Resolution / Execution API
Execution path described in this chunk:
1. Function lookup
2. Builtin lookup
3. `PATH` search (with hash table cache)
4. Optional `command_not_found_handle`
5. External execution or script fallback when file is non-binary/non-directory and not directly executable format
6. `#!` interpreter dispatch semantics

### Shell Variable Surface (Visible in this chunk)
The chunk includes a large documented set of shell variables, including but not limited to:
- Execution/identity and shell internals: `BASH`, `BASHPID`, `BASH_VERSION`, `BASH_VERSINFO`, `SHLVL`, `UID`, `_`.
- Option propagation: `BASHOPTS`, `SHELLOPTS`, `POSIXLY_CORRECT`, `BASH_COMPAT`.
- Stack/debug/completion: `BASH_ARGC`, `BASH_ARGV`, `BASH_SOURCE`, `BASH_LINENO`, `COMP_*`, `READLINE_*`, `FUNCNAME`.
- Path/search/globbing/history/prompt/time: `PATH`, `CDPATH`, `EXECIGNORE`, `GLOBIGNORE`, `GLOBSORT`, `HIST*`, `PROMPT_COMMAND`, `PROMPT_DIRTRIM`, `PS0-PS4`, `TIMEFORMAT`.
- Locale/mail/env settings: `LC_*`, `MAIL*`, `INPUTRC`, `BASH_ENV`, `BASH_XTRACEFD`, etc.

### Alias / Function Semantics
- Aliases are parse-time substitutions in command-first position; non-interactive expansion needs `expand_aliases`.
- Functions run in current shell process (no new process), with dynamic scoping (`local` shadowing behavior documented).
- Trap inheritance details (`DEBUG`, `RETURN`, `ERR`) depend on attributes/options.
- Recursion control via `FUNCNEST`.

### Prompt and Readline Configuration Interfaces
Prompt:
- Prompt lifecycle variables and hooks: `PS1`, `PS2`, `PS0`, `PS4`, `PROMPT_COMMAND`.
- Prompt escape catalog (`\d`, `\D{format}`, `\h`, `\u`, `\w`, `\!`, `\#`, `\$`, `\[`, `\]`, etc.).

Readline:
- Inputrc resolution: `$INPUTRC`, fallback `~/.inputrc`, then `/etc/inputrc`.
- Key binding syntax forms:
  - `keyname:function-name`
  - `"keyseq":function-name`
  - macros as quoted strings
- Escape sets for key sequences (`\C-`, `\M-`, `\e`, octal/hex escapes, etc.).
- Readline variable setting syntax: `set variable-name value` and `bind`-based modification.
- Visible readline variables in this chunk include:
  - `active-region-start-color`, `active-region-end-color`
  - `bell-style`, `bind-tty-special-chars`, `blink-matching-paren`
  - `colored-completion-prefix`, `colored-stats`
  - `comment-begin`
  - `completion-display-width`, `completion-ignore-case`, `completion-map-case`, `completion-prefix-display-length`, `completion-query-items`
  - `convert-meta`, `disable-completion`, `echo-control-characters`, `editing-mode`, `emacs-mode-string`
  - `enable-active-region`, `enable-bracketed-paste`, `enable-keypad`, `enable-meta-key`, `expand-tilde`, `force-meta-prefix` (entry begins; description continues in next chunk)

## Control Flow and Behavioral Semantics

### Shell Processing Pipeline
- Parser classifies assignments/redirections/words; simple command expansion then executes in ordered phases.
- Left-to-right semantics are repeatedly emphasized (expansion timing, redirection ordering, alias read-time behavior).

### Return Status Rules
- Standard command status, signal-to-exit mapping (`128+N`), special not-found/non-executable values (`127`/`126`), builtin usage errors (`2`).
- Pipeline status behavior depends on `pipefail`; logical negation for `!` pipeline.

### Runtime Environment Propagation
- Clear model for inherited and mutated execution environment (open FDs, cwd, umask, traps, parameters, functions, options, aliases, process IDs).
- Environment updates via `export`, `declare -x`, `unset`, temporary assignments before command name, and `-k` behavior.

### Job Control State Machine (Interactive)
- Job table tracking, jobspec grammar (`%n`, `%+`, `%-`, `%?substr`, etc.), foreground/background process group behavior.
- Signal interactions (`SIGINT`, `SIGQUIT`, `SIGTTIN`, `SIGTTOU`, `SIGHUP`) and prompt-time notification behavior.

## Dependencies and External Interfaces
- libc/system APIs referenced by behavior: `isatty(3)`, `isspace(3)`, `waitpid`, `strftime(3)`, regex `regcomp`/`regexec`.
- OS/runtime facilities:
  - Process model (subshells, process groups, signals)
  - Filesystem and descriptor semantics
  - Optional special device files under `/dev`
  - Network socket pseudo-paths (`/dev/tcp`, `/dev/udp`)
  - Shebang interpreter invocation behavior
- GNU Readline library and terminal capability data (terminfo, keyboard/meta handling).
- Locale categories (`LC_COLLATE`, `LC_CTYPE`, `LC_MESSAGES`, etc.) materially affect matching/sorting/translation.

## Risks / Footguns (Documented or Implied by Visible Text)
- Startup-file injection surface via `BASH_ENV`/`ENV` in non-interactive or `sh`-style flows.
- Different startup paths across login/non-login/interactive/`sh`/POSIX mode can cause hard-to-debug behavior drift.
- Alias expansion occurs at read/parse time, not execution time; same-line expectations often fail.
- Redirection order matters (`>file 2>&1` vs `2>&1 >file`) and can silently alter outputs.
- `{varname}` FD allocation can leak/persist descriptors if lifecycle is not managed carefully.
- High-number FD usage may collide with shell-internal descriptors.
- `BASH_XTRACEFD` warning: assigning/unsetting around fd `2` can close stderr.
- Locale-dependent comparisons/pattern behavior (`[[ < > ]]`, `nocasematch`, glob rules) affect reproducibility.
- Arithmetic has no overflow checks; division-by-zero is trapped.
- `command_not_found_handle` can execute arbitrary shell logic on lookup failures.
- Prompt expansion and `PROMPT_COMMAND` execution can introduce side effects/security exposure.
- Readline/terminal meta handling (`convert-meta`, `force-meta-prefix`, keypad/meta toggles) can produce inconsistent input behavior across terminals.

## Unresolved Cross-Chunk References
Items that continue beyond byte `262144` and require chunk `00002-of-00002`:
- `READLINE` section is cut mid-entry at `force-meta-prefix`; remaining readline variables/behavior are incomplete here.
- Remaining manpage sections after this cutoff (likely including additional readline content, builtin command reference details, compatibility/history/bugs/author/see-also style sections) are not visible in this chunk.
- Many “see ... below” links (especially to full `SHELL BUILTIN COMMANDS` details) are only partially resolvable from this byte range.

## Constraints Compliance
- Analysis limited to the specified byte range (`0-262144`) of `sources/base-system/bash/doc/bash.0`.
- Only chunk output file under `Docs/researches/chunks/...` was created/modified.
- No merged per-file report was created.

### Chunk 2: `chunk-67f693e69cd7-00002-of-00002`

# Chunk Research: `sources/base-system/bash/doc/bash.0` (chunk `00002-of-00002`)

## Scope
- Source path: `sources/base-system/bash/doc/bash.0`
- Byte range analyzed: `262144-516012`
- Chunk length: `253,868` bytes
- Full file size: `516,012` bytes
- This report covers only this chunk.

## File Type and Role
- This chunk is the second half of the Bash manpage (`bash(1)`), with manpage overstrike formatting.
- It is documentation/specification content that defines behavior for readline, programmable completion, history/history expansion, shell builtins, compatibility modes, and restricted shell constraints.

## Visible Interfaces (APIs / Config / Data Contracts)

### Readline Variable Surface (continued from chunk 1)
This chunk continues and completes readline variable documentation, including:
- Input/meta/encoding and locale-sensitive behavior: `input-meta` (aka `meta-flag`), `output-meta`, `convert-meta`, `force-meta-prefix` interaction, `LC_CTYPE` dependency.
- Search and key handling: `isearch-terminators`, `keymap`, `keyseq-timeout` (milliseconds, <=0 means wait indefinitely).
- Completion/UI behavior: `mark-directories`, `mark-symlinked-directories`, `match-hidden-files`, `menu-complete-display-prefix`, `page-completions`, `print-completions-horizontally`, `show-all-if-ambiguous`, `show-all-if-unmodified`, `skip-completed-text`, `visible-stats`.
- History/edit display behavior: `history-preserve-point`, `history-size`, `horizontal-scroll-mode`, `mark-modified-lines`, `revert-all-at-newline`, `search-ignore-case`.
- Prompt-mode indicators: `show-mode-in-prompt`, `vi-cmd-mode-string`, `vi-ins-mode-string`.

### Readline Init-File Conditionals / Includes
Documented parser directives for `~/.inputrc` style config:
- `$if` tests: `mode=`, `term=`, `version` comparisons (`=`, `==`, `!=`, `<=`, `>=`, `<`, `>`), application name tests, and variable equality tests (`=`, `==`, `!=` with `on|off` for booleans).
- `$else`, `$endif`.
- `$include <filename>` for including additional key/variable config files (example shown: `/etc/inputrc`).

### Readline Command API
This chunk contains the large command catalog and default bindings, grouped by behavior:
- Movement commands, history navigation/search commands, text-change commands, kill/yank commands, numeric arguments, completion commands, keyboard macros, miscellaneous commands.
- Notable command contracts surfaced here:
  - Incremental history search commands (`C-r`/`C-s`) and region activation on matched text.
  - `bracketed-paste-begin` behavior (paste inserted as a single self-insert stream, no per-character command execution).
  - `edit-and-execute-command` editor resolution order: `$VISUAL`, `$EDITOR`, then `emacs`.
  - Dump/inspection commands for readline functions/variables/macros.

### Programmable Completion Interface
The programmable completion execution model and data contracts are explicitly defined:
- Compspec selection order includes command word, full pathname fallback, post-slash command fallback, `-D` default compspec, alias expansion fallback, then default completion behavior.
- `complete` option classes participate in staged match generation:
  - action/path matching (`-f`/`-d`, `-G` glob pattern)
  - wordlist with shell expansions (`-W`)
  - function/command hooks (`-F` and `-C`)
  - filtering (`-X`) and affixes (`-P`, `-S`)
- Completion runtime variables and callback arguments:
  - `COMP_LINE`, `COMP_POINT`, `COMP_KEY`, `COMP_TYPE`
  - plus `COMP_WORDS`, `COMP_CWORD` for shell functions
  - callback args: `$1` command name, `$2` current word, `$3` previous word
  - function output via `COMPREPLY`; command output via newline-delimited stdout
- Behavior toggles for fallback and output quoting with `-o` options (`bashdefault`, `default`, `fullquote`, etc.) and directory completion behavior (`dirnames`, `plusdirs`).
- Dynamic completion reload contract:
  - completion function return status `124` can trigger restart if it changed the compspec for the command.

### History and History Expansion Contracts
- History persistence model:
  - history list size controlled by `HISTSIZE`
  - backing file `HISTFILE` (default `~/.bash_history`)
  - file trimming by `HISTFILESIZE`
  - optional timestamping/entry delimiting via `HISTTIMEFORMAT` and history comment character
  - append vs overwrite behavior controlled by `histappend`
  - multiline history shaping via `cmdhist` and `lithist`
- History expansion model:
  - enabled by default in interactive shells, disabled with `set +H`, can be enabled non-interactively with `set -H`
  - performed immediately after line read and before lexical word splitting
  - expansion primitives documented in this chunk:
    - Event designators (`!!`, `!n`, `!-n`, `!string`, `!?string?`, `!#`, quick `^old^new^`)
    - Word designators (`0`, `n`, `^`, `$`, `%`, ranges, `*`, `x*`, `x-`)
    - Modifiers (`h`, `t`, `r`, `e`, `p`, `q`, `x`, `s/old/new/`, `&`, `g`, `G`)
  - `histverify` and `histreedit` behavior when readline is active.

### Shell Builtin Command API
This chunk includes the `SHELL BUILTIN COMMANDS` section (from `:` through `wait`) with syntax, options, and return-status behavior.

Notable builtin API details in visible text:
- Global parsing rule for builtins and `--` handling exceptions.
- Sourcing/search semantics:
  - `.`, `source`: `-p path`, `PATH`/current-directory behavior differences by mode, `sourcepath` shopt interaction, positional parameter override, `DEBUG` trap inheritance behavior with `-T` (functrace).
- Command lookup and completion builtins:
  - `command`, `type`, `hash`-related behavior references.
  - `complete`, `compgen`, `compopt` option contracts.
- Control/state builtins:
  - `break`, `continue`, `builtin`, `caller`, `cd`, `dirs`, `pushd`, `popd`, `eval`, `exec`, `exit`, `return`, `set`, `shift`, `shopt`, `times`, `trap`, `umask`, `ulimit`, `wait`, `unset`, `unalias`, `readonly`, `export`, `declare/typeset`, `local`, `let`, `read`, `readarray/mapfile`, `printf`, `test`/`[` and others.
- Specific semantics visible near chunk end:
  - `test`/`[` argument-count-based parsing rules and precedence, locale-vs-ASCII ordering behavior, and deprecation warning around `-a`/`-o` ambiguity.
  - `trap` special pseudo-signals (`EXIT`, `DEBUG`, `RETURN`, `ERR`) and detailed non-trigger conditions for `ERR` (aligned with `errexit` rules).
  - `type` behavior differences for `-a`, `-t`, `-p`, `-P`, `-f` and hash-table interactions.
  - `ulimit` resource option matrix, units/scales, and posix-mode unit exceptions.
  - `unset` note: unsetting certain special variables removes their special properties even if reset (`BASH_COMMAND`, `BASHPID`, `RANDOM`, `SECONDS`, etc.).
  - `wait` options `-n`, `-p varname`, `-f`, jobspec support, and defined exit-status edge cases (`127`, signal interruption >128).

### Compatibility and Restricted-Mode Interfaces
- `SHELL COMPATIBILITY MODE`:
  - compatibility levels (`compat31`..`compat52`) as behavioral toggles.
  - `BASH_COMPAT` as preferred mechanism (required for bash 5.1+).
  - documented per-level semantic differences (regex RHS quoting behavior, locale collation in `[[ < > ]]`, POSIX parsing corner-cases, loop-state inheritance semantics, `RANDOM` sequence changes, `unset` edge behavior, arithmetic expansion multiplicity, `test` parsing behavior, `bind -p/-P` argument interpretation).
- `RESTRICTED SHELL` (`rbash` / `-r`):
  - explicit prohibited operations and configuration edits.
  - restrictions enforced after startup files.
  - executing shell scripts disables restrictions in the spawned shell for that script.

### Metadata / Operational Data in Tail Section
- `FILES`: `/bin/bash`, `/etc/profile`, `~/.bash_profile`, `~/.bashrc`, `~/.bash_logout`, `~/.bash_history`, `~/.inputrc`.
- `BUG REPORTS`: `bashbug`, `bug-bash@gnu.org`, `gnu.bash.bug`, and required bug-report metadata.
- Version stamp visible in footer: `GNU Bash 5.3`, date `2025 April 7`.

## Control Flow and Behavioral Semantics

### Readline/Completion Flow
- Readline command processing includes command-dispatch by keymap and mode, with incremental/non-incremental history searches as explicit stateful operations.
- Programmable completion has a deterministic staged pipeline:
  1. Resolve applicable compspec (`name`/path/default/alias fallback).
  2. Generate matches by action flags and generators (`-f/-d`, `-G`, `-W`, `-F`, `-C`).
  3. Post-filter with `-X` (including negation and `nocasematch` effects).
  4. Apply `-P`/`-S` affixes.
  5. Apply fallback completion modes (`bashdefault`, `default`) when needed.
  6. Optionally restart completion on status `124` dynamic-loader pattern.

### History Expansion Flow
- Expansion occurs after full line read, before tokenization/word splitting.
- Event selection -> word selection -> modifier chain, with explicit quoting and inhibition rules.
- Shell options (`histverify`, `histreedit`) alter whether expansion executes immediately or is returned to readline for edit/correction.

### Builtin/Execution Semantics
- Builtins define granular return statuses and parsing behaviors that materially affect script control flow.
- `trap` defines event-driven execution hooks with nuanced suppression conditions; `ERR` behavior is scoped to specific syntactic contexts.
- `wait` and job-control interactions define synchronization behavior for process IDs, jobspecs, and process substitutions.

## Dependencies and External Interfaces
- Runtime/library dependencies referenced in this chunk:
  - GNU Readline and history library behavior.
  - Terminal/TTY behaviors (`stty` EOF char assumptions, bracketed paste sequences).
  - Filesystem/path semantics for completion, sourcing, and shell startup files.
  - POSIX signal model (`signal.h` names/numbers) and job-control process semantics.
  - Locale-sensitive comparisons/collation behavior (`[[`, `test` differences by mode/compatibility).
- External standards/docs links include POSIX online spec and Bash POSIX-mode notes URL.

## Risks / Footguns (Documented or Implied)
- History expansion can rewrite commands unexpectedly (`!` syntax), especially when quoting/inhibitor rules are misunderstood.
- Programmable completion can execute arbitrary shell code via `-F` functions and `-C` commands on tab completion, creating security/performance risk in shared profiles.
- Dynamic completion reload via exit `124` can cause repeated completion passes and hard-to-debug control flow.
- `. / source` path resolution varies by shell mode/options (`posix`, `sourcepath`, `-p`), leading to environment-dependent sourcing behavior.
- `bind -x` executes shell commands from key bindings and can mutate `READLINE_LINE`/point/mark, potentially causing unexpected command edits/execution paths.
- `test`/`[` with 4+ args and `-a`/`-o` has historical ambiguities; POSIX deprecates those forms.
- Compatibility levels (`BASH_COMPAT` / `compatNN`) can silently alter parsing, expansion, locale collation, loop semantics, and random generation; mixed-version fleets can diverge.
- Restricted shell is not a full containment boundary: restrictions are lifted in spawned shell for executed shell scripts.
- Unsetting certain special variables permanently removes their special behavior for that shell instance.

## Unresolved Cross-Chunk References
Cross-references in this chunk that rely on content outside this byte range (mostly in chunk `00001-of-00002`):
- References to `EXPANSION`, `Shell Variables`, `ALIASES`, `SHELL GRAMMAR`, `COMMAND EXECUTION`, and general startup semantics.
- Readline variables introduced in chunk 1 are prerequisites for understanding continuation text at this chunk start (`force-meta-prefix` context begins mid-sentence).
- Many builtin descriptions refer to option/semantic context defined in earlier sections (e.g., `set`, `shopt`, `errexit`, `pipefail`, `posix mode`) that are split across chunks.

## Constraints Compliance
- Analysis limited to byte range `262144-516012` of `sources/base-system/bash/doc/bash.0`.
- Only chunk-output documentation file for this assigned chunk was added/modified.
- No merged per-file report was created.
