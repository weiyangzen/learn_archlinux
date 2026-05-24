# Research: sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/config/etc/gshadow

Source group: `group-007451-1be4276df86e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/config/etc/group`
- **Purpose**: Group database fixture for a `usermod` test that changes UID and moves home directory across devices.
- **Important symbols/config**:
  - `foo:x:1000:` defines primary group `foo` with GID `1000`.
  - `users:x:100:foo` makes `foo` a supplemental member of `users`.
  - Standard system groups (`root`, `daemon`, `sudo`, `nogroup`, etc.) create a realistic baseline.
- **Dependencies**: Must stay consistent with `passwd` (`foo` has GID `1000`) and ideally with `gshadow` membership representation.
- **Integration role**: Provides pre-change group topology so the test can verify `usermod` preserves/updates memberships during UID/home migration.
- **Risks**:
  - `group`/`gshadow` member lists can drift (here `users` lists `foo` in `group`, but not in `gshadow`), which may expose parser/tool sync assumptions.
- **Study notes**:
  - Focus on how test assertions treat supplemental group membership after UID/home move.
  - Check whether test logic depends on `group` only, or validates `gshadow` coherence too.

### `sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group`.
- **Important symbols/config**:
  - Most entries use `*` (no usable group password).
  - `crontab:x::` and `Debian-exim:x::` use `x`, indicating shadowed group password state.
  - `foo:*::` exists with no admins/members listed.
- **Dependencies**: Semantic companion to `group`; membership/admin fields should align with `group` for strict consistency.
- **Integration role**: Ensures the test environment includes both public and shadow group files, matching real system behavior for tools that touch both.
- **Risks**:
  - Membership mismatch with `group` can cause divergent behavior depending on which file a tool trusts first.
- **Study notes**:
  - Determine whether `usermod` path under test rewrites `gshadow` or leaves it unchanged when only UID/home are modified.

### `sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/config/etc/passwd`
- **Purpose**: Account database fixture defining users before the `usermod` operation.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` is the target account: UID/GID `1000`, home `/home/foo`.
  - `Debian-exim` and many system users model a typical distro passwd set.
  - `nobody` uses UID/GID `65534`, common boundary/special ID.
- **Dependencies**:
  - Tied to `group` for GID resolution (`foo` group exists with GID `1000`).
  - Tied to `shadow` for password/aging data.
- **Integration role**: Primary source for the UID and home path that `usermod` will mutate; baseline for verifying post-change identity fields.
- **Risks**:
  - Any UID/GID collisions introduced by the test action would be validated against this baseline set.
- **Study notes**:
  - Test name implies cross-device home move; check assertions around path update and ownership/chown behavior after UID change.

### `sources/base-system/shadow/tests/usertools/36_usermod_change_uid+move_homedir_other_device/config/etc/shadow`
- **Purpose**: Password/aging fixture paired with `passwd`.
- **Important symbols/config**:
  - `foo:!:` and `Debian-exim:!:` are locked accounts.
  - Most system accounts use `*` (non-login or disabled password auth).
  - `root` has a hashed password entry and standard aging fields.
- **Dependencies**: Username keys must align exactly with `passwd` entries.
- **Integration role**: Completes account state realism so `usermod` runs in a normal shadow-enabled environment.
- **Risks**:
  - If tests unexpectedly authenticate or check lock semantics, `!` vs `*` distinctions matter.
- **Study notes**:
  - For UID/home migration tests, `shadow` is usually unchanged; verify whether test asserts immutability of password-aging records for `foo`.

