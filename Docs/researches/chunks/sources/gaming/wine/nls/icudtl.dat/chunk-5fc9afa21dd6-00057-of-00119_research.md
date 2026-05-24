### CHUNK Research Notes — `sources/gaming/wine/nls/icudtl.dat` (bytes `14680064-14942208`)

**Purpose (from this chunk)**
- This region is binary ICU data, not source code, and appears to store **character-conversion tables** for legacy encodings.
- Strong evidence: repeated converter signatures and names like `cnvt` plus many IBM codepage resources (e.g., `ibm-943_P15A-2003`, `ibm-949_P11A-1999`, `ibm-9447_P100-2002`, `ibm-9448_X100-2005`, `ibm-9449_P100-2002`).

**Important symbols/configuration visible**
- `cnvt` blocks with Unicode copyright/license strings indicate ICU converter resource payloads.
- Numerous `ibm-*` identifiers suggest versioned mapping sets (`P100/P110/P120/P130`, etc.) for Japanese/Korean/CJK legacy codepages.
- Large repeated byte/index ranges and dense table-like segments indicate serialized state/mapping tables (likely multibyte decode/encode maps plus fallback metadata).

**Dependencies**
- These tables are usable only through ICU data loaders/conversion APIs (typically ICU `udata`/`ucnv`-style consumers).
- Runtime component must match expected ICU data format/version; this is opaque binary data, not self-describing at a high level.

**Integration role**
- In Wine’s `nls` context, this chunk likely supports Unicode interop with legacy Windows/IBM encodings used by apps/games.
- Practical role: decoding/encoding text resources, filenames, UI strings, and locale-sensitive text paths for East Asian legacy encodings.

**Risks**
- **Version skew risk:** binary data and ICU runtime mismatch can break conversions or load paths.
- **Auditability risk:** hard to review in diffs; silent mapping changes are easy to miss.
- **Behavior risk:** conversion differences (fallback/substitution mappings) can cause subtle text corruption.
- **Supply-chain/security risk:** malformed or tampered binary tables can stress parser/converter paths.

**Study notes**
- Best next inspection path is tooling, not manual hex reading: `icupkg -l`, `icuinfo`, `strings`, and converter-level dumps to enumerate exact resources and versions.
- Focus validation on high-impact encodings seen here: `ibm-943`, `ibm-949`, `ibm-9447/9448/9449`, `ibm-930/939/942`.
- For repository research, track whether this file is vendored as-is, regenerated, or patched, since provenance determines update/testing strategy.
