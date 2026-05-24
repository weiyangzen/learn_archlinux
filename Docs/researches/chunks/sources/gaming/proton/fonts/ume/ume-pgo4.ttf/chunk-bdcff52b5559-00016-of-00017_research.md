### Chunk Research Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `3932160-4194304`)

**Purpose**
- This is a late-file chunk of a large TrueType font (`.ttf`) used in Proton’s font bundle, likely for broad CJK glyph coverage (UME family).

**What this chunk appears to contain**
- Raw binary data with dense repeating byte patterns and no readable metadata/text.
- Based on offset (near file end) and entropy/pattern style, this is likely glyph-related payload (`glyf` and/or hint/program data), not naming/config tables.  
  - Inference only: exact table boundaries are not visible from this chunk alone.

**Important symbols/config in this chunk**
- No stable symbolic identifiers are present in this slice (no table tags like `name`, `OS/2`, `cmap` visible here).
- The repeated control-like byte structure is consistent with low-level font internals rather than human-authored config.

**Dependencies**
- Runtime consumers are font engines and stack components (e.g., FreeType/fontconfig/Wine/Proton text rendering path), not source-code link dependencies.

**Integration role**
- Provides rendered glyph outlines/behavior for game/UI text fallback in Proton environments, especially where CJK coverage is needed.

**Risks**
- Any byte-level corruption in this region can cause missing/broken glyphs, rendering artifacts, or font load failure.
- Binary diffs are hard to review; integrity and checksum validation are important.
- Licensing/compliance risk if redistributed without preserving required font license terms.

**Study notes**
- Map offset-to-table before deeper analysis (`ttx -l ume-pgo4.ttf` or `otfinfo -t`).
- Validate file integrity (`ftvalid`, FreeType load test, or checksum comparison).
- For behavior-level study, inspect `cmap`, `GSUB/GPOS`, and glyph coverage from full file context; this chunk alone is insufficient for semantic mapping.
