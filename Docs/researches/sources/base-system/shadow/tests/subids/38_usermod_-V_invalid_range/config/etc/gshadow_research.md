# Research: sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/config/etc/gshadow

Source group: `group-007127-936f9ad9f13a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/config/etc/group`
- **Purpose**: Group database fixture for a `shadow` test case (`usermod -V invalid range` scenario).
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `adm`, `sudo`, etc.).
  - Test user group `foo:x:1000:`.
  - `foo` is a member of several supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**: Paired with `/etc/gshadow` for secure group metadata; tied to `/etc/passwd` primary GIDs.
- **Integration role**: Provides baseline group topology when `usermod` mutates or validates subordinate ID settings.
- **Risks**:
  - Group membership must stay consistent with `gshadow`; this fixture intentionally includes some mismatches useful for robustness testing.
- **Study notes**: Presence of many Debian-like default groups suggests realistic distro-like fixture rather than minimal synthetic data.

### `sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/config/etc/gshadow`
- **Purpose**: Secure group shadow fixture for the same test environment.
- **Important symbols/config**:
  - Mostly `*` group passwords (non-login group password model).
  - `crontab` and `Debian-exim` use `x` instead of `*`.
  - Membership/admin fields include `foo` in places (`adm`, `fax`, `cdrom`, etc.).
- **Dependencies**: Must correspond to `/etc/group` entries by group name.
- **Integration role**: Lets `shadow` tools exercise synchronized group/gshadow handling during account edits.
- **Risks**:
  - Deliberate inconsistencies vs `/etc/group` (example: `tty` has `foo` in `gshadow` but not in `group`; `users` differs) can trigger validation paths.
- **Study notes**: Useful for testing whether `usermod` preserves or normalizes shadow-group membership semantics.

### `sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/config/etc/passwd`
- **Purpose**: User account fixture consumed by `usermod`.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` is the key test user.
  - Mix of system/service users and `nobody`.
- **Dependencies**: Links to `/etc/shadow` for password state and `/etc/group` for primary GID mapping.
- **Integration role**: Anchor identity record for operations that may update subordinate UID/GID ranges.
- **Risks**:
  - `foo` has non-interactive shell (`/bin/false`), so tests must not assume login-capable account behavior.
- **Study notes**: Typical static fixture structure; likely manipulated in isolated test root, not host system.

### `sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/config/etc/shadow`
- **Purpose**: Password aging/auth state fixture corresponding to `/etc/passwd`.
- **Important symbols/config**:
  - `root` has a hash; most system users use `*`.
  - `Debian-exim` and `foo` are locked (`!`).
  - Aging fields are populated with consistent defaults (`0:99999:7` pattern).
- **Dependencies**: One-to-one name match with `/etc/passwd`.
- **Integration role**: Ensures account-modification flows run with realistic locked/system-user states.
- **Risks**:
  - Locked `foo` may affect tests if any path incorrectly couples subid edits with authentication state.
- **Study notes**: Data appears focused on stability/reproducibility, not security realism.

### `sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/config/etc/subgid`
- **Purpose**: Subordinate GID allocation fixture.
- **Important symbols/config**:
  - Single range: `foo:100000:10000`.
- **Dependencies**: Interpreted by `usermod/new{u,g}idmap`-related subid logic; paired conceptually with `/etc/subuid`.
- **Integration role**: Baseline subordinate GID state before `-V` range validation logic runs.
- **Risks**:
  - Single-range-only setup can expose asymmetric handling if code assumes parity with subuid entries.
- **Study notes**: Minimal content suggests this file is intentionally simple for targeted failure-path testing.

### `sources/base-system/shadow/tests/subids/38_usermod_-V_invalid_range/config/etc/subuid`
- **Purpose**: Subordinate UID allocation fixture, likely central to the “invalid range” test.
- **Important symbols/config**:
  - Two non-overlapping ranges for same user:
    - `foo:100000:10000`
    - `foo:200000:10000`
- **Dependencies**: Parsed by `shadow` subid management code during `usermod` operations.
- **Integration role**: Enables validation behavior against multi-range existing assignments.
- **Risks**:
  - Multi-entry same-user layout is a key edge case; invalid range operations may partially match one segment and fail on another.
- **Study notes**: Most likely the core trigger data for this test case; compare expected behavior against how `-V` handles replacement/removal/validation across multiple ranges.

