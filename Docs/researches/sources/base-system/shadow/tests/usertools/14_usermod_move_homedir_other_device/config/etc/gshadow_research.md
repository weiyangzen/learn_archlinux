# Research: sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/config/etc/gshadow

Source group: `group-007363-3b926f5eeb42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/config/etc/group`
- **Purpose**: Test fixture for `/etc/group` in a `shadow` usertools scenario (`usermod` moving home across devices).
- **Important symbols/configuration**:
  - `foo:x:1000:` defines primary group for test user `foo`.
  - `users:x:100:foo` makes `foo` a supplemental member of `users`.
  - Many standard Debian-like system groups are predeclared for realistic NSS/group DB shape.
- **Dependencies**:
  - Must stay consistent with `passwd` (`foo` has GID `1000` there).
  - Paired with `gshadow` entries for the same group names.
- **Integration role**:
  - Provides group-resolution context while `usermod` edits account metadata/home path.
  - Ensures test runs in a near-real baseline instead of minimal synthetic DB.
- **Risks**:
  - Any mismatch with `passwd`/`gshadow` can cause account-tool failures unrelated to home-move logic.
  - Hardcoded numeric IDs may be brittle if tests assume specific UID/GID semantics.
- **Study notes**:
  - For this test, watch whether `usermod` should touch group membership at all (usually no for home move).

### `sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group`.
- **Important symbols/configuration**:
  - Most entries use `*` (group password not usable/locked).
  - `crontab` and `Debian-exim` use `x` in password field; atypical but valid fixture data.
  - `foo:*::` present, matching group name coverage in `group`.
- **Dependencies**:
  - Name alignment with `/etc/group` is required by shadow-utils consistency checks.
- **Integration role**:
  - Lets test environment exercise tools in “shadow group enabled” mode, not plain `/etc/group` only.
- **Risks**:
  - If any group exists in one file but not the other, `grpck`-style validation can fail and mask target behavior.
- **Study notes**:
  - Home-directory move tests normally should not mutate `gshadow`; unexpected diffs here indicate side effects.

### `sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/config/etc/passwd`
- **Purpose**: Core account fixture defining users and home directories before `usermod`.
- **Important symbols/configuration**:
  - `foo:x:1000:1000::/home/foo:/bin/false` is the focal test account.
  - `foo` has home `/home/foo`, primary GID `1000`, and non-login shell.
  - System users resemble Debian defaults, giving realistic surrounding state.
- **Dependencies**:
  - `foo` UID/GID must match `shadow` and `group`/`gshadow`.
  - Home path here is what `usermod -d/-m` is expected to update.
- **Integration role**:
  - Primary metadata target for `usermod` in this scenario.
- **Risks**:
  - If test asserts only filesystem move but not `/etc/passwd` rewrite, regressions can slip through.
  - Non-login shell may hide login-related side effects but is fine for pure account-tool tests.
- **Study notes**:
  - Key postcondition to verify: updated home path for `foo` plus preserved UID/GID/shell/comment fields.

### `sources/base-system/shadow/tests/usertools/14_usermod_move_homedir_other_device/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture corresponding to `passwd`.
- **Important symbols/configuration**:
  - `foo:!:` indicates locked password account for `foo`.
  - Most system users use `*`; `Debian-exim` and `foo` are explicitly locked (`!`).
  - Root has a legacy hash (`$1$...`, MD5-crypt), typical for old test fixtures.
- **Dependencies**:
  - One-to-one username alignment with `passwd` expected.
- **Integration role**:
  - Ensures usermod runs in full shadow-aware environment; validates no unintended auth-field mutation.
- **Risks**:
  - Missing/misaligned shadow entries can cause tool refusal or noisy failures unrelated to home migration.
- **Study notes**:
  - For home move tests, `shadow` should generally remain unchanged; any change suggests unintended write paths.

