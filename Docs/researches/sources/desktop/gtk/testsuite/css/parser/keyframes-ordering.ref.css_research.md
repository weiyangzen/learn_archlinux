# Research: sources/desktop/gtk/testsuite/css/parser/keyframes-ordering.ref.css

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/testsuite/css/parser/keyframes-ordering.ref.css`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/testsuite/css/parser/keyframes-ordering.ref.css/chunk-5e16340aabb5-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/gtk/testsuite/css/parser/keyframes-ordering.ref.css/chunk-5e16340aabb5-00002-of-00003_research.md` |
| 3 | 524288-753250 | `Docs/researches/chunks/sources/desktop/gtk/testsuite/css/parser/keyframes-ordering.ref.css/chunk-5e16340aabb5-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5e16340aabb5-00001-of-00003`

### `sources/desktop/gtk/testsuite/css/parser/keyframes-ordering.ref.css` (chunk `00001/00003`)

**Purpose**
- Reference-output CSS for GTK’s CSS parser tests, specifically keyframe ordering/normalization behavior.
- Acts as a golden file: parser/test output is expected to match this canonical text.

**Important symbols/configuration**
- Thousands of `@keyframes` blocks with synthetic names (`aaaa`, `aaab`, … `abph` in this chunk).
- Repeated keyframe selectors: `from`, `12.5%`, `75%`, `to` in many combinations.
- Properties tested are narrowly scoped and numeric:
  - `outline-width`
  - `border-top/right/bottom/left-width` (explicit longhands, likely to avoid shorthand serialization ambiguity)
- Values are small integer pixel widths (`1px`–`5px`) arranged in many permutations.

**Dependencies**
- No code/runtime dependency inside this file itself; it is pure CSS fixture data.
- External dependency is the GTK testsuite harness that compares parser output against this reference file.

**Integration role**
- Serves as parser regression oracle for deterministic ordering and serialization of keyframes and declarations.
- Likely paired with an input test CSS and a compare step in `testsuite/css/parser`.

**Risks**
- Extremely large static fixture is brittle for manual edits; small accidental changes can break many tests.
- Hard to review by eye; semantic intent is pattern-based, not human-authored logic.
- This chunk is partial (truncated mid-rule at `abph`), so full-file invariants (footer, completeness, generation hints) are not visible here.

**Study notes**
- Pattern looks auto-generated to exhaust permutations of:
  - keyframe selector presence/order (`from`/percent/`to`)
  - value progression/reversal across widths
  - single-property vs 4-side border longhands
- Useful checks to confirm in parser behavior:
  - stable ordering of keyframe selectors in output
  - stable declaration ordering within blocks
  - consistent handling when `from`/`to` are omitted and only percentage stops exist.

### Chunk 2: `chunk-5e16340aabb5-00002-of-00003`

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

### Chunk 3: `chunk-5e16340aabb5-00003-of-00003`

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
