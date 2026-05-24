### CHUNK Analysis — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `20447232-20709376`)

**Purpose**
- This file is part of Proton’s bundled CJK font assets; `OTC.SC` strongly indicates the Simplified Chinese face from a Source Han Sans OpenType Collection/CID workflow.

**What this chunk shows**
- The chunk is overwhelmingly binary/compressed-looking data with no stable human-readable PostScript/CID operators.
- No reliable symbol names, glyph names, or config keys are visible in this slice.
- Repeated non-ASCII byte patterns suggest we are inside font-program payload (likely glyph/charstring/index/table data), not metadata text.

**Important symbols/configuration (observable)**
- None confidently extractable from this chunk alone.
- If symbols are needed, they must be pulled from font tables (`name`, `cmap`, `OS/2`, `CFF/CFF2`) on the full file, not from this raw byte window.

**Dependencies**
- Runtime dependency chain is external to this blob: Proton/Wine font discovery + fontconfig + FreeType (or equivalent renderer).
- Locale/script fallback behavior depends on how this SC face is registered and prioritized among other CJK fonts.

**Integration role**
- Provides glyph coverage for Simplified Chinese UI/game text in Proton environments.
- Likely serves as a fallback/coverage font where game-provided fonts are incomplete.

**Risks**
- Binary asset corruption is hard to detect by eyeballing and can cause missing glyphs/tofu at runtime.
- Large binary assets are noisy in diffs/reviews and easy to duplicate accidentally.
- Potential licensing/compliance risk if provenance/versioning metadata is not tracked alongside the blob.

**Study notes / next verification steps**
- Validate full file with tooling (`file`, `fc-scan`, `otfinfo`, `fonttools/ttx`) to extract actual tables and naming.
- Check `cmap` and glyph coverage specifically for expected SC ranges.
- Add checksum/integrity verification in the asset pipeline to catch silent corruption.
