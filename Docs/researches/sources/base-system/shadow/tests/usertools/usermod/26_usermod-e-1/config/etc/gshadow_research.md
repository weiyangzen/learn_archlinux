# Research: sources/base-system/shadow/tests/usertools/usermod/26_usermod-e-1/config/etc/gshadow

Source group: `group-008115-12f5790f16f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary group database fixture for `usermod` test case `26_usermod-e-1`; defines baseline supplementary group memberships before mutation.
- **Important symbols/config**:
  - Format: `name:passwd:GID:members`.
  - Test user/group focus: `foo:x:1000:` and many memberships for `foo` (`adm`, `lp`, `fax`, `floppy`, `users`).
  - Mix of system GIDs (`0..102`) plus user-space IDs (`100`, `1000`) to simulate realistic distro state.
- **Dependencies / integration role**:
  - Must align with `passwd` on user names and primary GIDs.
  - Cross-checked against `gshadow` for secure-group metadata consistency.
  - Consumed by Shadow tools (`usermod`, group parsing utilities) during account updates.
- **Risks / study notes**:
  - Intentional-looking desync with `gshadow` (e.g., `users` has `foo` here but empty there) may be part of robustness testing.
  - Any parser or test harness assuming perfect `group`/`gshadow` sync can fail for the wrong reason.

### `config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group`; provides group admins/members in shadow-group format.
- **Important symbols/config**:
  - Format: `name:passwd:admins:members`.
  - `foo` appears in selective admin/member fields (e.g., `fax:*:foo:foo`, `cdrom:*:foo:foo`, `tty:*::foo`).
  - `crontab` and `Debian-exim` use `x` instead of `*`, showing mixed lock-marker styles.
- **Dependencies / integration role**:
  - Name alignment required with `group`.
  - Used when tools preserve/update group security metadata while account changes happen.
- **Risks / study notes**:
  - Membership mismatches vs `group` can expose whether test expects strict synchronization or tolerant behavior.
  - Mixed password markers (`*`, `x`) can exercise edge-path parsing/serialization logic.

### `config/etc/passwd`
- **Purpose**: Account identity fixture; defines UID/GID/home/shell baseline for system and test user `foo`.
- **Important symbols/config**:
  - Format: `user:passwd:UID:GID:GECOS:home:shell`.
  - Target account: `foo:x:1000:1000::/home/foo:/bin/false`.
  - Mostly service/system users with non-login shells; realistic Debian-like defaults.
- **Dependencies / integration role**:
  - Primary GID links to `group` entries (`foo` → GID `1000`).
  - Must match `shadow` usernames 1:1 for password/aging fields.
- **Risks / study notes**:
  - If UID/GID mapping drifts from `group`, `usermod` behavior may be hard to interpret.
  - `foo` non-login shell keeps fixture focused on metadata changes, not interactive auth.

### `config/etc/shadow`
- **Purpose**: Password aging/expiry fixture; likely the main assertion target for `usermod -e -1`.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `foo:blahblah:12977:0:99999:7::2:` has explicit **account expiry day `2`**.
  - `Debian-exim:!` and many `*` entries model locked/service accounts.
- **Dependencies / integration role**:
  - Username alignment with `passwd` is required.
  - `usermod -e -1` conventionally means “remove account expiry”; expected post-state is likely empty expire field for `foo` (not `2`).
- **Risks / study notes**:
  - This fixture includes weak/plain-like placeholder hash (`blahblah`), acceptable for tests but unsafe outside fixtures.
  - Main regression signal for this case is likely exact field-level rewrite of `foo`’s expiry while preserving other aging columns.

