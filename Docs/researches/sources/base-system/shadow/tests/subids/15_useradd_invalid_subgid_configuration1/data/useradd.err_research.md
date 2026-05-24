# Research: sources/base-system/shadow/tests/subids/15_useradd_invalid_subgid_configuration1/data/useradd.err

Source group: `group-007037-62fe9a558ce0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/15_useradd_invalid_subgid_configuration1/data/useradd.err`

### Purpose
Captures the expected stderr output for a negative test case where `useradd` is run with an invalid subordinate GID configuration.

### Important symbols / configuration
The error text references three key `login.defs`-style subordinate GID settings:

- `SUB_GID_MIN=600100000`
- `SUB_GID_MAX=100000`
- `SUB_GID_COUNT=10000`

The invalid condition is that the configured range/count combination is inconsistent (not enough valid space, and min is above max), so allocation cannot proceed.

### Dependencies
- Depends on `useradd` validation logic in Shadow’s subid handling path.
- Depends on test harness behavior that compares actual stderr against this fixture file.
- Indirectly depends on configuration parsing for `SUB_GID_*` values.

### Integration role
This file is a golden-output fixture for the `tests/subids/15_useradd_invalid_subgid_configuration1` scenario. It helps verify that:
- Misconfiguration is detected.
- User-facing diagnostics are emitted.
- `useradd` aborts subordinate group ID creation on invalid config.

### Risks
- String-coupled test fragility: small wording or formatting changes in error messages can fail tests even if behavior remains correct.
- Locale/output differences could break strict stderr matching if not normalized by the test framework.

### Study notes
- The two-line sequence implies both a detailed validation message and a higher-level operation failure message are expected.
- Useful anchor for tracing where `SUB_GID_MIN/MAX/COUNT` constraints are checked in source.
- No additional runtime context is present in this artifact (input config file location, command flags, or exit code are not shown).

