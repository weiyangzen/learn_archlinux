## CHUNK Notes — [sources/desktop/gtk/testsuite/css/parser/keyframes-ordering.css](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/testsuite/css/parser/keyframes-ordering.css)

- **Purpose**
  - This chunk is a large CSS test corpus for `@keyframes` parsing/normalization, especially ordering and duplicate-percentage handling.
  - It systematically varies keyframe selectors (`from`, `to`, `12.5%`, `75%`) and repeated selectors to stress parser behavior.

- **Important symbols/configuration**
  - Thousands of `@keyframes` blocks with synthetic names (`aaaa`, `aaab`, …).
  - Each block uses a single animatable property per test case: `outline-width` or `border-width`.
  - Values are simple `1px`–`5px`, indicating sequence/order assertions rather than visual styling intent.
  - Frequent duplicate selectors in one block (e.g., multiple `from` or repeated `12.5%`) target override/order semantics.

- **Dependencies**
  - No runtime imports or external CSS dependencies in this file.
  - Dependency is test-harness-level: consumed by GTK CSS parser tests (likely compared against expected parse/serialization output elsewhere).

- **Integration role**
  - Acts as an input fixture in parser tests, likely validating deterministic keyframe ordering and last-declaration wins behavior for duplicate offsets.
  - The exhaustive combinatoric pattern suggests generation by script rather than hand-authored cases.

- **Risks / maintenance concerns**
  - Very large fixture size can increase parse/test time and make failures hard to debug.
  - Manual edits are high-risk; even small accidental changes can invalidate broad ordering assumptions.
  - Chunk ends mid-rule (`@keyframes achv`), so this is a partial view; conclusions about full coverage should be validated against chunk 2.

- **Study notes**
  - Locate companion expected-output/reference files in the same testsuite to confirm exact oracle semantics.
  - Check for a generator script (common for this pattern) before changing data; regenerate rather than editing manually.
  - If debugging a parser regression, isolate a minimal failing keyframe from this corpus and reproduce in a small targeted test first.
