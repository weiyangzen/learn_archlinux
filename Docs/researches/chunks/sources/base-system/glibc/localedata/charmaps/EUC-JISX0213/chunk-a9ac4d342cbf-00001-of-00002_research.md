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
