# Research: sources/base-system/shadow/tests/usertools/45_usermod-l_existing_username_passwd/config/etc/gshadow

Source group: `group-007487-ec803b654584`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/45_usermod-l_existing_username_passwd/config/etc/group`
- **Purpose**: Group database fixture for a `usermod -l` test case where login-name collisions are relevant.
- **Important symbols/config**:
  - Standard system groups plus test users/groups `foo` (GID 1000) and `foo2` (GID 1001).
  - Supplemental memberships include `foo` in multiple groups (`adm`, `lp`, `fax`, `floppy`, `users`), which helps validate rename side effects across group member lists.
- **Dependencies**:
  - Must align with `passwd` user names for membership references to be meaningful.
  - Paired with `gshadow` for secure group metadata consistency.
- **Integration role**: Input state for tooling that rewrites group member tokens when a login is renamed.
- **Risks**:
  - Any mismatch vs `gshadow` can produce behavior not strictly about rename collisions.
- **Study notes**:
  - This file already contains both `foo` and `foo2`, supporting an “existing target username” scenario.

### `sources/base-system/shadow/tests/usertools/45_usermod-l_existing_username_passwd/config/etc/gshadow`
- **Purpose**: Secure group database companion to `group`.
- **Important symbols/config**:
  - Same group namespace as `group`, with password/admin/member fields (`group:passwd:admins:members`).
  - Entries reference `foo` in admin/member slots (e.g., `fax`, `cdrom`, `tty`).
- **Dependencies**:
  - Logical peer of `group`; tools may require both files to be coherent when applying user renames.
- **Integration role**: Exercises rename/update behavior in privileged group metadata, not just plain `group`.
- **Risks**:
  - Visible inconsistencies with `group` membership in some entries (for example `tty`) can affect failure mode attribution.
- **Study notes**:
  - `crontab` and `Debian-exim` use `x` instead of `*` in password field; worth noting if parser behavior is under test.

### `sources/base-system/shadow/tests/usertools/45_usermod-l_existing_username_passwd/config/etc/passwd`
- **Purpose**: Primary account database for the test.
- **Important symbols/config**:
  - Contains both `foo` (UID/GID 1000) and `foo2` (UID/GID 1001), directly encoding “target login already exists”.
  - Most service accounts use `/bin/sh`; test users use `/bin/false`.
- **Dependencies**:
  - Must map to `shadow` entries by login name for complete account state.
  - Group IDs should correspond to `group` definitions.
- **Integration role**: Core source for `usermod -l` collision detection (name uniqueness check).
- **Risks**:
  - If `passwd`/`shadow` drift, observed failures may come from account-file inconsistency rather than collision logic.
- **Study notes**:
  - This file is the strongest evidence that the negative case is “rename to existing username”.

### `sources/base-system/shadow/tests/usertools/45_usermod-l_existing_username_passwd/config/etc/shadow`
- **Purpose**: Password/aging database fixture paired with `passwd`.
- **Important symbols/config**:
  - Root has a real hash; most others are locked (`*` or `!`).
  - Includes `foo` and `foo3`, but **does not include `foo2`**.
- **Dependencies**:
  - Should normally align one-to-one with `passwd` login names.
- **Integration role**: Lets test harness observe how `usermod` handles rename logic when shadow data is present.
- **Risks**:
  - `passwd`/`shadow` mismatch (`foo2` vs `foo3`) is a significant integrity anomaly and may intentionally or unintentionally alter expected error paths.
- **Study notes**:
  - For analysis of test intent, verify whether mismatch is deliberate fixture design or stale data; it changes how confidently one can attribute failures to “existing username” checks alone.

