# Research: sources/base-system/glibc/localedata/charmaps/WINDOWS-31J

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/charmaps/WINDOWS-31J`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/WINDOWS-31J/chunk-f2bdae3d115e-00001-of-00002_research.md` |
| 2 | 262144-340047 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/WINDOWS-31J/chunk-f2bdae3d115e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f2bdae3d115e-00001-of-00002`

## CHUNK Research: `sources/base-system/glibc/localedata/charmaps/WINDOWS-31J` (bytes `0-262144`, chunk `1/2`)

### Purpose
Defines the glibc charmap for `WINDOWS-31J` (CP932 alias): mapping Unicode code points (`<UXXXX>`) to encoded byte sequences for locale/charset conversion.

### Important Symbols / Configuration
- Header config:
  - `<code_set_name> WINDOWS-31J`
  - `<comment_char> %`
  - `<escape_char> /`
  - `<mb_cur_min> 1`
  - `<mb_cur_max> 2`
- `CHARMAP` section format:  
  `Unicode -> byte sequence -> name/comment`
- Single-byte region includes ASCII controls/printables (`0x00-0x7F`) and halfwidth katakana block (`0xA1-0xDF`).
- Double-byte region includes Japanese punctuation/kana/kanji plus extended symbol blocks (Greek, Cyrillic, box drawing, circled numbers, etc.).
- `%IRREVERSIBLE%` marks mappings that are not safe for round-trip conversion.
- Includes CJK compatibility ideographs (`UFAxx`) and private-use mappings (`<UE000>` onward) to `0xF0..` lead-byte ranges.

### Dependencies
- Consumed by glibc locale tooling (`localedef` charmap parser).
- Used by locale definitions that reference this codeset to build LC_CTYPE conversion behavior.
- Interacts conceptually with CP932 expectations in userland conversion paths.

### Integration Role
This file is a core data table in `glibc/localedata/charmaps`; it is infrastructure, not application logic. It supplies canonical encoding mappings used when generating/installing locale data for this charset.

### Risks / Gotchas
- Non-bijective entries (`%IRREVERSIBLE%`) can cause data loss on encode/decode round trips.
- Vendor-specific/compatibility mappings (CJK compat + PUA) may differ from strict Shift_JIS assumptions.
- Syntax is strict; small edits can break charmap parsing.
- Byte-level collisions/duplicates are hard to spot manually in such a large hand-maintained table.
- This chunk ends mid-file (and mid-line at `<UE0E9 ...`), so correctness of closure (`END CHARMAP`, trailing ranges) is not verifiable from this chunk alone.

### Study Notes
- In chunk 2, verify completion of PUA ranges and presence/placement of `END CHARMAP`.
- Audit `%IRREVERSIBLE%` spans (notably `0xED/0xEE` regions) for intended one-way behavior.
- If editing, use scripted validation (detect duplicate byte keys / malformed lines) before rebuilding locales.

### Chunk 2: `chunk-f2bdae3d115e-00002-of-00002`

## CHUNK: `sources/base-system/glibc/localedata/charmaps/WINDOWS-31J` (00002/00002)

### Purpose
This chunk is the tail of the `WINDOWS-31J` charmap, defining byte-to-Unicode mappings for the high vendor-extension area and finalizing display width rules used by glibc locale tooling.

### Important symbols and configuration
- Large contiguous mappings of `<UE0EA>` through `<UE757>` to byte pairs `/xf1.. /xf9..`, all marked `<Private Use>`.
- Several `%IRREVERSIBLE%` entries (for example Roman numerals, symbols like `NUMERO SIGN`, `TELEPHONE SIGN`, `FULLWIDTH NOT SIGN`) indicate non-round-trip-safe conversions.
- Extended kanji/symbol zone mappings start at `/xfa/..` and continue through `/xfc/x4b`, including:
  - CJK ideographs (`<CJK>` placeholders).
  - CJK compatibility ideographs (`<UFA0E>...`, `<UF929>`, etc.).
- Terminators:
  - `END CHARMAP`
  - `WIDTH ... END WIDTH`
- Width rules in this chunk set double-width rendering (`2`) for:
  - broad CJK/fullwidth ranges,
  - private-use range `<UE000>...<UE757>`,
  - and additional extension ranges `<U2170>...<U9ED1>`.

### Dependencies
- Consumed by glibc `localedef`/charmap parser format (`<UXXXX> /xhh/xhh`, section delimiters).
- Semantically tied to Unicode code points, CJK compatibility blocks, and private-use areas.
- Affects conversion/runtime behavior in components using glibc charmap/iconv-style locale data.

### Integration role
- Supplies the Windows-31J extension table needed for interoperability with legacy Japanese encodings, especially vendor/private-use bytes.
- The `WIDTH` section influences terminal/UI column width behavior under locales built from this charmap.

### Risks
- Private-use mappings are implementation/vendor-specific and can break portability across systems/fonts.
- `%IRREVERSIBLE%` mappings can lose source-byte fidelity on reverse conversion.
- Width assumptions (`2`) for private-use and compatibility characters may mismatch some modern renderers/fonts, causing alignment issues.

### Study notes
- This is clearly a continuation chunk (starts mid-stream, ends file sections).
- The final width block is operationally important: it is not just metadata, it changes runtime display-width classification.
- For auditing behavior, focus on:
  - `%IRREVERSIBLE%` entries around `0xFA40+`,
  - private-use range `<UE000>...<UE757>`,
  - and where compatibility ideographs are intentionally preserved as separate code points.
