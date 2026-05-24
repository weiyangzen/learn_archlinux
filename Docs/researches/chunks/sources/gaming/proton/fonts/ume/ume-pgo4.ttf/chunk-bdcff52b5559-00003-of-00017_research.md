## `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (chunk `524288-786432`)
### Purpose
This chunk is raw TrueType binary data from the middle of the font file. It appears to be table payload (likely glyph/program/metrics data), not human-readable metadata.

### Important symbols/configuration
No stable textual symbols or config keys are visible in this slice.  
Observed structure is repeated binary record-like patterns and control-byte blocks, consistent with compiled font tables rather than source text.

### Dependencies
This data is consumed by the font stack (e.g., FreeType and shaping/rendering layers used by Proton/Wine paths).  
The chunk has no standalone meaning; correctness depends on global TTF table directory, offsets, and checksums elsewhere in the file.

### Integration role
In Proton font packaging, this chunk likely contributes runtime glyph rendering/fallback behavior (shape/outline/hint/metrics data), not app logic.

### Risks
- Any byte corruption can invalidate table offsets/checksums and break font loading.
- Malformed TTF content can trigger parser vulnerabilities in downstream font engines.
- Binary-only diffs here are hard to review manually; semantic change detection requires font tooling.

### Study notes
- Inspect full table map with `ttx -l ume-pgo4.ttf`.
- Dump likely heavy tables (`glyf`, `loca`, `cmap`, `hmtx`, `fpgm`, `prep`) to XML for meaningful diffing.
- Run sanitizers/validators (`ots-sanitize`, FreeType validators) after modifications.
- Track provenance/hash against known upstream font release before shipping.
