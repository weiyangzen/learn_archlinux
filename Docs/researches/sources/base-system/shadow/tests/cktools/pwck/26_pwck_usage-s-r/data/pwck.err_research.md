# Research: sources/base-system/shadow/tests/cktools/pwck/26_pwck_usage-s-r/data/pwck.err

Source group: `group-005009-6130ca19f247`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/26_pwck_usage-s-r/data/pwck.err`

- **Purpose**
  - Golden stderr fixture for a `pwck` CLI-usage test case validating invalid option combination handling.

- **Important symbols/configuration**
  - Exact expected message: `pwck: -s and -r are incompatible`
  - Encodes behavior for using `-s` and `-r` together in test `26_pwck_usage-s-r`.

- **Dependencies**
  - Consumed by the test harness for `shadow` `cktools/pwck` tests.
  - Implicitly depends on `pwck` argument parser emitting this exact diagnostic (or matching policy in harness).

- **Integration role**
  - Acts as the authoritative expected stderr output for this negative-usage scenario.
  - Helps prevent regressions in option validation logic and user-facing diagnostics.

- **Risks**
  - **Brittleness to wording changes**: minor text or punctuation changes in `pwck` can fail tests even if behavior is still correct.
  - **Localization risk**: if diagnostics become locale-dependent, fixed English output may fail under non-C locales unless environment is pinned.

- **Study notes**
  - Verify whether the harness compares full-line exact text vs pattern-based matching.
  - Check neighboring `pwck` usage tests to confirm consistency of error prefix format (`pwck:`) and option-order phrasing.

