### CHUNK: `sources/desktop/gtk/testsuite/gtk/compose/large` (bytes `262144-524288`)

**Purpose**
- This chunk is a large data table of Compose mappings: key sequence on the left, produced Unicode character on the right.
- It stress-tests broad Unicode coverage rather than algorithmic logic.

**Important symbols / configuration**
- Entry format is consistent: ``<Cancel> <k1> <k2> <k3> : "X"``.
- `Cancel` is the compose prefix in every shown line; suffix keys are mostly `0-9` and `a-z`.
- RHS is a single quoted UTF-8 character, spanning many blocks (arrows, braille, math symbols, CJK radicals, kana/katakana, hangul/jamo, Arabic presentation forms, fullwidth forms, supplementary-plane scripts, variation selectors).
- Ordering appears systematic by sequence and generally tracks increasing codepoint ranges.

**Dependencies**
- Depends on GTK compose-table parsing/lookup behavior (testsuite context).
- Requires correct UTF-8 handling for BMP and non-BMP characters.
- Depends on strict parser acceptance of Compose syntax (`<...>` tokens, `:` separator, quoted output).

**Integration role**
- Acts as a high-volume fixture for compose-table tests, validating parsing and mapping correctness across very large Unicode domains.
- This slice specifically covers mid/late ranges, including many compatibility and presentation forms plus supplementary-plane entries.

**Risks**
- High risk of invisible/ambiguous-character mistakes (`variation selectors`, `BOM/format chars`, similar glyphs).
- Manual edits are error-prone; a single malformed token or quote can invalidate many mappings.
- Non-ASCII and 4-byte UTF-8 entries make diffs/reviews fragile in non-Unicode-safe tooling.
- Presence of replacement-like glyphs (e.g., `�`) can hide encoding regressions.

**Study notes**
- Treat this as structured test data; avoid hand-editing where possible.
- Validate with tooling: syntax checks, duplicate-sequence detection, duplicate-output scans, UTF-8 validity scan, and monotonicity checks by sequence.
- For debugging, inspect with hex-aware tools to distinguish visually identical/invisible codepoints.
