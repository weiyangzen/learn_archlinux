## `sources/input/fcitx5/src/modules/unicode/charselectdata` (CHUNK `786432-1048576`)

- **Purpose**
  - This chunk is a serialized Unicode name payload used by Fcitx5’s Unicode/character-selection module.
  - It contains dense, NUL-separated character names spanning many supplementary-plane blocks (e.g., Bamum, Tangut components, Khitan small script, SignWriting, emoji, mathematical alphanumerics, playing cards, dominoes).

- **Important symbols/configuration observed**
  - Repeated leading control bytes before names (`\x01`, `\x02`, `\x04`, `\x13`, `\x1a`, `\x1e`, etc.) suggest compact per-entry metadata tags (likely character class/type/category), but exact semantics are not visible in this chunk alone.
  - Range sentinel names appear (e.g., `<Tangut Ideograph, First>` / `Last`, supplement range markers), indicating support for algorithmic/range-based Unicode naming in addition to explicit names.
  - Naming is canonical Unicode-style uppercase English, implying direct alignment with Unicode name tables rather than localized labels.

- **Dependencies**
  - Runtime dependency is the parser/loader in Fcitx5 Unicode module that understands this binary layout and tag scheme.
  - Data correctness depends on upstream Unicode data generation/versioning and rebuild tooling (not shown in this chunk).
  - Rendering depends on host fonts for rare scripts/symbol blocks.

- **Integration role**
  - Acts as a fast local lookup corpus for character browser/search features (name search, display labels, possibly category filtering).
  - Likely paired with separate codepoint index/offset tables elsewhere in the same file or adjacent assets.

- **Risks**
  - **Format fragility:** undocumented tag bytes make manual edits/error recovery risky.
  - **Version drift:** stale Unicode snapshot can miss newly encoded characters or naming corrections.
  - **Search/display edge cases:** very long and highly technical names (SignWriting, musical notation, mathematical alphabets) may stress UI filtering or sorting logic.
  - **Font coverage gaps:** many entries may show tofu on systems lacking specialized fonts.

- **Study notes**
  - Confirm tag-byte meaning by reading the unicode module loader/parser and earlier chunks containing header/index structures.
  - Verify generation provenance (Unicode version, build script) to assess update policy.
  - For QA, prioritize lookup/search tests on: range markers, combining marks, high-plane scripts, and emoji/symbol-heavy sections.
