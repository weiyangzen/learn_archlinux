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
