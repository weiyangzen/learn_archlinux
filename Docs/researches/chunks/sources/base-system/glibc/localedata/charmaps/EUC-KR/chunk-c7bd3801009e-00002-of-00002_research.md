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
