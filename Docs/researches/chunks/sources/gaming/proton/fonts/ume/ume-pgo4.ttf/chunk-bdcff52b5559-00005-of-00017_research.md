### CHUNK Analysis: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `1048576–1310720`)

- **Purpose**: This is a mid-file binary slice of a TrueType font asset used under Proton’s font bundle (`ume` family), likely for in-game/UI text rendering fallback.
- **What this chunk contains**: The dump is mostly non-printable binary with repetitive opcode-like patterns, consistent with internal font table payload (glyph data/hinting/instructions), not human-readable source text.
- **Important symbols/config seen here**: No reliable high-level table tags or metadata keys are readable in this window; this chunk appears to be interior table content rather than table directory/header.
- **Dependencies**: Runtime consumption depends on font rendering stack components (typically FreeType/fontconfig and Proton/Wine text APIs), not code-level symbol linkage in this file itself.
- **Integration role**: Packaged as a static asset in Proton’s font set; selected by font fallback/matching logic when required glyph coverage is needed.
- **Risks**:
  - Any byte-level edit can corrupt checksums/table offsets and break font loading.
  - Binary assets are hard to review in text diffs; regressions may only appear at render time.
  - License/compliance risk if this file is redistributed/modified without tracking provenance.
- **Study notes**:
  - Use binary-safe font tooling (`ttx -l`, `ttx`, `otfinfo`, `ftdump`) to identify exact tables and validate structure.
  - Verify integrity with checksums/hash and load tests in a Proton/Wine environment.
  - Treat this as immutable unless you regenerate from trusted font tooling/source files.
