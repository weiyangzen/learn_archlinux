# Research: sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/data/useradd.err

Source group: `group-007029-ad93e1f974b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/data/useradd.err`

**Purpose**
- Captures the expected `stderr` output for a Shadow test case where `useradd` is run under an invalid subordinate UID configuration.
- Serves as a golden-error fixture to verify validation behavior and failure messaging.

**Important symbols / configuration**
- `SUB_UID_MIN=100000`
- `SUB_UID_MAX=600100000`
- `SUB_UID_COUNT=600100000`
- Error indicates this tuple is invalid as a set, leading to:
  - `Invalid configuration ...`
  - `can't create subordinate user IDs`

**Dependencies**
- Consumed by the Shadow test harness for `tests/subids/13_useradd_invalid_subuid_configuration2`.
- Depends on deterministic `useradd` error wording; likely tied to `login.defs`/subid config parsing paths in Shadow.

**Integration role**
- Acts as an assertion target for negative-path testing of subuid allocation logic.
- Helps ensure misconfiguration is rejected early and reported clearly, rather than silently proceeding.

**Risks**
- Brittle against upstream wording/punctuation changes in `useradd` diagnostics.
- Locale or i18n differences could break exact-match tests if output is not forced to C locale.
- Numeric-boundary logic changes could alter which validation branch emits the first error.

**Study notes**
- This fixture implies a sanity constraint among `SUB_UID_MIN/MAX/COUNT` (not just independent range checks).
- Useful companion investigation points: the test driver for this case and the validation implementation that computes allowable subordinate UID ranges.

