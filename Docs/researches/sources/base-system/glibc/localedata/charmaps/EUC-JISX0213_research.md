# Research: sources/base-system/glibc/localedata/charmaps/EUC-JISX0213

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/charmaps/EUC-JISX0213`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-JISX0213/chunk-a9ac4d342cbf-00001-of-00002_research.md` |
| 2 | 262144-381714 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/EUC-JISX0213/chunk-a9ac4d342cbf-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a9ac4d342cbf-00001-of-00002`

# Chunk Research: `sources/base-system/glibc/localedata/charmaps/EUC-JISX0213` (chunk-a9ac4d342cbf-00001-of-00002)

## Scope
- Analyzed byte range: `0-262144` only.
- Source file: `sources/base-system/glibc/localedata/charmaps/EUC-JISX0213`.
- Chunk size observed: `262144` bytes.
- Decoded lines in this chunk: `7631`.
- This chunk is incomplete and ends mid-record.

## Visible Structure and Data Model
The chunk is a POSIX/glibc charmap definition with two visible parts:

1. Header/config directives
- `<code_set_name> EUC-JISX0213`
- `<comment_char> %`
- `<escape_char> /`
- `<mb_cur_min> 1`
- `<mb_cur_max> 3`
- Comment metadata indicates authorship and timestamp:
  - `% Bruno Haible <bruno@clisp.org>, Gaspar Sinai, 2002`
  - `% Last changed: 2004-07-31`

2. `CHARMAP` table entries
- Starts at `CHARMAP` (visible in this chunk).
- Entry form is consistent with:
  - `<UXXXXXXXX> /xHH[/xHH[/xHH]] [annotation]`
- `annotation` is usually `<control>`, `<CJK>`, or a Unicode character name.

## Visible APIs / Interfaces
This file is data, not executable code, but it exposes an interface to glibc locale tooling:

- Directive API (consumed by locale/charmap parser):
  - `<code_set_name>`, `<comment_char>`, `<escape_char>`, `<mb_cur_min>`, `<mb_cur_max>`, `CHARMAP`.
- Mapping API:
  - Unicode scalar token (e.g., `<U5D82>`) -> encoded byte sequence using declared escape char `/` and hex escapes `xNN`.

Practical consumer behavior implied by this chunk:
- Supports 1-, 2-, and 3-byte sequences (`mb_cur_min=1`, `mb_cur_max=3`).
- The mapping is intended to be injective per direction in this visible section (no duplicates detected in chunk).

## Control Flow (Data-Driven Parsing Flow)
No procedural logic exists in-file, but parser-relevant flow visible from content is:

1. Read directives to configure parser behavior.
2. Enter `CHARMAP` mode.
3. Parse each mapping line until `END CHARMAP` (not visible in this chunk).
4. Build conversion tables for multibyte encoding/decoding.

Within this chunk, the mapping region transitions by byte-width blocks:
- 1-byte block begins with ASCII/control (`/x00`...`/x7f`).
- 2-byte block begins at line containing `/x8e/xa1` (halfwidth katakana region).
- 3-byte block begins at line containing `/x8f/xa1/xa1`.
- Later, another 2-byte block resumes at line containing `/xa1/xa1`.

Detected width transitions (line numbers in chunk-local decode):
- line 12: 1-byte
- line 140: 2-byte
- line 203: 3-byte
- line 2639: 2-byte

## Quantitative Summary of This Chunk
Parsed mapping entries in-range:
- Total valid entries: `7594`
- Invalid/truncated entries: `1` (final line)

Entry width distribution:
- 1-byte entries: `128`
- 2-byte entries: `5030`
- 3-byte entries: `2436`

Annotation distribution (top):
- `<CJK>`: `6221`
- `<control>`: `33`
- Remaining are named symbols/letters/etc. (mostly singletons)

Uniqueness checks within this chunk:
- Duplicate Unicode key with different byte seq: none detected
- Duplicate byte sequence mapped to multiple Unicode keys: none detected

## Key Visible Data Segments
- ASCII/control coverage is explicit from `<U0000>` through `<U007F>`.
- JIS X 0201 halfwidth-style area appears to start at `/x8e/xa1` with `<UFF61>`.
- Large CJK mapping runs occupy most of the chunk.
- 3-byte rows are clustered under first byte `/x8f`, consistent with EUC-JISX0213 extended planes.
- Near chunk end, entries are still in CJK block with byte prefixes around `/xd5/*` to `/xd6/*`.

## Dependencies
Inferred dependencies from format and location:
- glibc `localedata` charmap parser (used during locale generation, typically via `localedef`).
- Other locale definition files that reference this charmap by name (`EUC-JISX0213`) are external dependencies, not visible in this chunk.
- Runtime/iconv conversion behavior depends on generated locale/iconv data, which is downstream of this mapping table.

No direct code/module imports are present because this is declarative mapping data.

## Risks and Quality Concerns (Chunk-Local)
- Chunk truncation risk:
  - Last visible line is incomplete: `<U5DA2>` without byte sequence or annotation.
  - Any parser operating on this chunk alone would fail; full-file continuity is required.
- Validation scope risk:
  - Uniqueness and completeness checks here are limited to in-chunk data only.
  - Potential duplicates or conflicts could exist in chunk 2.
- Semantic correctness risk:
  - Historical timestamp (`2004-07-31`) suggests legacy maintenance; correctness against modern standards is not verifiable from this chunk alone.

## Unresolved Cross-Chunk References
These items require chunk 2 to resolve:
- Completion of truncated final record `<U5DA2> ...`.
- Presence/location of `END CHARMAP` terminator.
- Remaining mapping rows after line 7631 equivalent.
- Any late-file sections (aliases/comments/extra directives if present).
- File-global validation:
  - full duplicate scan across complete mapping,
  - total entry count for entire charmap,
  - final continuity of multi-byte block ranges.

## Worker Notes
- Per instructions, no web browsing was used.
- Analysis strictly covered the specified byte range.
- Only chunk output documentation path was created/modified.
- No per-file merged report was produced.

### Chunk 2: `chunk-a9ac4d342cbf-00002-of-00002`

# Chunk Research: EUC-JISX0213 (chunk-a9ac4d342cbf-00002-of-00002)

## Scope
- Source file: `sources/base-system/glibc/localedata/charmaps/EUC-JISX0213`
- Byte range analyzed: `262144-381714` (length `119570` bytes)
- Approximate source line span: `7631-11442`
- Slice starts mid-line: `True`
- Slice ends mid-line: `False`

## Visible APIs / Config / Data
- Data format is glibc charmap mapping entries of form `<UXXXX> /x..[/x..] ...` (Unicode code point to encoded byte sequence).
- Mapping entries visible in this chunk: `3786`.
- Unicode range covered by visible mappings: `U+3B22` to `U+FA6A`.
- Byte-sequence length distribution: `{2: 3786}` (keys are bytes per encoded character).
- Leading-byte distribution (top 12): `[('0xD7', 94), ('0xD8', 94), ('0xD9', 94), ('0xDA', 94), ('0xDB', 94), ('0xDC', 94), ('0xDD', 94), ('0xDE', 94), ('0xDF', 94), ('0xE0', 94), ('0xE1', 94), ('0xE2', 94)]`.
- Entries starting with `/x8F` (EUC-JISX0213 3-byte extension lead): `0`.
- Entries starting with `/x8E` (single-shift lead region): `0`.
- Entries starting with `/xA1`-`/xFE` (GL area two-byte lead): `3786`.
- `END CHARMAP` appears at chunk-relative line(s): `[3806]`.

## Control Flow / Structure
- This file section is predominantly declarative data; there is no executable control flow.
- Effective parser flow for consumers (`localedef`/charmap readers):
  1. Read mapping rows until `END CHARMAP` marker.
  2. Interpret any subsequent sections/directives that follow that marker (if present).
- Non-empty lines detected after `END CHARMAP`: `4`; this indicates additional metadata/sections are present in this chunk tail.

## Dependencies
- Depends on glibc charmap grammar and tooling that parses this format (notably `localedef`).
- Semantically depends on EUC-JISX0213 encoding rules (lead-byte classes, multi-byte mapping conventions).
- Upstream/downstream locale generation depends on this table correctness for Unicode-to-encoded conversions.

## Risks and Observations
- High density of hand-maintained mapping rows implies risk of transcription errors (wrong Unicode target or wrong byte tuple).
- This slice contains only 2-byte mapping rows; full-file handling may still require variable-length support in parsers if other chunks include additional planes/shifts.
- If duplicate encoded byte sequences map to different Unicode points (or vice versa), conversion ambiguity can occur; this chunk was not globally deduplicated across full file.
- Chunk boundary cuts through logical lines, so standalone chunk review cannot fully validate first/last visible records without adjacent bytes.
- Any trailing directives after `END CHARMAP` must be interpreted in full-file context to ensure no section truncation at file end.

## Unresolved Cross-Chunk References
- Because the slice starts at a non-line boundary, the very first visible record may be a continuation of a mapping line started in chunk 1.
- Global integrity checks require chunk 1:
  - uniqueness of Unicode code points across the entire mapping table,
  - uniqueness/conflict checks for encoded byte tuples,
  - confirmation of section headers that began before this slice.
- If post-`END CHARMAP` metadata is present, earlier chunk context may define related directives or comments explaining expected tail sections.

## Evidence Samples (Chunk-Relative)
### Head (first 12 lines as visible)
```text
0001:    /xd6/xd2     <CJK>
0002: <U5D9D>     /xd6/xd3     <CJK>
0003: <U5DAC>     /xd6/xd4     <CJK>
0004: <U5DAE>     /xd6/xd5     <CJK>
0005: <U5DBD>     /xd6/xd6     <CJK>
0006: <U5D90>     /xd6/xd7     <CJK>
0007: <U5DB7>     /xd6/xd8     <CJK>
0008: <U5DBC>     /xd6/xd9     <CJK>
0009: <U5DC9>     /xd6/xda     <CJK>
0010: <U5DCD>     /xd6/xdb     <CJK>
0011: <U5DD3>     /xd6/xdc     <CJK>
0012: <U5DD2>     /xd6/xdd     <CJK>
```

### Tail (last 20 lines as visible)
```text
3792: <U9EC3>     /xfe/xf1     <CJK>
3793: <U9ED1>     /xfe/xf2     <CJK>
3794: <U9F10>     /xfe/xf3     <CJK>
3795: <U9F39>     /xfe/xf4     <CJK>
3796: <U9F57>     /xfe/xf5     <CJK>
3797: <U9F90>     /xfe/xf6     <CJK>
3798: <U9F94>     /xfe/xf7     <CJK>
3799: <U9F97>     /xfe/xf8     <CJK>
3800: <U9FA2>     /xfe/xf9     <CJK>
3801: <U59F8>     /xfe/xfa     <CJK>
3802: <U5C5B>     /xfe/xfb     <CJK>
3803: <U5E77>     /xfe/xfc     <CJK>
3804: <U7626>     /xfe/xfd     <CJK>
3805: <U7E6B>     /xfe/xfe     <CJK>
3806: END CHARMAP
3807: 
3808: WIDTH
3809: <U3000>...<U7E6B>         2
3810: <U00020089>...<U0002A6B2> 2
3811: END WIDTH
```

### Sample `/x8F...` mappings
```text
(none visible in this slice)
```

### Sample `/x8E...` mappings
```text
(none visible in this slice)
```

## Worker Notes
- This report intentionally covers only the assigned byte range and does not produce a merged per-file report.
