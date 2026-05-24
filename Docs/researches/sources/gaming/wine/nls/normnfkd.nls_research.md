# Research: sources/gaming/wine/nls/normnfkd.nls

Source group: `group-020331-6dacb7a2c167`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/nls/normnfkc.nls`

- **Purpose**: Binary normalization data for **Unicode NFKC** (compatibility decomposition + canonical composition), used by Wine’s NLS layer to emulate Windows string normalization behavior.
- **Important observed structures**:
  - Starts with UTF-16LE-like identifier text: `normnfkc.nlp`.
  - Followed by compact binary control fields and many large lookup tables.
  - Visible embedded mapping text patterns (Roman numerals, parenthesized forms, compatibility variants), consistent with NFKC folding/composition data.
  - Repeated dense byte regions suggest trie/range tables and transformation programs rather than plain text.
- **Dependencies**: Consumed by Wine locale/normalization runtime (not standalone). Effectiveness depends on loader/parser that understands this `.nls/.nlp` binary format.
- **Integration role**: Core data asset for APIs that compare/search/normalize text in Windows-compatible ways; impacts filename handling, registry/string key equivalence, and game middleware behavior relying on Windows normalization rules.
- **Risks**:
  - Any corruption or mismatch can cause incorrect equality/comparison outcomes.
  - Divergence from Windows tables can create subtle compatibility bugs (input handling, account names, paths, anti-cheat edge cases).
  - Binary/generated format is hard to review in code review; accidental edits are high risk.
- **Study notes**:
  - Treat as generated artifact; avoid manual editing.
  - Verify via binary checksums and behavioral tests (NFKC roundtrip and known compatibility mappings).
  - For deeper research, locate the Wine loader and table generator/conversion pipeline for this format, then map header fields/table offsets formally.

---

### `sources/gaming/wine/nls/normnfkd.nls`

- **Purpose**: Binary normalization data for **Unicode NFKD** (compatibility decomposition without recomposition), paired with `normnfkc.nls`.
- **Important observed structures**:
  - Begins with UTF-16LE-like identifier `normnfkd.nlp`.
  - Similar binary table layout to the NFKC file, but control bytes differ (expected because algorithmic behavior differs).
  - Contains extensive compatibility mapping payloads (symbols, numbered/parenthesized forms, script variants), fitting NFKD decomposition tables.
- **Dependencies**: Same Wine NLS normalization engine and file-format parser as above.
- **Integration role**: Provides decomposition-only normalization path used by Windows-compatible APIs and internal text handling where NFKD semantics are required.
- **Risks**:
  - If NFKD/NFKC tables are from mismatched Unicode vintages, API outputs can disagree in hard-to-debug ways.
  - Incorrect table parsing can break decomposition length/ordering rules and downstream collation/search logic.
  - Binary churn obscures semantic diffs unless compared with specialized tooling.
- **Study notes**:
  - Validate jointly with NFKC because they must stay semantically aligned to the same Unicode dataset/version.
  - Use targeted corpus tests (compatibility characters, combining marks, normalization stability checks).
  - Prefer tooling that can decode this format into structured tables for reviewable diffs.

