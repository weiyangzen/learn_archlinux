### `sources/base-system/glibc/localedata/charmaps/JOHAB` (chunk 2/3, bytes 262144–524288)

- **Purpose**
  - This chunk is the core mapping table for JOHAB Hangul coverage: it maps Unicode code points (`<Uxxxx>`) to 2-byte encoded values (`/xNN/xNN`) with human-readable Hangul names.

- **Important symbols / format**
  - Entry format is consistent: `<U####> /x##/x## HANGUL ...`.
  - Includes both:
    - Modern Hangul syllables (e.g., `HANGUL SYLLABLE SYEO...`, `...SO...`, `...SSA...`, `...JA...`, `...HWA...`).
    - Compatibility Hangul letters (`<U3146>`..`<U314E>` seen in this chunk: SSANGSIOS, IEUNG, CIEUC, SSANGCIEUC, CHIEUCH, KHIEUKH, THIEUTH, PHIEUPH, HIEUH).
  - Byte lead ranges progress through `/xad` up to `/xd3` in this slice, with trail-byte grids (`x41`..`xfd`) arranged in patterned blocks.

- **Dependencies**
  - Depends on glibc `localedef`/charmap parser syntax being exact.
  - Consumed by locale/iconv generation paths that need JOHAB↔Unicode mappings.

- **Integration role**
  - Acts as authoritative data for conversion behavior in this encoding; any locale or conversion path referencing `JOHAB` ultimately depends on these rows for correctness.

- **Risks / quality concerns**
  - Very high sensitivity to single-line mistakes (wrong code point, wrong byte pair, duplicate/missing mapping).
  - Structural corruption risk is visible in chunk boundaries (starts mid-context with `LABLE SELT`, ends mid-entry), so full-file validation is required before judging syntax validity.
  - Manual maintenance is error-prone due to long repetitive combinatorial Hangul blocks.

- **Study notes**
  - Treat this as generated-style table data rather than handwritten logic.
  - For auditing, use automated checks for monotonic Unicode progression, duplicate byte targets, and missing expected syllable sequences.
  - Review alongside chunk 1/3 and 3/3 to confirm header/footer directives and full-table consistency.
