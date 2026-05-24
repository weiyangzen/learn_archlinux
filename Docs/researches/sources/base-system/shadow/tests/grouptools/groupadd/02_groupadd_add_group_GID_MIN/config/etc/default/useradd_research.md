# Research: sources/base-system/shadow/tests/grouptools/groupadd/02_groupadd_add_group_GID_MIN/config/etc/default/useradd

Source group: `group-006017-5dc42774690e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/02_groupadd_add_group_GID_MIN/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` values inside a `groupadd` test scenario.
- Provides deterministic account-creation defaults in the test rootfs/config tree, rather than using host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: default primary group when `useradd -n` behavior applies (per comments).
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: inactivity grace period after password expiry.
- `EXPIRE=2007-12-02`: default account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented examples (inactive).

**Dependencies**
- Consumed by Shadow tooling that reads `/etc/default/useradd` (primarily `useradd(8)` behavior).
- Indirect dependency from this `groupadd` test: shared config fixture layout under `config/etc/default/`.

**Integration role**
- Acts as environment data for the test case `02_groupadd_add_group_GID_MIN`.
- Helps isolate tests from host defaults and makes behavior reproducible when account/group tools interact in the same test harness.

**Risks / edge cases**
- Nonexistent shell (`/bin/foobar`) and very old expiry date can cause unexpected failures if this fixture is reused outside its intended test boundary.
- Because this file is `useradd` config inside a `groupadd` test path, there is coupling risk/confusion about which tool’s behavior is actually under test.
- Commented settings (`SKEL`, `CREATE_MAIL_SPOOL`) are easy to misread as active.

**Study notes**
- Treat this as fixture data, not production guidance.
- Verify in adjacent test scripts whether `useradd` is invoked as part of setup/validation; that determines whether these values are inert or behaviorally significant.
- When analyzing failures, check whether defaults here override command-line expectations for user/group creation flows.

