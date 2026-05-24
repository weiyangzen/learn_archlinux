## CHUNK Notes — `sources/base-system/glibc/localedata/charmaps/EUC-TW` (chunk-0a942bfb6e0c-00005-of-00009)

### Purpose
This chunk is a mid-file slice of the EUC-TW charmap mapping table: Unicode code points (`<U...>`) to EUC-TW byte sequences (`/x..`). It is data-only (no control flow), used for character encoding conversion.

### Important symbols / configuration seen
- Mapping form: `<UXXXXXXXX> /x..(/x..){1,3} <CJK>`
- Frequent 4-byte EUC-TW form with SS2 lead byte: `/x8e/.../.../...`
- Plane-like second-byte segments are visible (notably `/xa4`, then `/xa5`, etc.), indicating movement across non-primary CNS planes.
- Mix of:
  - BMP Han code points (`<U3xxx>`, `<U4xxx>`, etc.)
  - Supplementary Han (`<U0002....>`)
  - Compatibility/special ideographs (`<U0002F...>`)
- Chunk begins and ends mid-line/table, so boundaries are partial.

### Dependencies
- Depends on glibc charmap syntax and localedef/iconv parsing rules.
- Semantically tied to CNS 11643/EUC-TW mapping data (multi-plane traditional Chinese repertoire).

### Integration role
- Feeds glibc locale/encoding infrastructure so EUC-TW text can be encoded/decoded to/from Unicode.
- Affects round-trip behavior for rare CJK ideographs, including supplementary-plane characters.

### Risks
- High regression risk from manual edits: one wrong byte or code point breaks conversions.
- Boundary truncation in chunk view can hide context (duplicate checks, sequence continuity).
- Potential silent issues:
  - duplicate byte sequences,
  - duplicate Unicode targets,
  - out-of-order or missing entries in plane ranges.
- Rare ideographs make testing coverage weak in typical app workloads.

### Study notes
- Cross-check surrounding chunks for `CHARMAP`/`END CHARMAP` context and continuity.
- Validate uniqueness and monotonicity with tooling (e.g., parse and detect collisions).
- Focus review on plane transitions (`/x8e/xa4/...` to `/x8e/xa5/...`) and truncated boundary lines.
