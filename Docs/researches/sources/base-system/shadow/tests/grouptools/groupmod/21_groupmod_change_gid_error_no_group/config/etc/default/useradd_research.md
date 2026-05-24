# Research: sources/base-system/shadow/tests/grouptools/groupmod/21_groupmod_change_gid_error_no_group/config/etc/default/useradd

Source group: `group-006242-073640e4afe4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/21_groupmod_change_gid_error_no_group/config/etc/default/useradd`

**Purpose**  
Test fixture for Shadow’s `groupmod` test case `21_groupmod_change_gid_error_no_group`. It provides a synthetic `/etc/default/useradd` so account/group tooling runs with controlled defaults inside the test environment.

**Important symbols / configuration**  
- `SHELL=/bin/foobar`: intentionally nonstandard shell path; useful to ensure tests are not relying on host defaults.  
- `GROUP=10`: default primary group ID when `useradd -n` behavior references configured group.  
- `HOME=/tmp`: default base home directory for created users.  
- `INACTIVE=12`: lockout delay after password expiration.  
- `EXPIRE=2007-12-02`: default account expiration date.  
- `SKEL` and `CREATE_MAIL_SPOOL` are present only as commented options (documented but inactive).

**Dependencies**  
- Parsed by `useradd(8)` logic from Shadow utilities.  
- Used indirectly by tests that invoke account/group commands in this fixture root (`config/etc/default/useradd` path suggests chrooted or redirected test config lookup).

**Integration role**  
- Part of test data under `tests/grouptools/groupmod/.../config`, helping isolate test behavior from system `/etc/default/useradd`.  
- Supports reproducibility for group/user-management command behavior in this scenario.

**Risks / edge cases**  
- Very old `EXPIRE` date could cause account-creation side effects if a test unexpectedly evaluates expiration semantics.  
- Fake shell (`/bin/foobar`) can fail runtime checks in paths that validate shell existence.  
- `GROUP=10` may conflict with assumptions if a test environment expects named/default group mapping rather than fixed numeric GID.

**Study notes**  
- This file is mostly static defaults, but values are intentionally “non-production-like,” signaling it is for behavioral isolation, not realistic provisioning.  
- For this work item, correlate with the test script/assertions to see which keys are actually exercised versus just inherited fixture boilerplate.

