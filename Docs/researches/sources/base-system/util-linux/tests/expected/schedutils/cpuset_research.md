# Research: sources/base-system/util-linux/tests/expected/schedutils/cpuset

Source group: `group-009369-3919cf3dadd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/expected/schedutils/cpuset`

**Purpose**
- Golden/expected-output fixture for a `schedutils` cpuset test.
- Verifies conversion consistency between:
  - hexadecimal CPU masks (`0x...`)
  - CPU-list strings (`0,1`, `0-2`, etc.)
  - numeric mask values (decimal)
  - normalized bracket form (`[0,1]`, `[0-2]`, `[0-14:2]`).

**Important symbols/configuration in this file**
- Two test blocks: `masks:` and `strings:`.
- `masks:` checks hex mask input parsing and normalization.
- `strings:` checks CPU-list string parsing and normalization.
- Includes key pattern cases:
  - single CPUs (`0`, `1`, `3`)
  - pairs and short ranges (`0,1`, `0-2`)
  - stride/even-set form (`0-14:2` via `0x00005555`)
  - disjoint ranges (`0-2,4-6,8-10,12-14` via `0x00007777`).

**Dependencies**
- Consumed by util-linux test harness (exact-text compare against command/test output).
- Depends on cpuset parser/formatter behavior in `schedutils` being stable and deterministic.
- Implicitly sensitive to output formatting (spacing/alignment and canonical list rendering).

**Integration role**
- Acts as a regression guard for cpuset decoding/encoding logic.
- Confirms both input paths (mask-based and string-based) produce the same canonical CPU set representation.

**Risks**
- Brittle to formatting-only changes (column widths/spacing) even if semantics are correct.
- Coverage is focused on small masks/examples; may miss larger CPU-index, boundary, or invalid-input behaviors.
- If canonicalization rules change, fixture must be updated in lockstep or tests will fail noisily.

**Study notes**
- Bracket notation is canonicalized CPU membership summary.
- `0-14:2` means range with step 2 (even CPUs in this interval).
- `0x5555` and `0x7777` are useful sanity masks for alternating and grouped-bit patterns.

