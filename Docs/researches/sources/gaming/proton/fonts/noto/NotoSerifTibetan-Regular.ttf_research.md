# Research: sources/gaming/proton/fonts/noto/NotoSerifTibetan-Regular.ttf

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/fonts/noto/NotoSerifTibetan-Regular.ttf`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/fonts/noto/NotoSerifTibetan-Regular.ttf/chunk-f0898c2b246d-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/proton/fonts/noto/NotoSerifTibetan-Regular.ttf/chunk-f0898c2b246d-00002-of-00003_research.md` |
| 3 | 524288-613292 | `Docs/researches/chunks/sources/gaming/proton/fonts/noto/NotoSerifTibetan-Regular.ttf/chunk-f0898c2b246d-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f0898c2b246d-00001-of-00003`

## CHUNK: `sources/gaming/proton/fonts/noto/NotoSerifTibetan-Regular.ttf` (bytes `0-262144`)

- **Purpose:** Binary OpenType/TrueType font asset (Tibetan serif regular face) intended for text rendering coverage in Proton’s bundled Noto font set.
- **Important symbols/configuration observed:**  
  `DSIG`, `GDEF`, `GPOS`, `GSUB`, `OS/2`, `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, and `GOOG` table tags are present in the sfnt directory.
- **What this implies technically:**  
  `glyf` + `loca` indicates TrueType outlines; `GSUB/GPOS/GDEF` indicates OpenType shaping support; `cmap` and metrics tables (`hhea/hmtx/OS/2`) drive glyph mapping and layout metrics.
- **Dependencies:**  
  Consumed by font engines/shapers in the Proton stack (e.g., FreeType/HarfBuzz via Wine/Linux font plumbing). Correct behavior depends on these table formats being valid.
- **Integration role in repo:**  
  Static runtime resource under `sources/gaming/proton/fonts/noto/`; likely used as a fallback/coverage font to avoid missing glyphs for Tibetan script in game/UI text paths.
- **Risks:**  
  Binary corruption (git filters/manual edits), table checksum/signature invalidation, or replacing with a variant that changes metrics/shaping can cause clipped text, fallback churn, or script-shaping regressions.
- **Study notes (next checks):**  
  Run `ttx -l`/`otfinfo` for full table metadata, `fc-scan` for exposed family/style fields, and `ots-sanitize` for structural validation. Since this is chunk `1/3`, full coverage/feature confirmation requires parsing the complete file, not raw chunk bytes alone.

### Chunk 2: `chunk-f0898c2b246d-00002-of-00003`

## CHUNK `chunk-f0898c2b246d-00002-of-00003`  
**Source:** `sources/gaming/proton/fonts/noto/NotoSerifTibetan-Regular.ttf` (bytes `262144-524288`)

### Purpose
This chunk is a mid-file slice of a TrueType/OpenType font and mainly shows:
- Tibetan glyph/program data (binary outlines/instructions).
- OpenType shaping-related glyph naming patterns.
- Human-readable metadata/license strings from the font `name`/related tables.

### Important symbols/configuration seen
- Font identity strings are present:
  - `Noto Serif Tibetan Regular`
  - version `2.101`
  - `NotoSerifTibetan-Regular`
- License text present:
  - SIL Open Font License 1.1 wording and URLs.
- Script/language/table hints visible:
  - `DFLT`, `latn`, `tibt`
  - feature tags like `abvm`, `blwm`, `dist`, `kern`, `mark`
- Glyph naming patterns indicate Tibetan shaping coverage:
  - Base Tibetan codepoints: `uni0F40`…`uni0F6C`
  - Subjoined forms: `uni0F90`…`uni0FBx`
  - Vowel/mark forms and many composed sequences like `uni0F620F920FB20F74`
  - Variant markers like `.2`, `.3`, `.left`, `.reversed`, `.narrow`

### Dependencies
At runtime this asset depends on platform text stack components (e.g., FreeType + HarfBuzz-class shaping) to interpret:
- GSUB/GPOS-style substitutions/positioning for Tibetan stacks and marks.
- Script-specific behavior for `tibt`.

### Integration role
In this repo path (`proton/fonts/noto`), this file is a packaged fallback/content font used by Proton/game runtime text rendering to ensure Tibetan text appears correctly and consistently.

### Risks
- Binary corruption risk: any byte-level edit can silently break outlines or shaping.
- Shaping regression risk if the file is subset/recompressed without preserving relevant OpenType tables/features.
- Licensing/compliance risk if OFL attribution text is stripped in redistribution workflows.

### Study notes
- This chunk is enough to confirm identity, license, and shaping complexity, but not full table structure.
- Next useful checks:
  - Parse full font with `ttx`/`fonttools` to list GSUB/GPOS lookups and script coverage.
  - Validate Tibetan shaping with `hb-shape` test strings before/after any packaging changes.

### Chunk 3: `chunk-f0898c2b246d-00003-of-00003`

### `sources/gaming/proton/fonts/noto/NotoSerifTibetan-Regular.ttf` (chunk `f0898c2b246d-00003-of-00003`)

- **Purpose**
  - Binary OpenType/TrueType font data for **Noto Serif Tibetan Regular**.
  - This chunk appears to be from the later part of the file and is dominated by layout/shaping lookup data rather than human-readable metadata.

- **Important symbols/configuration seen in chunk**
  - Script/language system tags are visible: `DFLT`, `latn`, `tibt`.
  - OpenType feature tags are visible: `abvs`, `blws`, `calt`, `ccmp` (and related shaping feature records).
  - Large blocks of offset/range records and repeated lookup-style entries strongly suggest **GSUB/GPOS/GDEF-style** shaping tables (coverage/class/lookup records).

- **Dependencies**
  - Not code-linked in the repo; consumed at runtime by font/rendering stack (typically FreeType + HarfBuzz/fontconfig path in Linux/Proton environments).
  - Correct behavior depends on shaping engine support for Tibetan script features.

- **Integration role**
  - Asset role: script coverage/fallback font for Tibetan text in the Proton font bundle.
  - Enables proper Tibetan glyph composition/positioning (stacking marks, substitutions/positioning rules) in game/UI text rendering.

- **Risks**
  - **Binary opacity**: hard to review in diffs; accidental corruption is easy to miss.
  - **Shaping regressions** if this file is replaced with a variant lacking equivalent Tibetan OpenType features.
  - **Security surface**: malformed font parsing can impact consumers (font parser vulnerabilities).
  - **Version/license drift** risk if vendored without clear provenance tracking.

- **Study notes**
  - For reliable inspection, decode with `fonttools/ttx` and inspect `GSUB`, `GPOS`, `GDEF`, `ScriptList`, `FeatureList`, and lookup subtables.
  - Validate runtime behavior with HarfBuzz (`hb-shape`) on Tibetan sample strings to confirm `abvs/blws/ccmp/calt` behavior.
  - Since this is only a chunk view, treat table-level conclusions as strong indicators, not full-file proof.
