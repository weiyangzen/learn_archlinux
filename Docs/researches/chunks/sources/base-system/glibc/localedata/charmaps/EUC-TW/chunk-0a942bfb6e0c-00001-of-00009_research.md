## CHUNK Notes: `sources/base-system/glibc/localedata/charmaps/EUC-TW` (bytes 0-262144)

### Purpose
Defines a glibc `charmap` for the EUC-TW encoding: Unicode code points (`<Uxxxx>`) mapped to EUC-TW byte sequences (`/x..`). This data drives conversion/localization behavior for Traditional Chinese text in this legacy encoding.

### Important symbols and configuration
- Header config:
  - `<code_set_name> EUC-TW`
  - `<comment_char> %`
  - `<escape_char> /`
  - `<mb_cur_min> 1`, `<mb_cur_max> 4` (variable-width; up to 4 bytes)
- Mapping syntax:
  - `<Uxxxx> /x.. [/x.. ...] description`
- Visible mapping structure in this chunk:
  - 1-byte ASCII/control block (`U+0000`..`U+007F`).
  - Large 2-byte CNS 11643 Plane 1 block (many punctuation/symbol/fullwidth/Bopomofo/CJK entries).
  - A repeated “Plane 1 again” block using 4-byte sequences beginning `0x8E 0xA1 ...`, marked `%IRREVERSIBLE%`.

### Dependencies
- Consumed by glibc locale tooling (`localedef`) and char conversion paths (`iconv`/gconv tables derived from charmaps).
- Semantics depend on glibc charmap parser conventions (`%IRREVERSIBLE%`, `CHARMAP` sections, escape/comment chars).

### Integration role
- Foundational encoding table used when building/using EUC-TW locales.
- Supports both forward and reverse conversion behavior; `%IRREVERSIBLE%` entries indicate decode-only (or non-roundtrippable) mappings in reverse-map generation.

### Risks / caveats
- `%IRREVERSIBLE%` duplicated mappings can create non-bijective behavior (round-trip loss for some byte forms).
- Very large static map is error-prone for maintenance (duplication, accidental remaps, hard-to-spot drift).
- This chunk is partial/truncated (ends mid-entry), so full-plane coverage and final section closure cannot be validated from this view alone.

### Study notes
- Verify in later chunks:
  - completion of repeated/extended plane mappings,
  - whether additional CNS planes (beyond Plane 1) are present,
  - `END CHARMAP` and any aliases/metadata sections.
- If auditing conversion correctness, explicitly test round-trip cases for entries marked `%IRREVERSIBLE%` versus normal entries.
