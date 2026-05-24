### `sources/base-system/glibc/localedata/charmaps/EUC-TW` (chunk `chunk-0a942bfb6e0c-00008-of-00009`)

- **Purpose:** This chunk is a dense mapping table from Unicode code points (`<U...>`) to EUC-TW byte sequences (`/x..`), used by glibc locale/charmap machinery for encoding conversion.
- **What this slice contains:** Mostly rare/supplementary CJK mappings (many `U+20000+` entries), plus some BMP and compatibility ideographs (`U2F...`), all tagged `<CJK>`.
- **Important symbols/config:**
  - `<UXXXXXXXX>`: Unicode scalar key.
  - `/xNN...`: encoded EUC-TW byte bytes.
  - `<CJK>`: character class/tag in the charmap.
  - 4-byte EUC-TW forms beginning with `0x8E` dominate here, indicating CNS plane-extended encoding.
- **Notable structural signal in this chunk:** It transitions from `0x8E 0xA7 ...` mappings to `0x8E 0xAF ...` mappings (e.g., around `<U00020002> /x8e/xaf/xa1/xa1`), suggesting movement across CNS plane blocks within EUC-TW.
- **Dependencies:** Consumed by glibc `localedef`/charmap parsing and conversion paths (not standalone code). Downstream impact is in locale generation and iconv-style conversions.
- **Integration role:** This file is core data for Traditional Chinese legacy-encoding compatibility. It enables deterministic byte↔Unicode translation in the base system when `EUC-TW` is requested.
- **Risks:** High fragility for manual edits: off-by-one byte errors, duplicate mappings, broken round-trip behavior, or invalid plane-byte combinations can silently corrupt conversion results.
- **Study notes:** The table is encoding-order oriented (by byte blocks) rather than human-readable lexical order; verification should focus on parser acceptance, uniqueness/consistency checks, and round-trip conversion tests for sampled code points near plane-boundary transitions.
