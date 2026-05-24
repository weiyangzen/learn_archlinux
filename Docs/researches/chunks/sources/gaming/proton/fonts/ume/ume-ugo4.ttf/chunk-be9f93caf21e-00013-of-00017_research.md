### CHUNK: `sources/gaming/proton/fonts/ume/ume-ugo4.ttf` (bytes `3145728-3407872`)

**Purpose (in this chunk)**
- Binary TrueType font payload; this region is not source text and appears to be dense glyph/program data.
- Given offset and density, this is likely part of large outline/hinting tables (commonly `glyf`/related data), not metadata/config text.

**Important symbols/configuration visible**
- No human-readable symbols, identifiers, or repo-level config keys are present in this slice.
- Repeating structured byte patterns suggest serialized glyph records/instructions rather than executable app code.

**Dependencies**
- Parsed at runtime by font stack components (typically FreeType/fontconfig/HarfBuzz and Proton/Wine text rendering path).
- Behavior depends on consumer parser correctness; this file is a data dependency, not a code dependency.

**Integration role**
- Serves as a bundled font asset under Proton’s font set (`ume` family), likely for CJK/JP text coverage in games/UI.
- Loaded indirectly by text rendering fallback and font matching.

**Risks**
- Any byte-level corruption here can cause missing glyphs, bad shaping, or full font load failure.
- Malformed font data can stress parser edge cases (historically a security-sensitive area in font engines).
- Binary blobs are hard to diff/review; accidental edits are high risk.

**Study notes**
- For meaningful inspection, use font tools instead of raw byte view: `ttx`, `otfinfo`, `ftdump`, `fc-scan`.
- If auditing integrity, verify checksums/table directory and compare hashes against known-good upstream font artifact.
- Treat this file as immutable asset unless replacing with a validated rebuilt/released font.
