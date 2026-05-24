# Research: sources/base-system/glibc/localedata/charmaps/BIG5

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/charmaps/BIG5`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/BIG5/chunk-af3f9f9d69a7-00001-of-00002_research.md` |
| 2 | 262144-350855 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/BIG5/chunk-af3f9f9d69a7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-af3f9f9d69a7-00001-of-00002`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/BIG5` (chunk-af3f9f9d69a7-00001-of-00002)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/BIG5`
- Byte range analyzed: `0-262144` (inclusive start, exclusive end)
- Chunk size: `262,144` bytes
- Constraint note: Findings below are strictly from this chunk only.

## High-Level Role
This chunk contains the beginning and large middle portion of the GNU libc charmap definition for BIG5/CP950. It defines:
- charmap metadata/header directives,
- comments documenting provenance and caveats,
- the `CHARMAP` section start,
- a large set of Unicode-to-BIG5 byte mappings.

It does **not** include `END CHARMAP` within this byte range, so parsing/semantics complete only when chunk 2 is included.

## Visible Config/Data Surface

### Header directives (lines 1-5 in chunk-local line numbering)
- `<code_set_name> BIG5`
- `<mb_cur_max>  2`
- `<mb_cur_min>  1`
- `<comment_char> %`
- `<escape_char> /`

Implications:
- Declares variable-width multibyte encoding: min 1 byte, max 2 bytes.
- Comment syntax is `%...`.
- Byte escapes in mappings use `/xNN` form.

### Documentation comments (lines 6-23)
The comments state:
- CP950/BIG5 identity and version text (`0.92`),
- source mapping provenance,
- a list of irreversible mappings using `%IRREVERSIBLE%` marker notation,
- alias note (`BIG5-CP950`).

Observed typo-like artifacts in comments (`comercial`, `Aprhic`, `Irrevsible`) are documentary only; not executable semantics.

### CHARMAP section start and mapping table
- `CHARMAP` appears at line 24.
- Mapping lines begin line 25 and continue through end-of-chunk.
- `END CHARMAP` is not present in this chunk.

## Data Characteristics in This Chunk

### Quantitative summary
- Total split lines in chunk: `10,432`
- Class breakdown:
  - metadata lines: `5`
  - comment lines: `29`
  - blank lines: `1`
  - `CHARMAP` marker lines: `1`
  - mapping-like lines: `10,396` (strict non-`%IRREVERSIBLE%` regex)
- Chunk ends without trailing newline (`ends_with_newline=False`).

### Mapping coverage visible in chunk
- Earliest mapping:
  - `<U0000>  /x00  NULL (NUL)`
- ASCII/control block includes contiguous `/x00` through `/x7f` and also `/x80`:
  - `<U0080>  /x80  PADDING CHARACTER (PAD)`
- Transition to 2-byte BIG5-specific region starts at:
  - line 157: `<U3000>  /xa1/x40  IDEOGRAPHIC SPACE`
- Last complete-ish mapping at chunk boundary:
  - line 10432 begins `<U760A>  /xe2/xdf ...` but is truncated mid-comment token (`<C`).

### Encoding byte distribution (within visible mappings)
Using strict mapping extraction from this chunk:
- one-byte RHS entries: `129`
- two-byte RHS entries: `10,267`
- two-byte first-byte range currently seen: `a1` through `e2`
- first-byte bucket count observed: `66`
- last first-byte bucket (`e2`) is partial in this chunk, consistent with boundary cut.

### Irreversible marker usage seen in this chunk
- Two mapping entries explicitly prefixed with `%IRREVERSIBLE%` are present in this slice:
  - `%IRREVERSIBLE%<U5341>  /xa2/xcc`
  - `%IRREVERSIBLE%<U5345>  /xa2/xce`
- Additional irreversible items listed in comments (e.g., `/xf9/xe9` etc.) are not all visible in this chunk; some likely occur later (chunk 2).

## Control Flow / Parsing Semantics
This file is declarative data, not procedural code. Effective parse flow for this chunk is:
1. Read header directives (`code_set_name`, byte-width limits, comment/escape chars).
2. Ignore `%` comment lines.
3. Enter mapping mode at `CHARMAP`.
4. Parse mapping rows of form `<Uhhhh> /xNN` or `<Uhhhh> /xNN/xNN`, optionally prefixed by `%IRREVERSIBLE%`.
5. Continue until `END CHARMAP` (not reached in this chunk).

Because the chunk terminates mid-line and before `END CHARMAP`, this slice alone is intentionally non-self-contained for a full parser.

## Dependencies

### Internal/logical dependencies
- Depends on glibc localedef/charmap parser conventions for:
  - directive keys (`<code_set_name>`, `<mb_cur_max>`, etc.),
  - `%` comments,
  - `/xNN` escape interpretation,
  - `%IRREVERSIBLE%` marker behavior.

### External provenance dependencies (documented in comments)
- Mapping sources are declared in comments (Unicode vendor mapping and Aprhic table), but these are informational here and not runtime dependencies.

## Risks and Quality Notes
- **Chunk-boundary truncation:** Last line is cut (`<U760A> ... <C`), so any per-chunk parser must avoid assuming line completeness.
- **No terminator in chunk:** `END CHARMAP` absent; validators must defer completeness checks to merged file/chunk 2.
- **Potential irreversible mapping handling:** Consumers that ignore `%IRREVERSIBLE%` may lose round-trip fidelity metadata.
- **Human comment typos:** Non-functional, but can mislead automated provenance extraction if tooling expects exact spellings.

## Unresolved Cross-Chunk References
Items that must be confirmed in `chunk-af3f9f9d69a7-00002-of-00002`:
- Presence/location of `END CHARMAP`.
- Continuation/completion of the truncated mapping line for `<U760A> /xe2/xdf ...`.
- Remaining mappings for first-byte groups after the partial `e2` group.
- Additional `%IRREVERSIBLE%` mapping entries listed in header comments (not all visible here, especially `/xf9/xe9`..`/xf9/xfd`).
- Any trailing aliases/metadata beyond mapping body (if present in the file tail).

## Evidence Snapshots (chunk-local line numbers)
- Header directives: lines `1-5`
- `CHARMAP` start: line `24`
- ASCII/extended single-byte boundary: lines `152-157`
- `%IRREVERSIBLE%` mapping entries: lines `420` and `422`
- Chunk tail truncation: line `10432` ends with `... /xe2/xdf <C`

### Chunk 2: `chunk-af3f9f9d69a7-00002-of-00002`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/BIG5` (chunk-af3f9f9d69a7-00002-of-00002)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/BIG5`
- Byte range analyzed: `262144-350855`
- This chunk is the tail of the file and includes:
  - The end portion of `CHARMAP` entries.
  - `END CHARMAP`.
  - Entire `WIDTH` section and `END WIDTH`.
- Chunk starts mid-line (first visible token is `JK>`), so the first line is a truncated continuation from previous chunk.

## Visible APIs / Config / Data

### 1) CHARMAP entry format (data interface)
- Dominant line schema in this chunk:
  - `<UXXXX> /xHH/xHH <annotation>`
  - Optional irreversible flag prefix: `%IRREVERSIBLE%<UXXXX> ...`
- In-range counts:
  - `3642` mapping lines matching the above pattern.
  - `8` lines prefixed with `%IRREVERSIBLE%`.
- Effective code-point span visible in this chunk:
  - First full mapping line: `<U7614> /xe2/xe0 <CJK>`.
  - Last mapping line: `<U2593> /xf9/xfe DARK SHADE`.
- Byte-pair span visible in this chunk:
  - Starts at visible `/xe2/xe0`.
  - Ends at `/xf9/xfe`.

### 2) Character classes / annotations
- Most entries are tagged `<CJK>`.
- The final block includes non-CJK box-drawing and shading symbols with descriptive names, e.g. `BOX DRAWINGS ...`, `DARK SHADE`.

### 3) Irreversible mapping markers
- `%IRREVERSIBLE%` appears on specific box-drawing lines near file end.
- Semantics in glibc charmap context: these mappings are not guaranteed round-trip safe in reverse conversion.

### 4) Width table (display-width config)
- Width section exists and is complete in this chunk:
  - `WIDTH`
  - `<U3000>...<U2593> 2`
  - `END WIDTH`
- This config assigns width `2` to a contiguous code-point interval from `U+3000` through `U+2593`.

## Control Flow / Processing Semantics
- This is declarative data, not imperative code. Consumer behavior (localedef/iconv tooling) is typically:
1. Parse `CHARMAP` block line-by-line into Unicode ↔ encoded-byte associations.
2. Honor `%IRREVERSIBLE%` flags during reverse mapping decisions.
3. Stop charmap parsing at `END CHARMAP`.
4. Parse `WIDTH` block ranges and attach terminal/display width metadata.
5. Finalize at `END WIDTH`.

## Dependencies
- Internal structural dependency on earlier file content:
  - `CHARMAP` must have been opened before this chunk (opening token not in-range).
  - Initial truncated token `JK>` proves chunk boundary cuts through an existing logical line.
- External/tooling dependency:
  - glibc locale/charmap parser (`localedef` pipeline) must understand:
    - `<U...>` code-point notation,
    - `/xHH` byte notation,
    - `%IRREVERSIBLE%` markers,
    - `WIDTH` range syntax.

## Risks and Quality Notes
- Boundary truncation risk:
  - Because the chunk begins mid-line, this chunk alone cannot validate the immediately preceding mapping line integrity.
- Round-trip conversion risk:
  - `%IRREVERSIBLE%` entries indicate intentional asymmetry; reverse conversion may produce lossy or non-unique outcomes for those characters.
- Width overreach risk:
  - The wide range `<U3000>...<U2593> 2` is broad and includes many symbols; downstream rendering assumptions must match this locale definition.
- Data maintenance risk:
  - Large dense mapping tables are prone to unnoticed single-line mistakes; automated validation is important when editing.

## Unresolved Cross-Chunk References
- Opening of `CHARMAP` block is out of scope (must be confirmed in chunk `00001-of-00002`).
- The truncated preface (`JK>`) requires prior-byte context to reconstruct the full preceding line.
- Any duplicate/conflict analysis against earlier mappings requires first chunk data.

## Completion Notes
- Per-file merged report was **not** created (per worker contract).
- Only this chunk report file was added/updated.
