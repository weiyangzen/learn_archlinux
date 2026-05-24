### `sources/base-system/glibc/localedata/cmn_TW.UTF-8.in` (chunk `00003/00010`)
**Purpose**
- This chunk is a large collation mapping table for Traditional Chinese locale data (`cmn_TW.UTF-8`), listing Han characters and related forms with explicit Unicode references and ordering keys.

**Important symbols / configuration visible here**
- Repeating record pattern:
  - `字 ; <UXXXX>` or `𠀀 ; <U000XXXXX> # <numeric-key>`
- The trailing numeric key in comments (for example `# 1234...`) appears to be the sort key/index used for ordering logic.
- Both BMP and supplementary-plane code points are present.
- Many variant forms appear together (traditional/simplified/compatibility/extension ideographs), often sharing nearby keys.

**Dependencies**
- Parsed by glibc locale tooling (`localedef`) using locale source syntax.
- Relies on UTF-8 charmap + Unicode code point correctness.
- Behavior depends on glibc collation engine (`LC_COLLATE` consumers like `strcoll`, `strxfrm`, locale-aware sort paths).

**Integration role**
- Feeds the generated locale archive entry for `cmn_TW.UTF-8`.
- Directly affects culturally expected character ordering in locale-aware operations across system/userland software using glibc locales.

**Risks**
- Very high maintenance risk if edited manually: one wrong code point or key can silently break ordering.
- Duplicate/near-duplicate keys may be intentional; accidental duplication would be hard to detect.
- Non-BMP entries increase risk of tooling/encoding mishandling if editors/scripts are not UTF-8 safe.
- Any mismatch between literal glyph and `<U...>` token can create subtle, hard-to-debug collation defects.

**Study notes**
- Treat this as generated/reference data first, hand-authored text second.
- Verify surrounding section headers in other chunks (likely `LC_COLLATE` boundaries) before changing semantics.
- If research continues, compare with sibling locale sources (for example other Chinese locales) to infer key design rules rather than guessing from this chunk alone.
