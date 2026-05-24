## CHUNK Notes — `sources/gaming/wine/nls/icudtl.dat` (bytes `15728640-15990784`)

### Purpose
This chunk is clearly **binary ICU data payload**, not source code. It appears to hold packed Unicode data tables used at runtime for text/locale operations (normalization/conversion/collation-like lookups).

### Important symbols / configuration visible
- Repeated ICU dataset labels:
  - `icu-internal-compound-d5`
  - `icu-internal-compound-d6`
  - `icu-internal-compound-d7`
  - `icu-internal-compound-s1`
  - `icu-internal-compound-s2`
  - `icu-internal-compound-s3`
  - `icu-internal-compound-t`
- Repeated marker: `cnvt`
- Embedded license text:
  - `Copyright (C) 2016 and later: Unicode, Inc. and others.`
  - `http://www.unicode.org/copyright.html`
- Dense numeric/index-like blocks and repeated byte patterns (`@...`, sequential codepoint-like ranges) indicate serialized trie/table structures.

### Dependencies
- Depends on an ICU-compatible runtime loader expecting this exact binary format/version.
- Any consumer in Wine stack that delegates Unicode logic to ICU data (case mapping, normalization, collation, script data, converters) is indirectly dependent on this file.

### Integration role
- Acts as a **runtime data bundle** for Unicode/locale behavior.
- Likely loaded as a shared data image rather than parsed as text/config; table names suggest this region is one of several internal compound sections in the larger `icudtl.dat`.

### Risks
- **Version coupling risk:** ICU library/data mismatch can cause subtle text bugs or loader failures.
- **Corruption sensitivity:** single-byte corruption may break lookups in non-obvious ways.
- **Auditability risk:** binary blob is hard to review/diff semantically in code review.
- **Supply-chain/update risk:** replacing this file without provenance checks can silently change Unicode behavior.

### Study notes
- Treat this as generated/vendor artifact; avoid manual editing.
- For deeper inspection, use ICU tooling (`icupkg`/ICU data dump tools) rather than hex dumps.
- Capture hash/version metadata when upgrading to make behavior changes traceable.
