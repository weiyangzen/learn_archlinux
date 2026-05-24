# Research: sources/base-system/shadow/tests/failures/groupmod/01_groupmod_change_group_name_gshadow_rename_failure/config/etc/default/useradd

Source group: `group-005290-8066119e9c9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/groupmod/01_groupmod_change_group_name_gshadow_rename_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in a Shadow `groupmod` failure scenario.
- Provides deterministic `useradd` defaults inside the test environment so behavior is controlled and not host-dependent.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; likely useful to detect unintended shell validation/use during unrelated operations.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disable account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options:
  - `SKEL=/etc/skel`
  - `CREATE_MAIL_SPOOL=yes`

**Dependencies**
- Consumed by Shadow tools that parse `/etc/default/useradd` (primarily `useradd`; possibly related tooling in test setup).
- Depends on parser behavior for key-value format and date handling (`YYYY-MM-DD` for `EXPIRE`).

**Integration role**
- Lives under a failure-test config tree, so it likely participates in environment setup for the `groupmod ... gshadow rename failure` test case.
- Helps ensure surrounding account/group defaults remain fixed while the test targets `groupmod`/`gshadow` failure behavior.

**Risks / edge cases**
- Invalid shell path (`/bin/foobar`) could break tests if any step unexpectedly provisions users and requires a real shell.
- Hardcoded historical expire date (`2007-12-02`) may force immediately expired accounts if exercised, potentially causing side effects in broader test flows.
- `GROUP=10` assumption may conflict with environments where GID 10 has different semantics, if isolation is incomplete.

**Study notes**
- When reading the related test, check whether `useradd` is invoked at all; if not, this file may exist mainly to lock defaults and catch accidental coupling.
- Verify how the harness mounts/overrides `/etc/default/useradd`; this determines whether these values are authoritative during the failure reproduction.

