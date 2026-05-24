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
