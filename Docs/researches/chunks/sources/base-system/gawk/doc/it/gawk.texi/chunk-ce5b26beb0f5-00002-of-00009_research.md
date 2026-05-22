# Chunk Research Report

- Worker slot: 64
- Chunk id: `chunk-ce5b26beb0f5-00002-of-00009`
- Source: `sources/base-system/gawk/doc/it/gawk.texi`
- Byte range: `262144-524288`
- Approx chunk-local lines: `1-6364`
- Scope note: analysis is strictly limited to this extracted byte range.

## 1) Coverage and structural map

This chunk spans a large, contiguous manual segment that includes:

- Tail of escape-sequence / regex-escaping discussion (chunk starts mid-section).
- Regular-expression chapters:
  - regex operators
  - interval-expression notes
  - non-greedy operators (POSIX 2024)
  - bracket expressions and character classes
  - dynamic regexes
  - GNU-only regex operators
  - case-insensitive matching (`IGNORECASE`)
  - regex engine selection (`MinRX` vs legacy GNU matchers)
  - regex summary
- Input chapter:
  - record splitting (`RS`, `RT`, `NR`, `FNR`)
  - field model (`$0`, `$1..$NF`, `NF`)
  - field splitting (`FS`, `FIELDWIDTHS`, `FPAT`, CSV mode)
  - `getline` (8 variants + side effects)
  - input timeout/retry controls (`PROCINFO[..., "READ_TIMEOUT"]`, `PROCINFO[..., "RETRY"]`)
  - handling directories on command line
  - input summary
- Output chapter:
  - `print`
  - output separators (`OFS`, `ORS`)
  - numeric output format (`OFMT`)
  - `printf` format letters/modifiers and examples
  - output redirection (`>`, `>>`, `|`, `|&`)
  - special filenames (`/dev/stdin`, `/dev/stdout`, `/dev/stderr`, `/dev/fd/N`, network pseudo-paths)
  - `close()` usage and return semantics
  - pipe buffering control (`PROCINFO[... , "BUFFERPIPE"]`)
- Chunk ends inside section `@node Continuazione dopo errori` (output error-continuation), so that section is incomplete in this chunk.

## 2) Visible APIs, config knobs, and data contracts

## 2.1 Regex and matching behavior

- Regex operators are documented, including greedy and non-greedy quantifiers.
- Non-greedy operators are introduced as POSIX 2024 ERE behavior by appending `?` to repetition operators (`*`, `+`, `?`, interval forms).
- GNU-specific regex operators documented:
  - `\s`, `\S`, `\w`, `\W`, `\<`, `\>`, `\y`, `\B`, ``\``` , `\'`.
- Backreferences are explicitly documented as unsupported in AWK ERE (with BusyBox caveat in dynamic regex context).
- Matching engine selector:
  - default: MinRX (from gawk 5.4.0)
  - fallback via env var: `GAWK_GNU_MATCHERS` to force old GNU `regex` + `dfa`
  - deprecation/removal of fallback is announced in text.

## 2.2 Record/field parsing controls

- Record controls:
  - `RS`: record separator (single char in standard AWK; regex in gawk extension)
  - `RT`: text matched by `RS` (gawk extension)
  - `NR`, `FNR`: total/current-file record counters
- Field controls:
  - `FS`: separator-driven field splitting
  - `FIELDWIDTHS`: fixed-width field specification
  - `FPAT`: content-based field regex
  - `NF`: field count
  - `$0`, `$1..$NF`: record and fields
- Introspection:
  - `PROCINFO["FS"]` indicates active field splitting mode (`"FS"`, `"FIELDWIDTHS"`, `"FPAT"`; and text also accounts for CSV / parser API paths).

## 2.3 CSV mode contract

- Enable with `-k` or `--csv`.
- Behavior changes in CSV mode:
  - record parsing ignores normal `RS` logic and instead scans CSV quoting/newline rules.
  - field parsing bypasses `FS`, `FIELDWIDTHS`, and `FPAT`.
  - `split(string, array)` with exactly 2 args uses CSV logic.
  - `PROCINFO["CSV"]` exists when CSV mode is enabled.
  - assigning `FS`, `FIELDWIDTHS`, `FPAT`, or `RS` under `--csv` emits warning.
- RFC 4180 is treated as authoritative by this documentation.
- CRLF normalization for CSV is documented (`\r\n` converted to `\n` in CSV processing path).

## 2.4 `getline` API surface

Documented return codes:

- `1`: record read
- `0`: EOF
- `-1`: error
- `-2`: retriable error path when `PROCINFO[input, "RETRY"] = 1` and `errno` is retryable

Documented variants (8 forms):

1. `getline`
2. `getline var`
3. `getline < file`
4. `getline var < file`
5. `command | getline`
6. `command | getline var`
7. `command |& getline` (gawk)
8. `command |& getline var` (gawk)

Documented side-effect matrix includes updates to subsets of: `$0`, `NF`, `NR`, `FNR`, `RT`, and destination variable.

Other knobs:

- `ERRNO` is set on read errors.
- `PROCINFO[input, "READ_TIMEOUT"]` in milliseconds for read timeout.
- env fallback: `GAWK_READ_TIMEOUT` if corresponding `PROCINFO` entry absent.
- `PROCINFO[input, "RETRY"] = 1` enables retryable I/O semantics.
- `--sandbox` disables `getline` input from files/pipes/coprocesses.

## 2.5 Output/format/redirection APIs

- `print` statement:
  - list output with field separator `OFS`, record separator `ORS`.
- `printf` statement:
  - explicit format control; no implicit newline.
  - `OFS`/`ORS` do not affect `printf`.
- Number formatting:
  - `OFMT` controls numeric formatting in `print` conversion path.
- Redirection forms:
  - `print ... > file`
  - `print ... >> file`
  - `print ... | command`
  - `print ... |& command` (coprocess; gawk extension)
- `close()`:
  - closes redirected file/pipe/coprocess endpoint.
  - two-arg form for coprocess half-close: second arg `"to"` or `"from"` (case-insensitive per prose).
  - returns `-1` for invalid/not-opened target or close errors; `ERRNO` set.
  - pipe/coprocess close return semantics (gawk >= 4.2): command-derived status values, including signal-encoded forms (documented table).
  - POSIX-mode caveat: only portable/limited interpretation of return values.
- Pipe buffering control:
  - global: `PROCINFO["BUFFERPIPE"]`
  - per-command: `PROCINFO[command, "BUFFERPIPE"]`
  - must be set before first write to corresponding pipe.

## 2.6 Special file/path conventions

- Standard stream aliases:
  - `/dev/stdin`, `/dev/stdout`, `/dev/stderr`
- Inherited FD access:
  - `/dev/fd/N`
- Network pseudo-filenames:
  - `/<net-type>/<protocol>/<local-port>/<remote-host>/<remote-port>`
  - net type: `inet`, `inet4`, `inet6`; protocol: `tcp`, `udp`
- Mode interactions:
  - POSIX/traditional modes disable some special-filename handling as documented.

## 3) Control flow and operational semantics (documented)

- Parsing pipeline described by the text:
  1. split input into records using `RS` (or CSV parser path)
  2. split record into fields using active mechanism (`FS`/`FIELDWIDTHS`/`FPAT`/CSV/parser API)
  3. evaluate rules and actions
- Mutability-driven recomputation:
  - assigning a field rebuilds `$0` using current `OFS`
  - assigning `$0` forces re-split using current `FS`
  - decrementing `NF` truncates fields and rebuilds `$0`
- `getline` introduces side-channel reads and can bypass normal main-input flow.
- `close()` is required for deterministic reuse/re-execution of same filename/command key and for releasing pipe/coprocess resources.
- Timeout/retry path adds non-fatal transient error handling loop capability (via `READ_TIMEOUT` + `RETRY`).

## 4) Dependencies and external touchpoints

- Runtime/environment dependencies:
  - POSIX mode/traditional mode flags change semantics.
  - locale affects character classes, case-folding behavior, and some formatting behavior.
  - C library `printf()` capabilities influence some format letters (`%a`, `%A`, `%F` portability notes).
  - OS file descriptor model and `/dev/*` paths.
  - network stack availability for special network paths.
- Environment variables:
  - `GAWK_GNU_MATCHERS`
  - `GAWK_READ_TIMEOUT`
- External standards/references mentioned in chunk:
  - POSIX (including 2024 regex updates)
  - RFC 4180 (CSV)
  - Unicode considerations

## 5) Risks, edge cases, and portability hazards documented here

- Regex portability/compatibility:
  - non-greedy quantifiers may change meaning of legacy patterns.
  - GNU-only regex operators are not portable.
  - mode switches (`--posix`, `--traditional`) alter operator behavior.
- Performance/stability:
  - nested/repeated interval expressions can cause extreme memory/stack/runtime behavior.
- `RS` pitfalls:
  - regex `RS` and `RT` are gawk-specific.
  - anchors (`^`, `$`) on `RS` can behave unexpectedly because input is treated as one long string.
  - `RS = "\0"` portability is explicitly warned against.
- CSV pitfalls:
  - FPAT-based CSV parsing has limitations (not fully robust for all CSV edge cases, esp. embedded newlines); `--csv` is preferred in supported versions.
- `getline` pitfalls:
  - operator precedence/parentheses ambiguities with concatenation and pipes.
  - side effects on `$0`/`NF`/`FILENAME` can surprise control flow.
  - old awk implementations may differ in side-effect evaluation order.
- Redirection/resource pitfalls:
  - not calling `close()` can leave zombie processes and open descriptors.
  - mixing `>` and `>>` for same target is warned as style/problematic pattern (`--lint` warning context).
  - closing `/dev/fd/N` (N>2) actually closes that inherited descriptor.

## 6) Unresolved or cross-chunk references

Chunk-internal text references sections/topics not fully present here or only referenced:

- `I/O bidirezionale`
- `Reti TCP/IP`
- `Analizzatori di input`
- `Variabili auto-assegnate`
- `Funzioni per stringhe`
- `Programma shortest-match`
- `Programma igawk`
- `Funzione readfile` / `Esempio di estensione Readfile`
- `Esempio di estensione Readdir`
- `Sommario di Output` and later output exercises

Boundary issues in this chunk:

- Start boundary: chunk begins mid-paragraph (escape sequence discussion), so predecessor chunk likely contains section header/context.
- End boundary: chunk ends inside `@section Abilitare continuazione dopo errori in output`; implementation details of that feature continue in next chunk.

