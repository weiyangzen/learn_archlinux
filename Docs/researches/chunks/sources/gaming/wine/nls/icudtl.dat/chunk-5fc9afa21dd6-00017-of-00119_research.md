### Chunk Notes: `sources/gaming/wine/nls/icudtl.dat` (bytes 4194304–4456448)

**Purpose**
- This chunk is binary ICU data (not executable code), mainly collation resources used for locale-aware sorting/search/comparison.
- It appears to contain precompiled Unicode collation tables and tailoring rules for multiple locales/variants.

**Important symbols / configuration seen in this chunk**
- Resource markers: `ResB`, `UCol`, `collations`, `Sequence`, `Version`, `%%CollationBin`.
- Collation modes/variants repeatedly present: `standard`, `search`, `phonebook`, `traditional`.
- Rule fragments visible in embedded text:
  - `normalization on`
  - `caseFirst upper`
  - `backwards 2`
  - `reorder Arab`, `reorder Grek`, `reorder Cyrl`, etc.
  - Locale imports like `[import hr]`, `[import und-u-co-search]`, `[import de-u-co-phonebk]`.
- Multiple locale-specific contractions/tailorings are visible (e.g., digraph handling and script-specific ordering rules).

**Dependencies**
- Consumed by ICU runtime collation APIs (e.g., `UCollator`/`UCol` resources).
- Upstream dependency is ICU/CLDR data compilation; this file is a packaged output artifact.

**Integration role**
- In Wine’s NLS path, this data enables Unicode-correct language sorting/search behavior without needing source `.txt` collation rules at runtime.
- It likely serves both generic (`und`) and locale-tailored collation behaviors used by apps running under Wine.

**Risks / failure modes**
- Binary corruption or version mismatch with ICU code can cause wrong sort order, broken search matching, or load failures.
- Tailoring errors can be subtle and locale-specific (hard to detect without targeted tests).
- Large opaque binary makes review/diffing difficult; regressions can slip in if replaced wholesale.

**Study notes**
- Treat as generated data, not hand-edited source.
- For analysis, use ICU tooling (`icupkg`, ICU data dump tools) plus targeted locale collation tests instead of raw byte inspection.
- Good next checks: identify exact ICU data version for this build and verify locale cases mentioned in this chunk (`search`, `phonebook`, script reorders).
