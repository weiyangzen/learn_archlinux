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
