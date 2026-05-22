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
