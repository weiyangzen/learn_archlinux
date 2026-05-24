## CHUNK Notes: `sources/desktop/gtk/testsuite/css/parser/keyframes-ordering.ref.css` (chunk `00002/00003`)

- **Purpose:** This chunk is a golden-reference CSS output for parser tests, focused on deterministic `@keyframes` serialization/ordering rather than human-authored styling.
- **Important symbols/config:** It contains a very large sequence of `@keyframes` blocks with synthetic names (`abpi` … `adfr` in this slice), using only `outline-width` and `border-*-width` longhands, with stops drawn from `from`, `12.5%`, `75%`, and `to`.
- **Ordering signal:** Declarations inside border frames are consistently expanded and emitted as `border-bottom/left/right/top-width`, suggesting canonical longhand ordering is part of what is being validated.
- **Variation pattern:** Frames vary both stop presence and value permutations (`1px`–`5px`), implying combinatorial coverage of keyframe-step ordering and serialization edge cases.
- **Dependencies:** This file depends on the GTK CSS parser test harness that compares parser output to `*.ref.css` goldens; it is likely generated from a paired input fixture and verified via textual diff.
- **Integration role:** Acts as regression protection for parser/serializer changes so keyframe ordering and normalization stay stable across releases.
- **Risks:** Extremely large generated fixtures are hard to review manually, brittle to serializer formatting changes, and can hide semantic regressions behind noisy diffs.
- **Study notes:** Treat as generated data; investigate generator/input fixture and harness comparison rules first. For analysis, sample representative keyframes rather than line-by-line reading, and verify whether stop-order normalization and property canonicalization are the explicit assertions.
- **Chunk limitation:** This is only the middle third of the source, so global file preamble/trailer context (generation hints, comments, or full coverage shape) is not visible here.
