## CHUNK Notes: `sources/base-system/glibc/localedata/charmaps/GBK` (bytes 262144–524288)

### Purpose
This chunk is a large mid-section of the GBK charmap table, mapping Unicode code points to GBK byte sequences for CJK characters. It is data, not executable logic.

### Important symbols / configuration
- Repeating record format: `<UXXXX> /xHH/xHH <CJK>`
  - `<UXXXX>`: Unicode code point.
  - `/xHH/xHH`: GBK encoded byte pair.
  - `<CJK>`: character class tag used in the charmap.
- The chunk begins mid-stream (`f7 <CJK>` then `<U508D> /xb0/xf8 ...`), confirming this is a partial view, not a self-contained block.
- Byte ranges shown are mostly GBK double-byte zones (`0xB0..0xDD` lead-byte regions in this slice), with dense sequential mappings.

### Dependencies
- Consumed by glibc locale/charmap tooling (notably `localedef` path) that parses charmap syntax.
- Semantically depends on GBK standard mapping decisions and surrounding file sections (`CHARMAP` headers/terminators not visible in this chunk).

### Integration role
- Provides canonical Unicode↔GBK mapping data used during locale generation and encoding conversion behavior in GBK-based locales.
- Any downstream iconv/locale behavior for these code points relies on this table’s correctness.

### Risks
- Single-line mapping errors (wrong Unicode or wrong byte pair) can silently cause mojibake or conversion mismatches.
- Because this is a middle chunk, local integrity checks (duplicates/conflicts across full file, header/terminator correctness) cannot be validated here.
- Dense sequential regions are high-risk for off-by-one edits during manual maintenance.

### Study notes
- Treat this as authoritative mapping data; review should be automated (diff/validator), not manual spot edits.
- For future verification, check:
  1. uniqueness of byte-pair keys across full file,
  2. expected monotonic ordering within lead-byte blocks,
  3. round-trip conversion tests for sampled code points from this chunk.
