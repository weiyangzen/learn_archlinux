# Research: sources/base-system/glibc/localedata/charmaps/EUC-KR

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/charmaps/EUC-KR`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-KR/chunk-c7bd3801009e-00001-of-00002_research.md` |
| 2 | 262144-314549 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-KR/chunk-c7bd3801009e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c7bd3801009e-00001-of-00002`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/EUC-KR` (chunk-c7bd3801009e-00001-of-00002)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/EUC-KR`
- Byte range analyzed: `0-262144`
- This report is strictly limited to content visible in this chunk.

## High-Level Purpose (from visible content)
- This chunk is the beginning of a glibc charmap definition for `EUC-KR`.
- It defines metadata (`<code_set_name>`, comment/escape chars, and multibyte bounds) and then a `CHARMAP` table mapping Unicode code points (`<U....>`) to encoded EUC-KR byte sequences (written with `/xNN` syntax).

## Visible Configuration / Data Schema
- Header directives at file start:
  - `<code_set_name> EUC-KR`
  - `<comment_char> %`
  - `<escape_char> /`
  - `<mb_cur_max> 2`
  - `<mb_cur_min> 1`
- Section start marker:
  - `CHARMAP`
- Comment-delimited subsections visible:
  - `% ASCII`
  - `% C1 area.`
  - `% KS C 5601-1992`
- Mapping record format (as seen):
  - `<UXXXX>     /xNN         DESCRIPTION`
  - `<UXXXX>     /xNN/xNN     DESCRIPTION`
- Descriptions include control character names for ASCII/C1 and `<CJK>` for KS C 5601 mappings.

## Visible APIs / Interfaces
- There are no callable functions/APIs in this artifact.
- The effective interface is data-driven: glibc localedef/charmap consumers parse this declarative file format.
- Contract exposed by this chunk:
  - Encoding name: `EUC-KR`
  - Valid character byte-width in this encoding: 1 or 2 bytes
  - Deterministic code point -> byte mapping lines

## Control Flow (Data Parsing Perspective)
- No imperative control flow exists in the file itself.
- Implied parser flow for this chunk:
  1. Read header directives.
  2. Enter `CHARMAP` section.
  3. Parse mapping rows sequentially.
  4. Continue until `END CHARMAP` (not present in this chunk).
- Therefore, this chunk is a prefix of a larger table and cannot independently close parsing.

## Observed Mapping Content in This Chunk
- Total complete mapping lines visible in chunk: `6698`
- One-byte mappings: `160`
  - Covers ASCII and C1 controls/characters in visible data.
- Two-byte mappings: `6538`
  - Labeled as `% KS C 5601-1992` and `<CJK>`.
- Two-byte trail-byte pattern observed:
  - Second byte spans `/xa1` through `/xfe` (94 values), consistent with 94-cell rows.
- Lead-byte distribution within visible chunk:
  - Includes single-byte leads (`00`..`9f`) for 1-byte entries.
  - For multibyte rows, lead bytes are visible from `a1` through `eb` with dense 94-entry rows.
  - `ec` is started but only partially present in this chunk.

## Dependencies (Visible/Implied)
- Format dependency:
  - glibc charmap syntax and parser expectations (header tokens, `CHARMAP` block, `/xNN` escapes).
- Data dependency:
  - KS C 5601-1992 code table content is embedded as static mappings.
- Cross-file/runtime dependency (implied, not shown here):
  - Locale build tooling (`localedef`) that consumes this charmap.

## Risks / Quality Concerns in This Chunk
- Chunk truncation risk:
  - The byte range ends mid-token with trailing fragment: `'<U4'`.
  - Parsing this chunk alone would fail because a mapping line is incomplete and `END CHARMAP` is absent.
- Validation risk if processed out of context:
  - Any tooling that treats this chunk as a full file may report syntax errors due to the hard cut.
- Semantics risk (limited):
  - Mapping correctness cannot be fully assessed until remaining chunk(s) confirm completion and potential duplicate/conflict checks across full file.

## Unresolved Cross-Chunk References
- The mapping entry that begins with `'<U4'` at the end of this chunk is incomplete and must be resolved by the next chunk.
- `CHARMAP` termination (`END CHARMAP`) is not present here and must appear later.
- Any post-`CHARMAP` sections (if present in full file) are not visible in this range.
- Final lead-byte coverage for the `% KS C 5601-1992` region is incomplete in this chunk (lead `ec` only begins here).

## Concrete Boundary Evidence
- Last complete line in this chunk:
  - `<U4E8C>     /xec/xa3     <CJK>`
- Trailing partial fragment after final newline:
  - `<U4`
- Presence checks in this chunk:
  - `CHARMAP`: present
  - `END CHARMAP`: not present

## Notes for Merger Stage
- This is a chunk-level report only; no per-file merged report is produced here.
- Merger should reconcile:
  - Completion of truncated final mapping line
  - Presence/location of `END CHARMAP`
  - Any additional sections beyond this chunk
  - Full-file consistency checks (duplicates, ordering, completeness)

### Chunk 2: `chunk-c7bd3801009e-00002-of-00002`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/EUC-KR` (chunk-c7bd3801009e-00002-of-00002)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/EUC-KR`
- Analyzed byte range: `262144-314549` (length `52,405` bytes)
- This report covers only visible content inside this chunk.

## High-Level Summary
- This chunk is the tail section of the EUC-KR charmap data.
- It contains:
  - The final portion of `CHARMAP` mappings (Unicode code points to EUC-KR two-byte codes).
  - `END CHARMAP` terminator.
  - A `WIDTH` section with one range rule.
  - `END WIDTH` terminator.
- The first visible line is truncated by chunk boundary, confirming cross-chunk continuity.

## Visible APIs / Config / Data Contracts

### 1. CHARMAP mapping entries
- Dominant line shape:
  - `<UXXXX>     /xHH/xHH     <CJK>`
  - `<UFXXX>     /xHH/xHH     <CJK>` (CJK compatibility/private-use style code points in this dataset)
- Semantics:
  - Left side: Unicode code point token used by glibc localedata charmap parser.
  - Middle: encoded EUC-KR byte sequence (`/x..` escaped byte literals, 2-byte pattern here).
  - Right side: symbolic character class tag `<CJK>`.
- Examples visible in this chunk:
  - `<U4F0A>     /xec/xa5     <CJK>`
  - `<UF9FD>     /xf2/xfa     <CJK>`
  - `<U8A70>     /xfd/xfe     <CJK>` (last full mapping line in chunk)

### 2. CHARMAP section terminator
- Exact marker present:
  - `END CHARMAP`
- Indicates parser transition from mapping table to following section(s).

### 3. WIDTH section
- Section markers present:
  - `WIDTH`
  - `END WIDTH`
- One range rule visible:
  - `<U3000>...<U8A70> 2`
- Semantics:
  - Assigns display width `2` to all Unicode code points in the inclusive range from `U+3000` to `U+8A70` for this locale/charmap context.

## Control Flow / Parsing Behavior (as implied by data format)
- File is declarative, but expected parser flow is sequential:
1. Continue reading `CHARMAP` entries until `END CHARMAP`.
2. Enter `WIDTH` section when marker `WIDTH` is encountered.
3. Apply width rules until `END WIDTH`.
- In this chunk specifically, there is no header or initial `CHARMAP` token; parser state must already be inside `CHARMAP` from previous bytes/chunk.

## Dependencies
- Primary dependency is glibc localedata charmap grammar/consumer, which expects:
  - Section markers (`CHARMAP`, `END CHARMAP`, `WIDTH`, `END WIDTH`).
  - Mapping token syntax (`<U....>`, `/x../x..`, class tag).
  - Width rule syntax (`<U....>...<U....> N`).
- This chunk depends on preceding chunk(s) for:
  - Initial section declaration (`CHARMAP`).
  - Earlier mapping entries and complete continuity at boundary.

## Risks / Data Quality Notes
- Boundary truncation at chunk start:
  - First visible line is malformed: `EE5>     /xec/xa4     <CJK>`.
  - This is not a source-file defect by itself; it is a chunk-splitting artifact where the left side of token was cut.
- Potential interpretation risk if chunk is consumed standalone:
  - Without prior chunk context, parser-like tooling would misread first line and miss `CHARMAP` opening marker.
- Width coverage observation:
  - Width range ends at `U+8A70`, which matches the last visible mapped code point in this chunk.
  - Any code points beyond that (if present elsewhere) are outside this visible width declaration and cannot be assessed from this chunk alone.

## Unresolved Cross-Chunk References
- Exact reconstruction of the first truncated mapping entry requires previous chunk (`chunk-c7bd3801009e-00001-of-00002`).
- Confirmation that `CHARMAP` opening marker exists and is syntactically valid must be taken from previous chunk.
- Full-file invariants (e.g., uniqueness of byte mappings, duplicate Unicode mappings, monotonic ordering across entire file) cannot be verified from this chunk alone.

## Concrete Extracted Facts
- Total lines in extracted chunk text: `1694`
- Full mapping-like lines detected in this chunk: `1688`
- Width range lines detected: `1`
- Section markers detected:
  - `END CHARMAP` at line `1690` of chunk text
  - `WIDTH` at line `1692`
  - `END WIDTH` at line `1694`
- First full mapping line in chunk: `<U4F0A>     /xec/xa5     <CJK>`
- Last full mapping line in chunk: `<U8A70>     /xfd/xfe     <CJK>`
