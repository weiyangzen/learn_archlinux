## Chunk Notes: `sources/input/fcitx5/src/modules/unicode/charselectdata` (bytes `2097152-2359296`)

- **Purpose (inferred from content):**
  - This chunk is part of a **binary, table-driven Unicode character dataset** for Fcitx5’s unicode/charselect module.
  - It appears to store search/index metadata rather than executable logic.

- **Important symbols / data structures visible in chunk:**
  - Long runs of fixed-width binary entries (likely IDs, offsets, range starts/ends, or record pointers).
  - NUL-separated Unicode block names such as `Basic Latin`, `CJK Unified Ideographs Extension B`, `Supplementary Private Use Area-B`, etc.
  - Higher-level grouping labels like `European Scripts`, `Mathematical Symbols`, `Emoji & Pictographs`, `Surrogates`, etc.
  - Large tail of CJK-focused lexicographic strings (English gloss + romanizations like pinyin and Cantonese readings), indicating per-character lookup/search annotations.

- **Dependencies / format coupling:**
  - Depends on a corresponding loader/parser in the unicode module that knows exact binary layout (endianness, field width, offsets).
  - Coupled to a specific Unicode data snapshot/version and likely a generator pipeline.
  - Uses embedded multilingual text content (UTF-8 + NUL-delimited blocks).

- **Integration role:**
  - Serves as runtime data backing for character browsing/search/filtering (by block/script/category/readings/meanings).
  - Enables fast lookup without parsing raw Unicode source files at runtime.

- **Risks / maintenance concerns:**
  - **High format fragility:** any manual binary edit can break offsets/index consistency.
  - **Version drift:** Unicode block/category updates can make this stale if not regenerated.
  - **Localization/search quality risk:** mixed-language glosses and romanization data can have normalization/consistency issues.
  - **Binary opacity:** difficult to review in PRs; corruption is hard to spot without validation tooling.

- **Study notes / next verification steps:**
  - Treat this as a **generated artifact**; locate the generator and schema definition before modifying.
  - Confirm loader expectations (record struct, index table layout, string pool offsets, magic/version fields).
  - Validate with tooling (`strings`, hex dump, and parser-side integrity checks) rather than manual inspection.
