# Research: sources/base-system/shadow/tests/passwd/21_passwd_user_change_password_other_user/config/etc/gshadow

Source group: `group-006900-5056e9cea6c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Test fixture for `/etc/group` in `passwd` test `21_passwd_user_change_password_other_user`; defines baseline group database the test runs against.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with fixed GIDs.
  - Test-relevant groups: `foo:x:1000:` and `foo1:x:1001:` align with test users.
  - No explicit member lists populated (empty 4th field), so primary-group mapping is expected to come from `/etc/passwd`.
- **Dependencies**:
  - Must stay consistent with `/etc/passwd` GID fields.
  - Related privileged-group policy may be influenced by `sudo`/`shadow` entries, though membership here is empty.
- **Integration role**:
  - Supplies NSS/group resolution context used by `passwd` authorization and identity checks during test execution.
- **Risks**:
  - GID drift vs `/etc/passwd` can create misleading auth/group behavior.
  - Adding members to privileged groups could unintentionally alter test outcomes.
- **Study notes**:
  - Focus on `foo`/`foo1` isolation: they are separate groups and have no supplemental memberships in this fixture.

### `config/etc/gshadow`
- **Purpose**: Secure group database companion for `/etc/group` fixture.
- **Important symbols/config**:
  - Most entries are `*` (group password unusable/locked).
  - `crontab` and `Debian-exim` use `x` placeholder.
  - `foo` and `foo1` also `*`, with no admins/members listed.
- **Dependencies**:
  - Mirrors group names from `/etc/group`; parser behavior depends on name alignment.
- **Integration role**:
  - Prevents group-password paths from affecting the test; keeps group auth surface minimal.
- **Risks**:
  - Name mismatch with `/etc/group` can trigger lookup errors or undefined group-security behavior.
- **Study notes**:
  - This file is mostly neutral in this scenario; it exists for database completeness and consistency.

### `config/etc/passwd`
- **Purpose**: User account fixture for identity and ownership checks in the “user tries to change other user password” scenario.
- **Important symbols/config**:
  - Test users:
    - `foo:x:1000:1000:::/bin/bash`
    - `foo1:x:1001:1001:::/bin/bash`
  - `x` in password field indicates real password state is delegated to `/etc/shadow`.
  - Includes typical system/service users to emulate realistic account table shape.
- **Dependencies**:
  - UID/GID mappings must match `/etc/group` and `/etc/shadow` usernames.
  - Shells and home fields may affect login-related helpers, but core password-change authorization depends on UID and shadow data.
- **Integration role**:
  - Primary identity source for determining “self vs other user” when invoking `passwd`.
- **Risks**:
  - UID collisions or incorrect user ordering assumptions in test harness can invalidate expected permission behavior.
- **Study notes**:
  - The central negative-path check likely relies on `foo` attempting `passwd foo1`; distinct UIDs are the key property.

### `config/etc/shadow`
- **Purpose**: Password/auth policy fixture backing `/etc/passwd` entries, including credentials for `foo` and `foo1`.
- **Important symbols/config**:
  - `foo` and `foo1` have identical MD5-crypt hashes (`$1$...`), with aging fields `12977:0:99999:7`.
  - Many system accounts are locked with `*`; `Debian-exim` is locked with `!`.
  - Root has a valid hash entry.
- **Dependencies**:
  - Username list must align with `/etc/passwd`; `passwd` writes and checks occur against this file.
- **Integration role**:
  - Source of actual password-change target data; test likely verifies authorization failure before or during attempted shadow update for another user.
- **Risks**:
  - Weak/legacy hash format (`$1$`, MD5) is insecure in real systems (fine for fixture realism/testing only).
  - If file permissions/ownership are not constrained by harness, behavior may diverge from production expectations.
- **Study notes**:
  - Identical hashes for `foo`/`foo1` reduce confounders: test emphasis is authorization boundary, not password complexity differences.

