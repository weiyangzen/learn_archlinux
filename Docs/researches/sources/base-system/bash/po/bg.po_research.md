# Research: sources/base-system/bash/po/bg.po

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bash/po/bg.po`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bash/po/bg.po/chunk-4ef144c93302-00001-of-00002_research.md` |
| 2 | 262144-287219 | `Docs/researches/chunks/sources/base-system/bash/po/bg.po/chunk-4ef144c93302-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4ef144c93302-00001-of-00002`

# Chunk Research Report

- Worker slot: 44
- Chunk id: `chunk-4ef144c93302-00001-of-00002`
- Source: `sources/base-system/bash/po/bg.po`
- Byte range: `0-262144`

## Scope And Boundary Notes

- This chunk is the beginning of the GNU gettext PO catalog for Bash Bulgarian localization (`bg.po`).
- The chunk starts at file byte `0`, so metadata/header context is complete at the start.
- The chunk ends mid-entry: the final `msgstr` for the `pushd` help text is truncated (ends with replacement glyph `�`), so the last translation unit is incomplete in this chunk.
- This is localization data, not executable logic.

## Visible APIs / Config / Data

### 1. PO Catalog Header (config-like metadata)

The initial `msgid ""`/`msgstr ""` header declares catalog-level settings:
- `Project-Id-Version: bash-5.3-rc2`
- `POT-Creation-Date: 2025-04-22 09:37-0400`
- `PO-Revision-Date: 2025-06-03 13:31+0200`
- `Language: bg`
- `Content-Type: text/plain; charset=UTF-8`
- `Plural-Forms: nplurals=2; plural=(n != 1);`

These values are consumed by gettext tooling/runtime to determine encoding, plural rules, and catalog versioning.

### 2. Translation Entry Schema

Repeated unit schema in this chunk:
- Source references: `#: <source-file>:<line>`
- Optional flags: `#, c-format`
- Canonical English string: `msgid`
- Bulgarian localization: `msgstr`

Observed structural counts within this byte range:
- `msgid` entries: `604`
- `msgstr` entries: `603` (difference is due to chunk ending mid-entry)
- Reference comment lines (`#:`): `612`
- `c-format` flagged entries: `238`
- `fuzzy` flags: none in this chunk

### 3. User-Facing Bash CLI/API Surface Documented Here

This chunk localizes synopsis/help content for a large set of builtins and shell constructs, including:
- Command builtins: `alias`, `unalias`, `bind`, `cd`, `pwd`, `command`, `declare`, `typeset`, `local`, `echo`, `enable`, `eval`, `getopts`, `exec`, `exit`, `logout`, `fc`, `fg`, `bg`, `hash`, `help`, `history`, `jobs`, `disown`, `kill`, `let`, `read`, `return`, `set`, `unset`, `export`, `readonly`, `shift`, `source`, `.`, `suspend`, `test`, `[`, `trap`, `type`, `ulimit`, `umask`, `wait`
- Compound syntax/reserved forms: `! PIPELINE`, `for`, arithmetic `for ((...))`, `select`, `time`, `case`, `if`, `while`, `until`, `coproc`, function definition, grouping `{ ...; }`, arithmetic `((...))`, conditional `[[...]]`
- Builtins with extended long-form help blocks in this chunk: `printf`, `complete`, `compgen`, `compopt`, `mapfile`, `readarray`, and start of `pushd`

These are not implemented here, but this file defines their localized strings shown to end-users via `help`/diagnostics.

## Control Flow And Behavioral Semantics Captured In Text

No executable control flow is implemented in PO data, but semantic contracts are embedded in help/diagnostic strings:
- Option-dependent behavior and exit-status rules for many builtins (e.g., `help`, `wait`, `jobs`, `set`, `printf`, completion-related builtins).
- Completion subsystem precedence and mode semantics (via `complete`/`compgen`/`compopt` help text).
- Array/read loop semantics for `mapfile`/`readarray` including callback quantum behavior and origin/index handling.
- Looping and conditional command forms (`for`, `while`, `until`, `case`, `if`) represented as user-visible grammar contracts.

For this repository research, these strings act as documentation/data inputs to shell UX rather than runtime branch logic.

## Dependencies And Integration Points

### 1. Source-Code Dependency Anchors (from `#:` references)

Entries in this chunk point into many Bash source files. Highest-frequency anchors in this range:
- `builtins.c` (dominant)
- `siglist.c`
- `variables.c`
- `builtins/common.c`
- `jobs.c`
- `subst.c`
- `parse.y`
- `expr.c`
- `shell.c`
- `execute_cmd.c`
- `error.c`
- plus several `builtins/*.def`, `redir.c`, `test.c`, and `lib/malloc/malloc.c`

Interpretation: this PO file aggregates translatable UI strings emitted by both builtin command handlers and core interpreter subsystems.

### 2. Toolchain/Runtime Dependencies

- GNU gettext ecosystem (`msgid`/`msgstr` catalog format, plural metadata).
- Bash build/runtime localization path that loads compiled MO/PO-derived messages.
- `c-format` entries depend on strict placeholder compatibility with runtime formatting calls in C code.

## Risks And Quality Concerns

1. Boundary truncation risk at chunk end
- Final entry is cut mid-translation (`pushd` help block), so single-chunk interpretation is incomplete. Any quality assessment of that entry requires chunk-2 continuation.

2. `c-format` placeholder integrity risk
- `238` entries are format-sensitive. If translator placeholders diverge from source specifiers, runtime diagnostics/help formatting can break or misrender.
- This chunk-level pass did not perform exhaustive placeholder-by-placeholder validation.

3. Translation freshness/version skew risk
- Header indicates `Project-Id-Version: bash-5.3-rc2` and a 2025 revision date. If source strings changed after POT generation, stale translations may exist until catalog refresh.

4. Human-language typo/consistency risk
- Large free-form help blocks increase chance of minor typographic or terminology inconsistencies in Bulgarian, affecting usability but not core execution.

## Unresolved Cross-Chunk References

- The entry beginning at `#: builtins.c:1876` (`pushd` long help text) is not complete in this chunk. Its `msgstr` continuation and completion must be resolved from `chunk-4ef144c93302-00002-of-00002`.
- Because of that cut, this chunk has `msgid`/`msgstr` count asymmetry (`604` vs `603`) that should normalize when both chunks are considered together.

## What Was Not Done

- No per-file merged report was generated.
- No modifications were made outside `Docs/researches/chunks/...` for this chunk output.
- No web/network research was used.

### Chunk 2: `chunk-4ef144c93302-00002-of-00002`

# Chunk Research Report

- Worker slot: 48
- Chunk id: `chunk-4ef144c93302-00002-of-00002`
- Source: `sources/base-system/bash/po/bg.po`
- Byte range: `262144-287219`

## Scope And Boundary Notes

- This chunk is a GNU gettext PO segment containing localized help text (`msgstr`) and English source strings (`msgid`) for Bash builtins.
- The first visible bytes begin mid-character/mid-string (rendered with `�`), so the opening entry is truncated at the chunk start.
- No executable code is defined here; this is localization data consumed by Bash at runtime/build-time.

## Visible Data Structures

- Repeating PO entry structure:
- Source reference comments: `#: builtins.c:<line>`
- `msgid` blocks: canonical English help text
- `msgstr` blocks: Bulgarian translations

Visible referenced source anchors in this range:
- `builtins.c:1910` (`popd` help)
- `builtins.c:1940` (`dirs` help)
- `builtins.c:1971` (`shopt` help)
- `builtins.c:1992` (`printf` help)
- `builtins.c:2028` (`complete` help)
- `builtins.c:2058` (`compgen` help)
- `builtins.c:2076` (`compopt` help)
- `builtins.c:2107` (`mapfile` help)
- `builtins.c:2143` (`readarray` synonym help)

## Visible APIs / CLI Contracts In This Chunk

The chunk documents user-facing interfaces for these builtins:

1. `popd`
- Removes directory stack entries.
- Option: `-n` (manipulate stack without `cd`).
- Arguments: `+N` (count from left), `-N` (count from right).
- Exit behavior: success unless invalid argument or directory change failure.

2. `dirs`
- Displays current directory stack.
- Options: `-c`, `-l`, `-p`, `-v`.
- Arguments: `+N`/`-N` index selectors.
- Exit behavior: success unless invalid option or runtime error.

3. `shopt`
- Sets/unsets shell options.
- Options: `-o`, `-p`, `-q`, `-s`, `-u`.
- Exit behavior depends on option validity and queried option state.

4. `printf` (Bash builtin extension docs)
- Supports standard C-like format specifiers.
- Bash-specific additions: `%b`, `%q`, `%Q`, `%(fmt)T`.
- Option: `-v var` assigns output to shell variable.
- Format reuse behavior and zero/null fallback semantics documented.

5. `complete`
- Defines programmable completion behavior by command/name.
- Options: `-p`, `-r`, `-D`, `-E`, `-I`.
- Priority semantics documented for uppercase mode selectors.

6. `compgen`
- Generates completion candidates.
- Optional `WORD` matching input.
- Option `-V VARNAME`: store results in indexed array variable.

7. `compopt`
- Modifies/displays completion options.
- Options: `-o option`, `-D`, `-E`, `-I`; `+o` disables.
- Operates on named completion specs or current generator context.

8. `mapfile`
- Reads lines into indexed array.
- Options: `-d`, `-n`, `-O`, `-s`, `-t`, `-u`, `-C`, `-c`.
- Default target variable: `MAPFILE`.
- `-C` callback invocation semantics and default quantum (`5000`) documented.
- Clears target array when no explicit origin is provided.

9. `readarray`
- Explicitly documented synonym for `mapfile`.

## Control Flow / Behavioral Semantics Captured By Text

- Directory-stack operations (`pushd`/`popd`/`dirs`) rely on stack position indexing from either side (`+N` vs `-N`).
- Completion flow includes mode precedence (`-D` > `-E` > `-I`) during candidate application.
- `compopt` context-sensitive behavior:
- With names: mutate predefined completion specs.
- Without names: must run inside currently executing completion function.
- `mapfile` staged read flow:
- Optional line skipping (`-s`) and bounded read (`-n`).
- Optional delimiter trimming (`-t`).
- Periodic callback execution controlled by `-C`/`-c`.
- Array reset unless origin override is supplied.

## Dependencies And Integration Points

- Primary code dependency references: `builtins.c` (line anchors listed above).
- Runtime subsystem dependencies implied by docs:
- Readline / programmable completion framework (`complete`, `compgen`, `compopt`).
- Shell variable subsystem including indexed arrays and readonly checks.
- C library formatting/time APIs: `printf(3)` and `strftime(3)` semantics mirrored by Bash builtin `printf`.

## Risks / Quality Observations In This Chunk

1. Chunk-boundary truncation risk
- Leading replacement character and partial opening sentence indicate this chunk does not start on a clean PO boundary. Any analysis of the first entry is incomplete without previous chunk context.

2. Potential translation drift in `printf` extension notation
- English `msgid` includes `%(fmt)T`, but Bulgarian `msgstr` line appears as `%(fmt)` (missing trailing `T` in the visible text). This may misdocument actual builtin syntax for Bulgarian users.

3. Minor localization wording/typography inconsistencies
- Mixed quote styles and at least one awkward phrase in Bulgarian text (e.g., likely typo-level phrasing) suggest possible editorial inconsistencies. Functional behavior is unaffected, but user comprehension may degrade.

4. Unicode symbol compatibility consideration
- Bulgarian translation uses Unicode bullet glyphs (`⁃`) inside `printf` help text. If downstream tools assume ASCII-only rendering, display issues are possible (environment-dependent).

## Unresolved Cross-Chunk References

- The truncated opening bytes imply a preceding PO entry continues from earlier chunk data; exact message key/source reference for that first partial line cannot be resolved from this range alone.
- No trailing truncation is evident at the end of this chunk for the `readarray` entry, but completeness of subsequent entries requires adjacent chunk verification.

## What Was Not Done

- No edits were made outside `Docs/researches/chunks/...`.
- No per-file merged report was produced (chunk-only output per contract).
