# Research: sources/base-system/shadow/tests/cktools/grpck/29_grpck_sort_readonly/data/usage.out

Source group: `group-004920-13f8c7d7ca14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/29_grpck_sort_readonly/data/usage.out`

- **Purpose**: Expected output fixture for a `grpck` test case validating CLI option handling.
- **Important symbols/configuration**:
  - Message text: `grpck: -s and -r are incompatible`
  - Implies test scenario passes both `-s` and `-r` flags and expects this exact diagnostic.
- **Dependencies**:
  - Consumed by the Shadow test harness under `tests/cktools/grpck/...`.
  - Depends on stable `grpck` error wording (string-level comparison risk).
- **Integration role**:
  - Serves as golden output for negative-argument validation in test `29_grpck_sort_readonly`.
  - Confirms mutual-exclusion logic for “sort” vs “read-only” modes at CLI parse/validation level.
- **Risks**:
  - **Brittle text matching**: small wording/punctuation/localization changes can break test without behavior change.
  - If stderr/stdout routing changes, fixture matching may fail even with correct incompatibility enforcement.
- **Study notes**:
  - Check companion test driver/script to confirm whether this is matched on stderr and whether exact/full-line matching is required.
  - If maintaining tests across versions, consider whether diagnostics are intentionally stable API or should allow pattern-based matching.

