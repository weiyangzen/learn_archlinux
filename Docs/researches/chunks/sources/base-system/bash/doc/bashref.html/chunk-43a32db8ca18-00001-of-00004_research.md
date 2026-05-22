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
