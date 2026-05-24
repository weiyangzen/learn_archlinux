### `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `chunk-7f277aa2cc34-00001-of-00011`)

- **Purpose**
  - Canonical Unicode normalization conformance dataset (`NormalizationTest-17.0.0.txt`, dated **2025-06-30**), used to verify `NFC/NFD/NFKC/NFKD` behavior against Unicode-defined expected outputs.

- **Important symbols / configuration**
  - File format is semicolon-separated 5 columns: `source; NFC; NFD; NFKC; NFKD`.
  - Comment lines start with `#`.
  - Section markers: `@Part0` (“Specific cases”) and `@Part1` (“Character by character test”).
  - Conformance invariants are explicitly listed at top (idempotence and cross-form equivalence rules).

- **Dependencies**
  - Depends on Unicode Character Database semantics and normalization rules (header references UAX/UTR docs via TR44).
  - Consumed by a test parser/harness that must interpret hex code point sequences, comments, and section markers correctly.

- **Integration role**
  - Acts as golden test vectors for normalization implementation correctness.
  - Covers canonical composition/decomposition and compatibility mappings across many scripts and symbol blocks.

- **Risks / pitfalls**
  - Very large data volume: test runtime and parser performance/memory sensitivity.
  - Parsing fragility: strict semicolon column count, whitespace-separated code points, and marker/comment handling.
  - Version drift risk: Unicode updates can legitimately change expected mappings.
  - This chunk ends mid-record (`AC8C;...`), so chunk-local processing must not assume complete final line/context.

- **Study notes**
  - `@Part0` stresses edge cases: combining mark order, reorder classes, overlay marks (`0334`), ligatures, Hangul composition boundaries, and script-specific complexities (Hebrew, Arabic, Indic, Japanese).
  - `@Part1` systematically enumerates per-code-point mappings, heavily exercising compatibility decompositions (circled numbers, unit symbols, radicals, era names, Roman numerals, etc.).
  - High-value focus areas for review: canonical ordering, Hangul algorithmic decomposition/composition, and compatibility-only transformations in `NFKC/NFKD`.
