### `sources/desktop/gtk/testsuite/css/parser/keyframes-ordering.ref.css` (chunk `00003/00003`)

- **Purpose**: This chunk is the tail of a golden/reference CSS file for parser tests. It encodes expected `@keyframes` serialization/ordering behavior, not app styling.
- **Important symbols/config**:
  - Hundreds of `@keyframes` blocks with synthetic IDs (`adfs` … `aeue`).
  - Keyframe selectors vary across `from`, `12.5%`, `75%`, `to`, including intentionally partial timelines.
  - Two property families dominate:
    - `outline-width` (single longhand).
    - `border-*-width` (`top/right/bottom/left`) fully expanded as longhands.
  - Ends with an empty `@keyframes aeue {}`, likely an edge-case fixture.
- **Dependencies**: Depends on the GTK CSS parser test harness consuming this `.ref.css` as expected output; no runtime/business logic dependency is visible in this chunk.
- **Integration role**: Acts as deterministic expected data for parser/order normalization tests, especially around keyframe stop ordering and declaration canonicalization (e.g., expanded border longhands).
- **Risks**:
  - Very large, repetitive golden file is hard to review manually.
  - Manual edits can silently break expected-order invariants and cause noisy test failures.
  - Parser/serializer behavior changes require coordinated regeneration/update of this reference.
- **Study notes**:
  - This is a **partial view** (chunk 3/3), starting mid-structure and ending file-tail.
  - Data appears systematically generated to cover permutation combinations of stop sets and value progressions.
  - No comments/metadata in this chunk indicate generation provenance; trace upstream generator or producing test for safe maintenance.
