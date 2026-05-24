# Research: sources/base-system/shadow/tests/grouptools/groupmod/32_groupmod_-o_without_-g/config/etc/default/useradd

Source group: `group-006279-e2dc5de6e1e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/32_groupmod_-o_without_-g/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` suite: a custom `etc/default/useradd` used in a `groupmod` test scenario (`-o` without `-g`). It defines deterministic `useradd` defaults so test behavior is controlled and reproducible.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell override.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but commented out (inactive).

### Dependencies
- Consumed by `useradd(8)` behavior in test environment.
- Interacts indirectly with group/user management tools under `shadow` tests (`groupmod`, `useradd` invocation paths).
- Assumes parser support for `/etc/default/useradd` key-value format and date parsing for `EXPIRE`.

### Integration role
Provides non-default values to stress option-handling paths in the surrounding test case. In this context, `GROUP=10` is especially relevant to default-group logic when explicit `-g` is not supplied.

### Risks / edge considerations
- Hardcoded shell path (`/bin/foobar`) may be intentionally nonexistent; tests must not depend on actual shell validity unless explicitly checking it.
- Stale/old `EXPIRE` date can trigger expiration-related branches if account aging is evaluated.
- `GROUP=10` may conflict with environment assumptions if tests accidentally run against host state rather than isolated config root.

### Study notes
- This file is fixture data, not production default policy.
- Comments encode intended semantics (notably `-n` behavior vs default user-private-group creation), useful for understanding what behavior the test is trying to pin down.

