## `sources/gaming/proton/fonts/noto/NotoSansMath-Regular.ttf` (chunk 3/3)

- **Purpose (from this chunk):** Tail section of a TrueType/OpenType math font asset. It contains dense glyph/program data plus metadata and layout tables needed for shaping/rendering mathematical symbols.
- **Important symbols/configuration observed:**
  - Name/license metadata: `Noto Sans Math Regular`, version `2.001`, Google/Monotype attribution, SIL OFL 1.1 text, trademark strings.
  - Massive glyph namespace list (`uniXXXX`, `u1Dxxx`, Greek, operators, arrows, integrals, mirrored variants like `.mir`), indicating broad Unicode math coverage.
  - OpenType feature/table markers visible in this chunk: `mark`, `mkmk`, `aalt`, `fwid`, `rtlm`, plus script/lang-system scaffolding (`DFLT` etc.).
- **Dependencies:** No code-level dependency in-file; this binary depends on an OpenType-capable text stack (e.g., FreeType/HarfBuzz/fontconfig/Wine text pipeline) to use its shaping features and glyph coverage.
- **Integration role in repo:** Vendored font resource under Proton/Noto path, likely used as a fallback or explicit math-capable font to improve symbol rendering consistency in games/tools running through Proton.
- **Risks / maintenance concerns:**
  - Binary diffs are opaque and large; hard to review manually.
  - License/compliance risk if attribution/OFL terms are not preserved when redistributed.
  - If substituted or stripped, math/operator/mirrored glyph behavior may regress.
  - Feature support varies by renderer; some advanced shaping behavior may be ignored in weaker stacks.
- **Study notes / follow-up:**
  - Parse with `ttx`/`otfinfo` to extract exact tables (`name`, `cmap`, `GSUB`, `GPOS`, `MATH`) for auditable text outputs.
  - Verify whether repository build/runtime explicitly selects this font or relies on fallback resolution.
  - Add checksum/version tracking in docs to detect silent font asset drift.
