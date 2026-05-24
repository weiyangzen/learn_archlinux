# Research: sources/gaming/proton/fonts/noto/NotoSansSinhalaUI-Regular.ttf

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/fonts/noto/NotoSansSinhalaUI-Regular.ttf`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/fonts/noto/NotoSansSinhalaUI-Regular.ttf/chunk-536b3ebe04c6-00001-of-00002_research.md` |
| 2 | 262144-310252 | `Docs/researches/chunks/sources/gaming/proton/fonts/noto/NotoSansSinhalaUI-Regular.ttf/chunk-536b3ebe04c6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-536b3ebe04c6-00001-of-00002`

### CHUNK `chunk-536b3ebe04c6-00001-of-00002`  
**Source:** `sources/gaming/proton/fonts/noto/NotoSansSinhalaUI-Regular.ttf` (bytes `0-262144`)

**Purpose**
- This chunk is the start of a TrueType/OpenType font (`sfnt`) for **Noto Sans Sinhala UI Regular**.
- It appears intended to provide Sinhala-capable UI text rendering (likely fallback/system-style font behavior in Proton/Wine stacks).

**Important symbols / configuration seen**
- Core table directory is present: `GDEF`, `GPOS`, `GSUB`, `OS/2`, `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, plus hinting/program tables (`cvt `, `fpgm`, `prep`, `gasp`).
- Script/lang tags include `DFLT` and `sinh` (Sinhala shaping path).
- GPOS/GSUB feature tags visible include Indic/Sinhala shaping and positioning-style tags such as `abvm`, `curs`, `dist`, `kern`, `mark`, and GSUB-side tags including `abvs`, `blws`, `pres`, `psts`, `rphf`, `vatu` (and related entries).
- A `GOOG` marker appears in metadata area, consistent with Google/Noto build conventions.

**Dependencies**
- Requires a font rasterizer + shaper that understands OpenType layout tables (notably `GSUB/GPOS`), e.g. HarfBuzz + FreeType class of stack.
- Depends on Sinhala text shaping pipeline using the `sinh` script data.

**Integration role**
- Serves as a packaged binary font asset in Proton’s font set.
- Likely contributes Sinhala glyph coverage and correct script shaping for UI/text in games and launcher overlays when primary fonts lack Sinhala support.

**Risks**
- Binary-only asset: changes are hard to review semantically in normal diffs.
- `GSUB/GPOS` regressions can silently break Sinhala rendering (reordering/mark positioning/ligatures).
- Hinting/program table changes (`fpgm/prep/cvt`) can alter small-size readability.
- Chunk is partial; final naming/licensing/version metadata may be outside this slice.

**Study notes**
- For deeper validation, inspect with `ttx`/`otfinfo`/`hb-shape` to enumerate full feature lookups and test Sinhala sequences.
- Compare table checksums/offsets against the second chunk before concluding file integrity or version lineage.

### Chunk 2: `chunk-536b3ebe04c6-00002-of-00002`

## CHUNK Research Notes — `sources/gaming/proton/fonts/noto/NotoSansSinhalaUI-Regular.ttf` (bytes `262144-310252`)

### Purpose
This chunk is the tail section of a TrueType font binary for **Noto Sans Sinhala UI Regular**. It contains compiled font program data plus human-readable metadata and glyph naming data used for Sinhala script rendering.

### Important symbols / configuration found
- **Font identity metadata (`name` table content visible):**
  - Family/style: `Noto Sans Sinhala UI Regular`
  - Version: `2.002`
  - PostScript name: `NotoSansSinhalaUI-Regular`
- **Build/hinting metadata:**
  - Generated with `ttfautohint (v1.8)` and explicit flags (visible in string data), including script target `-D sinh`.
- **Licensing and ownership strings:**
  - Copyright Google (2016–2022)
  - Trademark notice for Noto
  - Designer attribution (Monotype / Jelle Bosma / Monotype Design Team)
  - SIL Open Font License 1.1 text and URL
- **Glyph and feature naming corpus:**
  - Extensive Sinhala-oriented glyph names (examples: `viramasinh`, `...vowelsign...`, `...halant...`, `...reph...`, `...touch...`)
  - ASCII punctuation/digits mapped with `.sinh` suffixed glyph names
  - Indicates rich shaping support for Sinhala consonant/vowel combinations and contextual forms.

### Dependencies
- Runtime shaping/rendering stack (outside file): typically **FreeType** + **HarfBuzz** + **fontconfig** (or equivalent).
- No code-level dependency inside repo; this is a static binary asset.

### Integration role
- Likely part of Proton’s bundled Noto fallback fonts for game/UI text.
- Provides Sinhala UI coverage so apps/games can render Sinhala script correctly when system fonts are missing/inadequate.

### Risks
- **Binary fragility:** manual edits can corrupt tables/checksums and make the font unloadable.
- **Licensing compliance:** redistribution/modification must preserve OFL requirements and naming/trademark constraints.
- **Shaping compatibility:** correct output depends on engine support for Sinhala OpenType behavior.
- **Security surface:** font parsing is historically sensitive; treat file provenance and updates carefully.

### Study notes
- Since this is a **chunked partial view**, table boundaries/checksum integrity cannot be confirmed from this excerpt alone.
- For deeper validation, inspect with:
  - `ttx -l NotoSansSinhalaUI-Regular.ttf`
  - `otfinfo -i NotoSansSinhalaUI-Regular.ttf`
  - `hb-shape` test strings for Sinhala conjunct/vowel behavior.
- If this repo tracks upstream assets, compare hash/version against official Noto releases before updates.
