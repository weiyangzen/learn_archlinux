# Chunk Research Report

## Scope
- Source: `sources/base-system/gawk/doc/it/gawk.texi`
- Chunk: `chunk-ce5b26beb0f5-00004-of-00009`
- Byte range: `786432-1048576`
- Nature of content: Italian GNU `gawk` manual text (language semantics + library examples), not engine implementation code.

## High-Level Coverage In This Chunk
- Array behavior deep dive: sorted traversal, numeric/string indices, uninitialized index pitfalls, `delete`, multidimensional access, and arrays-of-arrays.
- Built-in functions chapter: boolean, numeric, string, I/O, time, bitwise, type/introspection, i18n.
- User-defined function semantics: syntax, locals vs globals, pass-by-value/reference, recursion, return semantics, dynamic typing behaviors.
- Indirect function calls (`@` syntax) and constraints.
- Start of library chapter with multiple reusable functions (`mystrtonum`, `assert`, `round`, `cliff_rand`, `ord/chr`, `join`, `getlocaltime`, `readfile`, `shell_quote`, `isnumeric`, `tocsv`, file transition hooks, `rewind`).

## Visible APIs / Interfaces

### 1) Array ordering and traversal controls
- Global control variable: `PROCINFO["sorted_in"]`.
- Documented ordering modes in this chunk include:
  - `"@ind_num_asc"`, `"@ind_num_desc"`
  - `"@val_type_asc"`, `"@val_type_desc"`
  - `"@val_str_asc"`, `"@val_str_desc"`
  - `"@val_num_asc"`, `"@val_num_desc"`
  - Mentions `"@ind_str_asc"`, `"@ind_str_desc"` and default `"@unsorted"`
- Key behavior:
  - Traversal order is fixed before `for (i in array)` starts.
  - Changing `PROCINFO["sorted_in"]` inside loop does not affect current loop.
  - Can restore previous value by saving/reassigning.
  - Clearing behavior can be restored by setting empty string or deleting `PROCINFO["sorted_in"]`.

### 2) Array/index semantics APIs
- Membership check: `index in array`.
- Deletion APIs:
  - Single element: `delete array[idx]`
  - Whole array: `delete array`
  - Portable clear workaround: `split("", array)`
- Multidimensional emulation:
  - Composite index via `SUBSEP` and `split(composite, parts, SUBSEP)`.
- Arrays of arrays (`gawk` extension): nested index syntax like `a[1][2]`.
- Type check helper used for nested structures: `isarray(x)`.

### 3) Built-in function APIs described
- Boolean (`gawk`):
  - `mkbool(expr)`
- Numeric:
  - `atan2`, `cos`, `exp`, `int`, `intdiv0` (conditional build/doc section), `log`, `rand`, `sin`, `sqrt`, `srand`
- String:
  - `asort`, `asorti`, `gensub`, `gsub`, `index`, `length`, `match`, `patsplit`, `split`, `sprintf`, `strtonum`, `sub`, `substr`, `tolower`, `toupper`
- I/O:
  - `close(file [, how])`, `fflush([file])`, `system(cmd)`
- Time:
  - `mktime(spec [, utc_flag])`, `strftime([fmt [, ts [, utc]]])`, `systime()`
- Bitwise (`gawk`):
  - `and`, `or`, `xor`, `compl`, `lshift`, `rshift`
- Type introspection:
  - `isarray(x)`, `typeof(x)` returning: `array`, `regexp`, `number`, `number|bool`, `string`, `strnum`, `unassigned`, `untyped`
- Internationalization:
  - `bindtextdomain`, `dcgettext`, `dcngettext`

### 4) User-defined function language interfaces
- Definition syntax: `function name([params...]) { ... }`
- `func` abbreviation noted as non-portable in POSIX mode.
- No whitespace allowed between function name and `(` in calls.
- Local variables are represented as extra formal parameters.
- Passing semantics:
  - Scalars by value
  - Arrays by reference
- `return [expr]` behavior discussed (omitted expression effectively treated as empty string in practice).

### 5) Indirect call interface (`gawk` extension)
- Syntax: `@funcname(args...)` where variable/string resolves function name.
- Supports user-defined functions and (from specific versions onward) built-ins/extensions with limitations:
  - No regex constants in certain indirect built-in calls.
  - `sub`/`gsub` via indirect call only support two args (default target `$0`).
  - Built-ins with default `$0` generally need explicit argument.
  - Wrong arity checked at runtime for indirect built-in calls.

### 6) Library helper APIs introduced in this chunk
- `mystrtonum(str)`
- `assert(condizione, stringa)`
- `round(x)`
- `cliff_rand()` with `_cliff_seme` state
- `_ord_init()`, `ord(str)`, `chr(c)`
- `join(array, start, end, sep)`
- `getlocaltime(ora_array)`
- `readfile(file)`
- `shell_quote(s)`
- `isnumeric(x)`
- `tocsv(campi [, sep])`, `tocsv_rec([sep])`
- File transition helpers:
  - `beginfile()` / `endfile()` pattern via `ftrans.awk`
- `rewind()` (gawk-specific due `ARGIND` + `nextfile`)

## Configuration / Data / State Surfaces
- Core built-in variables referenced:
  - `PROCINFO["sorted_in"]`, `PROCINFO["strftime"]`
  - `CONVFMT`, `SUBSEP`, `IGNORECASE`, `RSTART`, `RLENGTH`
  - `FS`, `FPAT`, `RS`, `RT`, `OFS`, `FILENAME`, `FNR`, `NF`, `NR`
  - `ARGC`, `ARGV`, `ARGIND`, `SYMTAB`, `FUNCTAB`, `TEXTDOMAIN`
- CLI options materially changing behavior:
  - `--lint`, `--posix`, `--csv`, `--sandbox`, `-M`
- Data format surfaces:
  - CSV parsing/serialization behavior
  - Timestamp epoch semantics and `strftime` format tokens
  - Shell command strings (`system`, shell quoting)

## Control Flow Patterns Documented
- Array traversal loops (`for (i in a)`) with deterministic order chosen pre-loop.
- Recursive function examples (`rev`, `quicksort`).
- BEGIN/END control behavior and interaction with library `assert` END guard.
- Per-file lifecycle emulation:
  - `FNR == 1` to detect new file and call hooks.
  - `END` to close out last file.
- Stream/file control:
  - `close`, `fflush`, `system`, `nextfile`, `getline` patterns.
- Indirect dispatch pattern using function names from data.

## Dependencies and Coupling
- Strong coupling to `gawk` extensions throughout this chunk:
  - Arrays of arrays, `mkbool`, `typeof`, `isarray`, indirect calls, many library assumptions.
- Portability caveats explicitly called out across implementations (`BWK awk`, `mawk`, POSIX variants).
- OS/environment dependencies:
  - Shell availability for `system`
  - Paths like `/dev/stderr`, `/dev/stdout`
  - Locale/timezone environment impacts (`strftime`, numeric parsing locale)
- Build/runtime numeric backend differences:
  - MPFR / arbitrary precision mode (`-M`) changes bitwise outcomes.

## Risks / Edge Cases Highlighted
- Index conversion pitfalls:
  - Array indices are strings; `CONVFMT` changes can break membership lookup.
  - Uninitialized variable as index becomes `""`, not numeric `0`.
- Deletion/type pitfalls:
  - `delete array` clears elements but does not convert array to scalar.
- Substitution escaping complexity:
  - `sub`/`gsub`/`gensub` backslash and `&` handling is subtle and mode-dependent.
- Dynamic typing ambiguity:
  - Cross-implementation differences for untyped variables/params.
- Bitwise operation hazards:
  - Negative operands fatal in newer `gawk`; double precision truncation effects without `-M`.
- Indirect call runtime failures:
  - Arity and unsupported argument forms fail at runtime.
- File-hook emulation caveat:
  - `FNR==1` approach misses true empty files.
- `assert.awk` caveat:
  - Adds END logic; can alter input-reading behavior in BEGIN-only scripts unless explicitly exiting.

## Unresolved / Cross-Chunk References

### A) Inbound dependency from previous chunk
- This chunk starts mid-discussion of `PROCINFO["sorted_in"]` ordering modes; initial part of that table is in prior chunk.

### B) Forward references to sections likely outside this chunk
- Repeated `@pxref` / `@ref` targets not fully included here, e.g.:
  - `Funzioni di ordinamento di vettori`
  - `Visitare vettori`
  - `BEGINFILE/ENDFILE`
  - `Programmi di esempio`, `Programma wc`, `Programma alarm`
  - `Funzione getopt`, `Funzioni Passwd`, `Funzioni Group`
  - `Spazi-dei-nomi`, `Estensioni dinamiche`

### C) Hard chunk cutoff
- Chunk ends mid-sentence in `Funzione rewind` subsection (`"Occorre prestare attenzione quando si chiama @cod..."`), so final caution/details continue in next chunk.

## Notes for Merger Stage
- This report intentionally covers only the assigned byte range.
- Do not treat library chapter coverage as complete; many menu-listed subsections begin here but continue beyond this boundary.
