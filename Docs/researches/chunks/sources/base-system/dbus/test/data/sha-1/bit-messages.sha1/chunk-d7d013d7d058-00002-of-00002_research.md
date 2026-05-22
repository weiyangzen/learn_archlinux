# Chunk Research: `sources/base-system/dbus/test/data/sha-1/bit-messages.sha1`

## Chunk Metadata
- Worker slot: `40`
- Chunk id: `chunk-d7d013d7d058-00002-of-00002`
- Source path: `sources/base-system/dbus/test/data/sha-1/bit-messages.sha1`
- Byte range analyzed: `262144-276529`
- Scope limitation: findings below are derived only from this byte slice.

## Visible Format / Data API
This chunk is plaintext test-vector style data with a sentinel-driven grammar.

### Control tokens observed
- Record terminator: `^`
- Section boundary marker: `<D`
- Section start marker: `D>`
- Section title marker: `H>...<H`

### Section/title token observed in this chunk
- `H>SHS Type 3 Strings<H`

### Numeric record shape (observed)
- Dominant form is space-separated decimal integers across one or many lines.
- Large records appear to begin with a header-like prefix and then continue until `^`:
  - `<N> <flag> <payload...>`
- Observed header starts in this slice:
  - `643 0 ...`
  - `652 1 ...`
  - `670 0 ...`
  - `658 1 ...`
  - `649 1 ...`
  - In the Type 3 block: `40 1 ...`

## Control Flow (Inferred Parser Behavior)
No executable code is present here; this is data consumed by an external parser. Based on visible tokens, parser flow likely is:
1. Read numeric tokens until a terminator `^` closes a logical record.
2. Detect section/meta transitions on `<D`, `H>...<H`, and `D>`.
3. After `D>`, parse subsequent numeric records under the named section until next marker/EOF.

Observed sequence in this chunk:
1. Tail of a record from prior bytes, ending with `^`.
2. Repeating cycles of header-like start + payload + `^`.
3. Section transition sequence: `<D` -> `H>SHS Type 3 Strings<H` -> `D>`.
4. Short Type 3 record (`40 1 ...`) ending with `^`.
5. Final trailing `<D` marker before slice end.

## Dependencies
- This chunk depends on an external test harness/parser that understands:
  - mixed numeric and marker lines,
  - `^` as record terminator,
  - section delimiters (`<D`, `D>`, `H>...<H`).
- Path context suggests association with D-Bus SHA-1 test data, but semantics of each numeric field are not self-describing inside this slice.

## Risks / Fragility
- Boundary truncation at start: slice begins mid-record, so first visible numbers are not a full logical unit by themselves.
- Boundary truncation at end: slice ends immediately after `<D`, indicating an unfinished section/meta transition in-slice.
- Parser robustness risk: line-based parsing would be incorrect; structure is sentinel/token based.
- Field interpretation risk: values exceed byte range (e.g., up to `670`), so consumers assuming 8-bit bounds would fail.
- Marker confusion risk: `<D` and `D>` are visually similar and easy to mis-handle if parsing is not stateful.

## Unresolved Cross-Chunk References
- Opening context for the first visible record tail (ended by early `^`) exists in `chunk-d7d013d7d058-00001-of-00002`.
- Meaning of the final `<D` marker at this slice end requires full-file/end-of-file parser context.
- Exact semantics of header prefix fields (`N`, `flag`) are not derivable from this chunk alone.

## Concrete Anchors From This Slice
- Structural marker lines (slice-local line numbers):
  - `29`: terminator `^`
  - `59`: terminator `^`
  - `89`: terminator `^`
  - `120`: terminator `^`
  - `151`: terminator `^`
  - `182`: terminator `^`
  - `183`: `<D`
  - `185`: `H>SHS Type 3 Strings<H`
  - `186`: `D>`
  - `188`: terminator `^`
  - `189`: `<D`

## Chunk-Only Conclusion
Within bytes `262144-276529`, the file continues dense numeric test vectors framed by sentinel markers. The slice contains multiple complete large records, a visible transition into `SHS Type 3 Strings`, one short Type 3 record, and then a trailing `<D` marker whose completion is outside this slice.
