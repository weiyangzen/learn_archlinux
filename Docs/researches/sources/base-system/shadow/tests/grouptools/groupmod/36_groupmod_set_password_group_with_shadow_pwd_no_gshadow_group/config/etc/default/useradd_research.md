# Research: sources/base-system/shadow/tests/grouptools/groupmod/36_groupmod_set_password_group_with_shadow_pwd_no_gshadow_group/config/etc/default/useradd

Source group: `group-006295-d25fd1bc6a44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/36_groupmod_set_password_group_with_shadow_pwd_no_gshadow_group/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `groupmod` scenario `36_*`, providing a controlled `/etc/default/useradd` configuration.
- Ensures account-default parsing behavior is deterministic when the test exercises group password handling without `gshadow`.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful for confirming defaults are read as data, not validated/executed in this test path.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default home base path.
- `INACTIVE=12`: account disable delay after password expiration.
- `EXPIRE=2007-12-02`: default account expiration date (static, historical value).
- Commented options:
  - `SKEL` (skeleton files source).
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior).

**Dependencies**
- Consumed by Shadow tools that read `/etc/default/useradd` semantics (primarily `useradd`; indirectly relevant to tests setting up users/groups before `groupmod` assertions).
- Relies on test harness mounting this file at the expected path inside the test environment.

**Integration role**
- Acts as baseline system config for the test’s synthetic root/config tree.
- Supports reproducible preconditions across runs so group/password state transitions can be attributed to the test action, not host defaults.

**Risks / edge cases**
- Historical `EXPIRE` date can force immediate-expired-account behavior if any tested flow creates users using this default.
- Fake shell (`/bin/foobar`) may break flows that unexpectedly validate shell existence.
- `GROUP=10` assumes fixture-controlled group database; mismatch could alter account creation behavior.
- `HOME=/tmp` may introduce permission/pollution side effects if cleanup is incomplete.

**Study notes**
- In this fixture, comments document canonical `useradd` default semantics; they are useful for mapping which keys are active vs intentionally disabled.
- For this `groupmod` test family, verify whether `useradd` is invoked at setup time; if yes, these defaults are part of the causal chain for failures.

