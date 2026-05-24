# Research: sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/config/etc/default/useradd

Source group: `group-005550-2947dd73e4cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s failure-path test `userdel/07_userdel_failure_remove_homedir`.
- Provides a non-default `/etc/default/useradd` so test behavior is deterministic and isolated from host defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path; helps ensure account metadata comes from fixture, not system defaults.
- `GROUP=10`: fixed default GID for `useradd -n` behavior.
- `HOME=/tmp`: default home base path for created users.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: fixed default account expiry date (historical date, likely to force predictable state).
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document omitted defaults.

**Dependencies**
- Consumed by Shadow tooling (`useradd`, indirectly `userdel` setup/cleanup flow) when tests run with this config rooted under the test environment.
- Depends on test harness correctly binding this file as `/etc/default/useradd` within the test sandbox/chroot.

**Integration role**
- Supplies controlled account-creation defaults used before triggering `userdel` home-removal failure scenario.
- Supports reproducibility across machines by overriding distro-specific `/etc/default/useradd`.

**Risks / edge cases**
- If test isolation fails and this file leaks into real system config, invalid shell `/bin/foobar` could break real user creation.
- `HOME=/tmp` may interact with cleanup logic differently than typical `/home`, affecting interpretation of failure semantics.
- Expire/inactive values may introduce secondary account-state effects if tests assume “normal” active accounts.

**Study notes**
- In this fixture, defaults look intentionally “odd” (shell, home, expiry) to prove the test uses fixture config rather than host config.
- When debugging this case, confirm whether `useradd` in the test actually reads this file (e.g., via strace/logging in harness) before analyzing `userdel` failure behavior.

