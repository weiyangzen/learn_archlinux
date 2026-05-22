# Chunk Research: `sources/base-system/glibc/localedata/charmaps/CP949` (`chunk-c72e96b435df-00003-of-00003`)

## Scope
- Analyzed byte range: `524288-733536` only.
- Source file size observed locally: `733536` bytes.
- Chunk size observed: `209248` bytes.
- Chunk SHA-256: `0fb2730cdc78ccd2a4832d07624f9600480fe0fb31f68b010d5bbe04ff7127b2`.
- This report is intentionally limited to content visible in this chunk.

## High-level role
- This chunk completes the tail of the glibc `CP949` `CHARMAP` table and includes section terminators.
- It then contains a trailing `WIDTH` block that declares display width for a contiguous Unicode range.
- Content is declarative mapping/configuration data, not executable code.

## Visible APIs / config surface
The effective "API" here is glibc charmap syntax consumed by `localedef`-style tooling.

1. Mapping row grammar (dominant content)
- Form: `<UXXXX>     /xNN/xNN     DESCRIPTION`
- All complete mapping rows in this chunk are double-byte CP949 entries.

2. Section terminators/directives visible in this chunk
- `END CHARMAP`
- `WIDTH`
- `<UAC02>...<U8A70> 2`
- `END WIDTH`

3. Chunk-boundary artifact at start
- First visible line is a truncated suffix: `xac     HANGUL SYLLABLE JES`.
- Full line (from adjacent bytes/chunk context) is `<UC82F>     /xc1/xac     HANGUL SYLLABLE JES`.

## Data inventory (chunk-local)

### Structural counts
- Decoded lines in chunk: `5988`.
- Complete mapping rows matching canonical grammar: `5982`.
- Nonblank non-mapping lines: `5`.
  - 1 truncated row suffix at chunk start.
  - 4 section/directive lines near file end (`END CHARMAP`, `WIDTH`, width range, `END WIDTH`).

### Mapping uniqueness (within this chunk)
- Complete rows: `5982`.
- Unique encoded byte pairs: `5982` (no in-chunk duplicates).
- Unique Unicode code points: `5982` (no in-chunk duplicates).

### Byte-range coverage in this chunk
- Lead bytes present: `0xC1..0xFD`, excluding `0xC9` (`60` unique leads).
- Trail-byte span observed: `0x41..0xFE`.
- By lead-byte shape:
  - `0xC1` is partial (`82` rows, `0xAD..0xFE`) because chunk begins mid-run.
  - `0xC2..0xC5` are dense CP949-style blocks (`178` rows each).
  - `0xC6` has `112` rows (transition block).
  - `0xC7..0xFD` mostly regular `94`-row pages with trails `0xA1..0xFE`.

### Semantic composition in descriptions
- `HANGUL SYLLABLE ...`: `1094` rows.
- `<CJK>`: `4620` rows.
- `CJK COMPATIBILITY IDEOGRAPH-...`: `268` rows.

### Ordering behavior
- Byte-pair ordering is monotonic through this chunk (`0` byte-pair regressions).
- Unicode scalar ordering is not monotonic (`601` regressions), which is normal for vendor-codepage layout rather than Unicode-sorted tables.

## Control flow / processing semantics
- No executable control flow exists in this file segment.
- Consumer behavior is stateful parsing:
1. Continue reading `CHARMAP` rows until `END CHARMAP`.
2. Enter `WIDTH` section.
3. Apply width assignment `<UAC02>...<U8A70> 2`.
4. Terminate on `END WIDTH`.

- In this chunk, those terminators are present and close the file’s major sections.

## Dependencies

### Tooling/format dependencies
- Depends on glibc charmap parser semantics for:
  - `<U...>` symbolic Unicode codepoints.
  - `/xNN` escape-byte notation.
  - `CHARMAP` and `WIDTH` section handling.

### Cross-chunk/file dependencies
- Semantic interpretation of the `WIDTH` range start (`<UAC02>`) depends on earlier file context where this mapping range begins (visible in earlier chunks).
- The first physical line in this chunk is incomplete due byte slicing and depends on prior chunk bytes for exact reconstruction.

## Risks and fragility (from visible chunk)
1. Boundary truncation risk
- The first line is a chunk artifact and cannot be parsed standalone; any chunk-only parser must stitch boundaries.

2. Declarative data integrity risk
- Large dense tables are typo-sensitive; a one-byte edit alters encoding behavior without structural warnings.

3. Unicode-order assumption risk
- Unicode values are intentionally non-monotonic here; downstream tools that assume sorted Unicode would be brittle.

4. Width-range coupling risk
- `WIDTH` uses a broad range expression; accidental endpoint edits (`UAC02` or `U8A70`) would affect many characters at once.

## Unresolved cross-chunk references
Even though this is the last byte chunk, these items remain cross-chunk by nature:
1. Reconstructing the chunk-start truncated mapping line requires chunk `00002` context.
2. Interpreting the `WIDTH` range as whole-file intent requires chunk `00001` context where `<UAC02>` appears.
3. Whole-file duplicate/conflict validation should be done during final per-file reconciliation, not within a single chunk report.

## Evidence notes
- Global line span for this byte slice: approximately source lines `11205-17192`.
- `END CHARMAP` is visible at line `17188` (global), followed by `WIDTH` block lines `17190-17192`.
- Final mapping row before terminator is `<U8A70>     /xfd/xfe     <CJK>`.
