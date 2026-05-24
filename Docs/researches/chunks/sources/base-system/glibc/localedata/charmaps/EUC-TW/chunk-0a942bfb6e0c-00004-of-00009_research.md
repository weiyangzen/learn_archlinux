## CHUNK Notes — `sources/base-system/glibc/localedata/charmaps/EUC-TW` (bytes `786432-1048576`)

- **Purpose**
  - This chunk is part of the EUC-TW charmap’s core mapping table: Unicode code points (`<U....>`) mapped to EUC-TW byte sequences (`/x..`), tagged as `<CJK>`.
  - It is data, not executable logic.

- **Important symbols/configuration visible here**
  - Mapping form: `<UXXXX>` or `<UXXXXXXXX>` → `/x..` byte sequence.
  - Many entries use 4-byte EUC-TW form beginning with `/x8e/...`, indicating CNS 11643 supplementary planes (non-plane-1 data).
  - This chunk crosses plane-byte regions (notably many `/x8e/xa3/...` entries, later `/x8e/xa4/...`), showing different CNS planes.
  - Presence of non-BMP and compatibility code points (for example `U0002F...`, `U00020...`, `U00024...`) indicates support for rare/extension Han characters.

- **Dependencies**
  - Consumed by glibc locale/charmap tooling (`localedef` charmap parser and generated locale data).
  - Indirectly used by conversion paths that rely on locale/charmap definitions for EUC-TW behavior.

- **Integration role**
  - Provides canonical byte↔Unicode mapping data needed for correct EUC-TW encoding/decoding and round-trip behavior in glibc locale infrastructure.
  - This chunk appears to be a dense mid/late segment focused on extended CJK inventory rather than ASCII/common punctuation.

- **Risks**
  - **Data integrity risk:** any wrong byte tuple or code point breaks conversion correctness.
  - **Round-trip risk:** duplicate or conflicting mappings can create ambiguous reverse conversion.
  - **Non-BMP handling risk:** tooling must correctly parse 8-hex Unicode forms.
  - **Chunk-boundary risk:** this excerpt starts/ends mid-stream (last line is truncated), so validation must be done against full file.

- **Study notes**
  - Verify mapping uniqueness across full file (both forward and reverse direction).
  - Confirm plane transition semantics around `/x8e/xa3` → `/x8e/xa4` against EUC-TW/CNS rules.
  - When reviewing adjacent chunks, track whether any code point appears multiple times with different byte sequences.
  - Check final assembled file for malformed lines introduced at chunk boundaries.
