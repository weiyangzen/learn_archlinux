# Research: sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/config/etc/default/useradd

Source group: `group-007336-34e1291974d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/config/etc/default/useradd`

**Purpose**
- Test fixture for `useradd(8)` defaults inside the `shadow` usertools test scenario `07_userdel_del_from_gshadow_admins`.
- Provides deterministic account-creation defaults so the test environment is controlled and reproducible.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path; likely a sentinel value to ensure test uses fixture config rather than host defaults.
- `GROUP=10`: default group used when `-n` behavior applies.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: password-expiry grace period before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Consumed by `useradd` logic reading `/etc/default/useradd` in the test root/config tree.
- Behavior depends on test harness correctly redirecting tools to this fixture rather than system `/etc/default/useradd`.

**Integration role**
- Supports broader user lifecycle tests (here, `userdel` + `gshadow` admin cleanup) by controlling how test users are initially created.
- Helps isolate deletion/group-admin behavior from host-specific account defaults.

**Risks / caveats**
- Hardcoded `EXPIRE` date is in the past; if account-expiry semantics affect setup, it can cause brittle behavior.
- `SHELL=/bin/foobar` may fail if code path validates shell existence.
- `GROUP=10` assumes a compatible group mapping in the test environment.
- Drift risk if upstream `useradd` default parsing/semantics change.

**Study notes**
- When reading related test scripts, check whether user creation explicitly overrides these defaults (`-s`, `-g`, `-e`, etc.); that determines which entries are actually exercised.
- Confirm whether this test is validating config parsing side effects or only using this file as environmental scaffolding.

