# Chunk Research: `sources/base-system/glibc/iconvdata/cns11643.c` (chunk-df89cbfc9464-00003-of-00010)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/cns11643.c`
- Byte range analyzed: `524288-786432` (exact slice only)
- Approximate file line coverage for this byte slice: `6706-9947`
- Analysis is strictly limited to text visible in this chunk.

## High-level Summary
- This chunk is static mapping data only (no compiled runtime logic).
- It spans three table regions:
  1. Tail of `__cns11643l5_to_ucs4_tab` (table opened in previous chunk, closed here).
  2. Full `__cns11643l6_to_ucs4_tab` definition.
  3. Beginning of `__cns11643l7_to_ucs4_tab` (continues past chunk end).
- Two generator-comment blocks are included (for plane 6 and plane 7 table regeneration).

## Visible APIs / Symbols
Visible data symbols in this slice:
- `const uint32_t __cns11643l6_to_ucs4_tab[]` at file line `7657`
- `const uint32_t __cns11643l7_to_ucs4_tab[]` at file line `9282`

Visible structural boundaries:
- `__cns11643l5_to_ucs4_tab` closes at file line `7631`.
- `__cns11643l6_to_ucs4_tab` closes at file line `9256`.
- `__cns11643l7_to_ucs4_tab` is still open at chunk end.

## Config / Data Construction Metadata
Two embedded comment blocks document reproducible generation of designated initializers.

1. Plane-6 block (file lines `7633-7656`)
- Input filter: `grep -E '^0x6' CNS11643.TXT`
- Normalization base: `local($c)=hex($cns)-0x62121;`
- Packed index formula: `int($c / 256) * 94 + ($c & 0xff)`

2. Plane-7 block (file lines `9258-9281`)
- Input filter: `grep -E '^0x7' CNS11643.TXT`
- Normalization base: `local($c)=hex($cns)-0x72121;`
- Same packed index formula.

Interpretation: these tables are generated artifacts from CNS11643 source data; runtime conversion depends on these precomputed index-to-UCS4 mappings.

## Data Characteristics In This Chunk
Global stats for visible designated initializers:
- Total visible assignments: `12,735`
- Index domain visible in this slice: `0x0000..0x219a` (across multiple tables)
- Value distribution:
  - BMP (`< 0x10000`): `456`
  - Supplementary (`>= 0x20000`): `12,279`
  - In CJK compatibility ideograph range (`0x2F800..0x2FA1F`): `285`

Per-region stats:

1. Tail of `__cns11643l5_to_ucs4_tab` (file lines `6706-7631`)
- Visible indices: `0x132b..0x219a`
- Visible assignments: `3,695`
- Observed missing index in visible span: `0x1f23`
- Note: chunk begins mid-list (first character is `,`), so declaration/opening is outside this slice.

2. `__cns11643l6_to_ucs4_tab` (file lines `7657-9256`, complete in this chunk)
- Visible indices: `0x0000..0x18f3`
- Assignments: `6,386`
- Observed missing indices in range: `0x034e`, `0x15b8`
- Despite the comment text claiming “no hole,” this concrete initializer list is sparse at those points (default-zero fill for missing designators in C semantics).

3. `__cns11643l7_to_ucs4_tab` head (file lines `9282-9947`, partial)
- Visible complete indices: `0x0000..0x0a5e`
- Visible assignments: `2,654`
- Observed missing index in visible range: `0x0423`
- Chunk ends mid-token after the `0x0a5e` area (`[0x0...`), so continuation is required from next chunk.

## Control Flow (Visible in This Chunk)
- No executable control flow is present in compiled C content.
- Content type is restricted to constant designated initializers and comments.
- Perl logic appears only inside comments as data-generation documentation, not runtime code.

## Dependencies
Intra-file dependencies:
- These tables are consumed by conversion/dispatch logic elsewhere in `cns11643.c` (outside this chunk).
- This chunk requires prior chunk context for the start of `__cns11643l5_to_ucs4_tab`.
- This chunk requires following chunk context for continuation/closure of `__cns11643l7_to_ucs4_tab` and later symbols.

Tooling/data provenance dependencies (commented):
- `CNS11643.TXT`
- `grep`, `awk`, `perl`
- The inline `tab.pl` transformation snippet

## Risks / Maintenance Concerns
- Boundary truncation risk:
  - Start and end of the slice cut through active initializers; isolated editing here can break adjacent table integrity.
- Sparse-initializer ambiguity:
  - Comment claims of compact/no-hole do not strictly match visible sparse designators; consumers must rely on actual compiled array semantics.
- Manual edit fragility:
  - High-volume numeric mappings are error-prone to hand-edit and difficult to review without automated checks.
- Regeneration drift risk:
  - If regeneration source/process (`CNS11643.TXT` + script logic) changes, mappings can drift silently.

## Unresolved Cross-Chunk References
- Opening declaration and early entries of `__cns11643l5_to_ucs4_tab` are in chunk `00002`.
- Remaining entries and closing brace for `__cns11643l7_to_ucs4_tab` are in chunk `00004`.
- Table-selection logic (which plane table is chosen for a given CNS code) is outside this slice and must be resolved in later chunks.
- Any reverse mapping tables and conversion-state/error handling are not visible here.

## Boundary Notes
- Chunk starts at file line `6706`, mid-entry within `__cns11643l5_to_ucs4_tab`.
- First major boundary: `__cns11643l5_to_ucs4_tab` closes (`7631`), then plane-6 generation comment and `__cns11643l6_to_ucs4_tab` begin.
- Second major boundary: `__cns11643l6_to_ucs4_tab` closes (`9256`), then plane-7 generation comment and `__cns11643l7_to_ucs4_tab` begin.
- Chunk ends at file line `9947`, inside `__cns11643l7_to_ucs4_tab`.
