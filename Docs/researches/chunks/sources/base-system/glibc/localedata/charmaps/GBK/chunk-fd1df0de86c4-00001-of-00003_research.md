## `sources/base-system/glibc/localedata/charmaps/GBK` (chunk 1/3, bytes 0-262144)

**Purpose**
- Defines the GBK character map used by glibc locale tooling: mapping Unicode code points (`<U....>`) to GBK byte sequences (`/xHH` or `/xHH/xHH`).
- Establishes GBK as a mixed-width encoding (`<mb_cur_min> 1`, `<mb_cur_max> 2`).

**Important symbols/configuration**
- Header directives:
  - `<code_set_name> GBK`
  - `<mb_cur_max> 2`, `<mb_cur_min> 1`
  - `<comment_char> %`, `<escape_char> /`
- Alias/context comments indicate CP936/MS936/Windows-936 compatibility intent.
- Notable explicit compatibility note: `<U20AC> /x80` marked as Microsoft-added (not GBK 1.0 core).
- `CHARMAP` section format is consistent: Unicode scalar -> encoded bytes -> human-readable name/CJK marker.

**What this chunk contains**
- Full ASCII/control area mappings (`U+0000..U+007F`), plus Euro at `0x80`.
- Large double-byte CJK mapping ranges beginning at lead byte `0x81...`.
- Non-CJK symbol blocks in GBK extension space, including:
  - Fullwidth forms (`U+FFxx`)
  - Punctuation/math operators/arrows/box drawing
  - Hiragana/Katakana
  - Greek/Cyrillic
  - Bopomofo
  - Vertical presentation forms/small forms
- Beginning of GB2312-style Chinese character area (`0xB0A1...`) with mapped Han characters.
- Chunk ends mid-entry (`/xb0/x...`), so this is an incomplete structural view.

**Dependencies and integration role**
- Consumed by glibc `localedef`/localedata build flow when compiling locale definitions that reference GBK charmap.
- Depends on consistent Unicode code point notation and strict charmap syntax so locale compilation/parsing succeeds.
- Works as a core data source for byte<->character interpretation in GBK-based locale contexts (not standalone executable logic).

**Risks / correctness concerns**
- Any mapping error, duplicate byte mapping, or malformed line can break locale generation or produce incorrect conversions.
- CP936/GBK compatibility nuances (e.g., Euro at `0x80`) can create round-trip differences across systems.
- Because this chunk is partial, no conclusion can be made yet about end-of-file integrity (`END CHARMAP`, trailing validity, later ranges).

**Study notes**
- Mapping order is mostly by byte-sequence progression, useful for spotting gaps/collisions.
- Comments embed provenance hints (IBM/Unicode/Microsoft references), valuable for validating contentious mappings.
- For full review, continue with chunks 2/3 and 3/3 to verify completion, terminal markers, and any private-use/commented exceptions.
