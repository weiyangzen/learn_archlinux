## Chunk Notes: `sources/desktop/gtk/testsuite/css/parser/keyframes-ordering.css` (chunk `00002-of-00002`)

### Purpose
This chunk is a large permutation corpus for CSS `@keyframes` ordering behavior in GTK’s CSS parser tests.  
It stresses how the parser handles:
- mixed key selectors (`from`, `to`, `12.5%`, `75%`)
- repeated key selectors within one keyframes block
- repeated property declarations at competing key points

### Important Symbols / Configuration
- Many `@keyframes` blocks (`achw` … `aeue` in this chunk).
- Properties alternate between:
- `border-width`
- `outline-width`
- Values are small fixed integers (`1px` … `5px`) to make ordering/override effects easy to detect.
- Selector combinations systematically vary, e.g.:
- duplicate `from`/`to`/`75%`/`12.5%`
- differing selector order in source text

### Dependencies
- Depends on GTK CSS parser support for CSS animations and keyframes syntax.
- Depends on parser test harness in `testsuite/css/parser` that likely validates parse/serialization/normalization output.
- This chunk itself has no runtime app dependency; it is test data.

### Integration Role
- Acts as exhaustive-ish fixture input for parser regression coverage.
- Likely paired with expected-output files or parser snapshot checks to ensure deterministic ordering/merging behavior across parser changes.

### Risks
- Very large, highly repetitive fixture is hard to review manually.
- If generated, missing generator metadata makes updates/error fixes fragile.
- Small parser behavior changes can cause broad fixture diffs, increasing test maintenance noise.
- Partial-chunk reading cannot confirm surrounding comments/metadata (e.g., generation instructions).

### Study Notes
- Treat this as generated combinatorial data, not hand-authored logic.
- To understand intent quickly, inspect adjacent parser tests for expected canonical order rules.
- Focus on duplicate-key conflict semantics and output normalization rather than individual keyframe names.
