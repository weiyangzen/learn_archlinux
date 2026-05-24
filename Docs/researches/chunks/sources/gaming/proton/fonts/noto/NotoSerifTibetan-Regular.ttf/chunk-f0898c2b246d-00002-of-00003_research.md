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
