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
