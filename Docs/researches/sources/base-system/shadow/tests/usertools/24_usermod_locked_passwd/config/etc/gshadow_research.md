# Research: sources/base-system/shadow/tests/usertools/24_usermod_locked_passwd/config/etc/gshadow

Source group: `group-007403-4773d4e3f20f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary group database fixture for `24_usermod_locked_passwd`; defines baseline GID map and supplementary memberships before/after `usermod` operations.
- **Important symbols/config**: Uses `name:x:GID:members` format; `x` means group password is expected in `gshadow`. Test user `foo` exists as private group `foo:x:1000:` and appears in selected supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**: Must align with `passwd` (usernames/GIDs) and `gshadow` (group security/admin/member metadata).
- **Integration role**: Provides the authoritative public group view that tools like `usermod`/`id`/NSS consumers read during test execution.
- **Risks**: Membership drift vs `gshadow` can create ambiguous expected outcomes if tests assume strict sync.
- **Study notes**: Presence of both system groups and user groups suggests this fixture is intentionally realistic, not minimal.

### `config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group`, used to validate behavior when shadowed group metadata exists.
- **Important symbols/config**: `name:passwd:admins:members`; mostly `*` (no usable group password), with a few `x` entries (`crontab`, `Debian-exim`). Includes explicit member/admin data (for example `fax:*:foo:foo`).
- **Dependencies**: Should correspond to `group` entries one-to-one by group name.
- **Integration role**: Tests whether account-modification tooling preserves/updates secure group metadata consistently while handling locked accounts.
- **Risks**: Notable mismatches with `group` membership (for example `tty`, `users`) may be intentional but can confuse assertions if expected source-of-truth is unclear.
- **Study notes**: Good file to inspect when checking whether test failures come from membership sync logic vs password-lock logic.

### `config/etc/passwd`
- **Purpose**: Public account database fixture defining UID/GID, home, and shell for system users plus test user `foo`.
- **Important symbols/config**: `name:x:UID:GID:gecos:home:shell`; `x` indicates password field delegated to `shadow`. `foo` is `1000:1000`, home `/home/foo`, shell `/bin/false`.
- **Dependencies**: Must match `shadow` usernames and `group` primary GIDs.
- **Integration role**: Baseline identity record set that `usermod` mutates and that tests compare after lock/unlock-related operations.
- **Risks**: If UID/GID or user presence diverges from `shadow`, lock-state tests may fail for structural reasons instead of lock semantics.
- **Study notes**: `foo` uses non-login shell, so authentication-path assertions should rely on shadow lock markers, not shell executability.

### `config/etc/shadow`
- **Purpose**: Password-aging and lock-state fixture central to this test case.
- **Important symbols/config**: `name:hash:lastchg:min:max:warn:inactive:expire:flag`; `!` (for `foo`, `Debian-exim`) indicates locked password, `*` indicates no valid password, root has actual hash. Aging values are populated but static.
- **Dependencies**: Username parity with `passwd` is required; `passwd` uses `x` placeholders expecting this file.
- **Integration role**: Core evidence source for “locked password” behavior under `usermod`; expected assertions likely inspect whether `!` is preserved/added/removed correctly.
- **Risks**: Misinterpreting `!` vs `*` semantics can produce false positives in tests; stale hash format assumptions (root MD5-style hash) could matter if tooling behavior is hash-policy-sensitive.
- **Study notes**: For this work item, `foo:!` is the key signal: account exists, but password auth is explicitly locked.

