# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/31_chgpasswd_locked_gshadow/config/etc/default/useradd

Source group: `group-005740-81e0fdf48f84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/31_chgpasswd_locked_gshadow/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used by this `shadow` test case. It defines deterministic defaults that `useradd(8)` should consume during account creation in the test environment.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path, useful for checking config propagation vs. runtime shell validity assumptions.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: fixed default account expiration date (historical/past).
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options (documented, not active).

### Dependencies
- Consumed by `useradd` behavior in the shadow toolchain.
- Relies on test harness mounting/using this file as `etc/default/useradd` for the scenario.
- Indirectly coupled to group/password tooling tests (`chgpasswd` path context), since user creation defaults affect account state under test.

### Integration role
Provides controlled account-default inputs so higher-level grouptool tests can exercise behavior with known baseline account properties (shell/group/home/inactive/expire defaults).

### Risks / edge cases
- `EXPIRE=2007-12-02` is always in the past on modern runs; can force immediate expiry-related behavior and mask unrelated failures.
- `SHELL=/bin/foobar` may fail on environments that enforce shell existence/validity, depending on how strict the tested path is.
- `GROUP=10` assumes group-ID semantics that may differ if the fixture is not isolated from host state.

### Study notes
- Distinguish which fields are only defaults vs. enforced account state after creation.
- Verify whether the specific test asserts `useradd` parsing only, or downstream effects in `chgpasswd`/`gshadow` flows.
- Track whether commented keys are intentionally unused or represent alternate fixture variants.

