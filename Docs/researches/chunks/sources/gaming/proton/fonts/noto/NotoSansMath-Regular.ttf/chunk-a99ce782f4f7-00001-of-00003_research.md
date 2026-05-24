## Chunk Analysis — `sources/gaming/proton/fonts/noto/NotoSansMath-Regular.ttf` (bytes `0-262144`)

**Purpose**
- This is a binary TrueType/OpenType font asset (`.ttf`) for `NotoSansMath-Regular`, likely used to render math symbols/text in the Proton font bundle.

**Important Symbols / Configuration Seen in Chunk**
- SFNT table directory is present with key tables: `cmap`, `head`, `hhea`, `hmtx`, `maxp`, `name`, `OS/2`, `post`.
- TrueType outline + hinting tables are present: `glyf`, `loca`, `cvt `, `fpgm`, `prep`, `gasp`.
- OpenType layout/shaping tables are present: `GDEF`, `GPOS`, `GSUB`.
- `DSIG` is present.
- Large serialized mapping/metrics data appears in this chunk (likely parts of `cmap`/layout/metrics records).

**Dependencies**
- Runtime consumers are typical font engines/shapers (e.g., FreeType + HarfBuzz class tooling) that parse these tables.
- Any Proton/Wine text-rendering path that selects this font depends on valid table structure and metrics.

**Integration Role**
- Acts as a packaged static resource under Proton’s Noto font set.
- Provides fallback/primary glyph coverage and shaping behavior for math-related Unicode content in games/apps.

**Risks**
- Binary/opaque asset: hard to diff-review for semantic changes.
- Replacing or editing can silently alter glyph coverage, spacing, shaping, or hinting quality.
- Font parser robustness/security risk exists if file is malformed (general font attack surface).
- Licensing/provenance cannot be verified from this chunk alone.

**Study Notes**
- To continue analysis, dump tables with `ttx`, `otfinfo`, `fc-scan`, or `ftdump`.
- Focus next on `name` (metadata), `cmap` (coverage), and GSUB/GPOS behavior for math/script shaping.
- Since this is chunk 1/3, full coverage and metadata conclusions should wait for remaining chunks.
