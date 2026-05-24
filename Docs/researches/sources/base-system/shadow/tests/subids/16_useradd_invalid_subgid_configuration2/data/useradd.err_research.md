# Research: sources/base-system/shadow/tests/subids/16_useradd_invalid_subgid_configuration2/data/useradd.err

Source group: `group-007041-f9860f87f285`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/16_useradd_invalid_subgid_configuration2/data/useradd.err`

**Purpose**
- Test fixture capturing expected `stderr` output from `useradd` when subordinate GID configuration is invalid.
- Confirms failure mode and user-facing diagnostics for subgid allocation setup errors.

**Important symbols/configuration**
- `SUB_GID_MIN (100000)`
- `SUB_GID_MAX (600100000)`
- `SUB_GID_COUNT (600100000)`
- Error messages indicate these values are rejected together as an invalid configuration, then `useradd` aborts subordinate group ID creation.

**Dependencies**
- Consumed by the shadow test harness for `tests/subids/16_useradd_invalid_subgid_configuration2`.
- Depends on exact/near-exact message matching behavior in the test framework (string comparison expectations).

**Integration role**
- Acts as a golden-output artifact for a negative test case.
- Verifies validation logic and error reporting path in `useradd` for subordinate GID range/count settings.

**Risks**
- Fragile if upstream wording, punctuation, or numeric formatting in `useradd` diagnostics changes.
- Locale/i18n differences could break strict text-based assertions if tests are not locale-pinned.
- If validation rules evolve, this fixture may become stale and cause false failures.

**Study notes**
- The combination suggests a bounds/size inconsistency check between min/max/count (even if exact rule is defined elsewhere).
- Useful anchor when tracing `useradd` subid validation code paths and how config parsing errors are surfaced to users.

