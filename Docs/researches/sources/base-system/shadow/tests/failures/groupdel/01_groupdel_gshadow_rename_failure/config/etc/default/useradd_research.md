# Research: sources/base-system/shadow/tests/failures/groupdel/01_groupdel_gshadow_rename_failure/config/etc/default/useradd

Source group: `group-005274-ee0147b63832`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/groupdel/01_groupdel_gshadow_rename_failure/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used by a shadow test scenario (`groupdel` + `gshadow` rename failure path).
- Provides deterministic, non-system-default `useradd` defaults so account/group setup behavior is controlled during failure reproduction.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell value; useful to verify code paths read/pass through config rather than assuming `/bin/sh` or `/bin/bash`.
- `GROUP=10`: default primary group ID when `useradd -n` behavior relies on configured group.
- `HOME=/tmp`: default home base directory for created users.
- `INACTIVE=12`: inactivity lock period after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date (historical date, likely to force deterministic “expired” semantics if used).
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) show optional knobs but are intentionally inactive in this fixture.

**Dependencies**
- Consumed by shadow `useradd(8)` logic (or test wrappers invoking it).
- Indirectly affects test preconditions for group-related operations (`groupdel`, `gshadow`) by changing how test users/groups are created.

**Integration role in this test area**
- Lives under a failure-test config tree, so it is likely staged into a temporary root/chroot for the test run.
- Helps isolate test behavior from host distro defaults, making failure reproduction stable across environments.

**Risks / edge cases**
- `SHELL=/bin/foobar` may fail runtime checks on systems/tests that validate shell existence unless the harness expects/handles it.
- `EXPIRE` fixed in the past can introduce side effects (account already expired) if the test unintentionally depends on login/account status.
- `GROUP=10` assumes a meaningful GID mapping in fixture passwd/group data; mismatch could cause non-obvious setup failures.

**Study notes**
- When analyzing failures in this test, verify whether `useradd` defaults were actually loaded from this fixture path (vs host `/etc/default/useradd`).
- Cross-check fixture `group`, `gshadow`, and any user-creation scripts to confirm `GROUP=10` and expiry settings are intentional for the scenario.

