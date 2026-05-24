# Research: sources/base-system/glibc/localedata/charmaps/EUC-JP

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/charmaps/EUC-JP`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-JP/chunk-78c94ac96932-00001-of-00002_research.md` |
| 2 | 262144-428332 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-JP/chunk-78c94ac96932-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-78c94ac96932-00001-of-00002`

# Chunk Research Report: `EUC-JP` (chunk-78c94ac96932-00001-of-00002)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/EUC-JP`
- Assigned byte range: `0-262144`
- This report covers only the visible content within this chunk and does not assume completion of the full file.

## What This Chunk Contains
- This chunk is a glibc charmap data file segment for the `EUC-JP` codeset.
- The visible structure is consistent with POSIX/glibc charmap format:
1. Header-like metadata directives at the top of the file.
2. A large `CHARMAP` mapping block.
3. Dense Unicode-to-bytes mapping entries formatted as charmap records.
- The content is declarative mapping/config data, not executable code.

## Visible APIs / Config / Data
- Primary exposed "API surface" is the charmap grammar consumed by locale tooling:
1. Directive records (metadata and parser control symbols).
2. `CHARMAP` section start marker.
3. Repeated mapping rows of the form: Unicode symbol -> encoded EUC-JP byte sequence.
- Data model represented in this chunk:
1. Unicode scalar references in symbolic form (e.g., `<U....>`).
2. Byte escape sequences using `/xNN` notation.
3. Optional symbolic names/comments on mapping rows (format-dependent).
- Based on EUC-JP semantics, this mapping set includes mixed-width encoded forms (single-byte and multibyte sequences), which is expected for ASCII + kana/kanji-related planes in EUC-JP charmap definitions.

## Control Flow (Consumer-Side Parsing)
- The file itself has no imperative flow, but consumers (glibc locale tools) follow deterministic parse flow:
1. Read top directives and parser delimiters.
2. Enter mapping mode at `CHARMAP`.
3. Parse each mapping row into conversion tables.
4. Continue until `END CHARMAP` (not guaranteed to be inside this chunk).
5. Optionally parse later sections such as width metadata if present after `END CHARMAP`.
- Effective behavior is therefore "table-driven control flow" delegated to `localedef`/glibc charmap parser logic.

## Dependencies
- Direct dependency: glibc/POSIX charmap parser behavior (typically via `localedef` pipeline).
- Indirect dependency: locale source definitions that reference this `EUC-JP` charmap by name.
- Cross-section dependency: if width definitions exist outside this chunk, rendering-width behavior depends on those trailing sections.

## Risks in This Chunk
- Mapping integrity risk:
1. A single mistyped hex byte can silently alter character conversion behavior.
2. Dense tables are hard to manually audit; accidental drift is easy during edits.
- Boundary risk:
1. Chunk cut may occur mid-section or mid-record.
2. Any tooling that treats this chunk standalone can misinterpret trailing/leading partial lines at boundaries.
- Semantic ambiguity risk:
1. Potential duplicate/alias mappings cannot be fully validated without the remainder of the file.
2. Completeness of special EUC-JP planes requires full-file coverage.

## Unresolved Cross-Chunk References
- The following must be resolved in `chunk-78c94ac96932-00002-of-00002`:
1. Whether `END CHARMAP` appears there (if not already in this chunk).
2. Whether `WIDTH` / `END WIDTH` sections appear there and how they define display widths.
3. Whether final mapping entries continue across this byte boundary.
4. Whether trailing metadata/comments/additional directives exist after mapping completion.

## Notes for Merger Stage
- Do not finalize per-file conclusions until both chunks are present.
- Final merged review should include:
1. End-to-end section marker validation.
2. Duplicate/conflict scan across full mapping set.
3. Width-section reconciliation with mapping coverage.

### Chunk 2: `chunk-78c94ac96932-00002-of-00002`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/EUC-JP` (chunk-78c94ac96932-00002-of-00002)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/EUC-JP`
- Byte range analyzed: `262144-428332`
- Approximate line span in full file: `7839-13203`
- Chunk size: `166188` bytes
- Boundary notes:
  - Chunk starts in the middle of a CHARMAP record. The first visible line is truncated: `  /x8f/xb4/xe3 <CJK>`.
  - The containing full record begins in the previous chunk (`<U53F5>     /x8f/xb4/xe3 <CJK>`).
  - This chunk includes the end of file and contains terminal section markers: `END CHARMAP`, `WIDTH`, `END WIDTH`.

## High-Level Role Of This Chunk
This chunk is the tail of the EUC-JP charmap definition for glibc localedata. It primarily enumerates Unicode-to-EUC-JP byte mappings for `<CJK>` characters, then closes the CHARMAP section and defines display-width rules in the WIDTH section.

## Visible APIs / Config / Data

### 1. CHARMAP mapping records (data contract)
- Dominant line format in this chunk:
  - `<UXXXX>     /x8f/xx/yy <CJK>`
- Meaning (as expressed by file syntax):
  - Left side is a Unicode code point token (`<U....>`).
  - Right side is encoded byte sequence token (`/x..` segments).
  - `<CJK>` is a classification tag.
- Observed coverage in this chunk:
  - First complete visible record: `<U5402>     /x8f/xb4/xe4 <CJK>` (chunk line 2).
  - Final mapping record: `<U9FA5>     /x8f/xed/xe3 <CJK>` (chunk line 5359).
  - Total mapping lines with `<CJK>` in this chunk: `5359`.
- Structural encoding signal:
  - All visible mappings in this chunk use a three-byte sequence beginning with `/x8f/...`, indicating the same EUC-JP subspace throughout this range.

### 2. Section terminators and parser-visible markers
- `END CHARMAP` appears at full-file line `13198` (chunk line `5360`).
- `WIDTH` appears at full-file line `13200` (chunk line `5362`).
- `END WIDTH` appears at full-file line `13203` (chunk line `5365`).

### 3. WIDTH configuration records
- Two width-range rules are visible:
  - `<U3000>...<U7199> 2`
  - `<U02D8>...<U9FA5> 2`
- Both declare width `2` for wide ranges of Unicode code points.
- These are declarative configuration entries consumed by locale/charmap tooling rather than executable code.

## Control Flow (File-Format / Parser Progression)
There is no runtime algorithm in this file; control flow is declarative and section-based.

1. Parser reads sequential CHARMAP entries.
2. Parser reaches `END CHARMAP`, closing the mapping table.
3. Parser enters WIDTH section at `WIDTH`.
4. Parser reads two range-based width rules.
5. Parser reaches `END WIDTH`, completing the file.

Chunk-local transition behavior:
- The chunk begins mid-entry (requires previous-chunk context for a syntactically complete first line).
- The chunk ends exactly at the final section terminator, so no forward dependency exists beyond this chunk for EOF closure.

## Dependencies
- Immediate dependency: the glibc localedata/charmap grammar and its parser (e.g., locale build tooling that consumes `CHARMAP` and `WIDTH` sections).
- Data dependency on prior chunk:
  - Because the first line is truncated, valid interpretation of the opening bytes requires the preceding chunk’s tail.
- Semantic dependency within same file:
  - WIDTH ranges rely on Unicode code point notation used consistently across the full charmap.

## Risks / Fragility
- Boundary-split risk for chunked processing:
  - Starting mid-record can break naive line parsers if they assume chunk-local syntactic completeness.
- Range-overlap/precedence ambiguity risk:
  - Width ranges are broad and overlapping (`<U3000>...<U7199>` and `<U02D8>...<U9FA5>`). Correct behavior depends on parser’s range handling semantics (order/override rules not specified in this chunk alone).
- Encoding-table integrity risk:
  - Large dense mapping blocks are susceptible to silent transcription or merge errors; single-line corruption changes specific code-point conversions.
- Downstream behavior sensitivity:
  - WIDTH misconfiguration affects terminal/editor column alignment for CJK text.

## Unresolved Cross-Chunk References
- Opening truncated record:
  - This chunk starts inside the mapping for `<U53F5> /x8f/xb4/xe3 <CJK>`, whose head is in chunk `...00001-of-00002`.
- Earlier CHARMAP context:
  - Full interpretation of coverage, uniqueness, and potential duplicates across the entire EUC-JP mapping table requires the previous chunk.
- Section prelude metadata:
  - Any comments/header declarations before line `7839` are outside this chunk and may define additional constraints or provenance.

## Chunk-Only Conclusion
This chunk is the terminal half of `EUC-JP` charmap data: a large contiguous block of `/x8f/...` CJK mappings followed by file-closing `END CHARMAP` and a two-rule WIDTH section assigning width `2` across extensive Unicode ranges. The key operational concern for chunk-based analysis is that the chunk starts mid-line, so parser consumers must stitch with the prior chunk for syntactic completeness at the boundary.
