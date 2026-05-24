# Research: sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/config/etc/default/useradd

Source group: `group-007340-768fbb7646d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults used in the Shadow test scenario `08_userdel_del_from_group_and_gshadow`. It forces deterministic account-creation defaults so later `userdel`/group cleanup behavior is tested under known initial state.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to verify code handles configured defaults literally.
- `GROUP=10`: sets default primary group when `useradd -n` is used.
- `HOME=/tmp`: redirects default home base away from normal `/home`.
- `INACTIVE=12`: default inactivity grace period after password expiry.
- `EXPIRE=2007-12-02`: hardcoded default account expiration date.
- Commented knobs:
  - `SKEL` for skeleton files source.
  - `CREATE_MAIL_SPOOL` toggle for mailbox creation.

### Dependencies
- Parsed by Shadow `useradd` implementation.
- Interacts with `/etc/group` and `/etc/gshadow` handling indirectly via user/group creation choices.
- Depends on test harness mounting this file at `etc/default/useradd` in an isolated test root.

### Integration role
This config shapes how test users are initially provisioned before `userdel` assertions run. Group-related defaults (`GROUP`, `-n` behavior comments) are especially relevant for verifying removal from `group`/`gshadow` entries.

### Risks / edge cases
- `SHELL=/bin/foobar` may fail account validation if environment enforces existing shells.
- `EXPIRE=2007-12-02` is far in the past; behavior may differ across builds if date handling is strict.
- `GROUP=10` assumes fixture group IDs are controlled; brittle if base test data changes.
- `HOME=/tmp` can create collisions if tests are not isolated.

### Study notes
- Compare this file with other test-case `etc/default/useradd` fixtures to see which fields are intentionally varied.
- Trace where `useradd` reads defaults and which flags override them (`-n`, `-g`, `-d`, etc.).
- In this test family, inspect setup/teardown for `/etc/group` and `/etc/gshadow` to connect default group assignment to `userdel` cleanup assertions.

