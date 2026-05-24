# Research: sources/base-system/shadow/tests/usertools/01/26_useradd_UID_-1/gshadow

Source group: `group-007305-9d638998c27d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/01/26_useradd_UID_-1/group`

- **Purpose**: Test fixture for `/etc/group`-style data in the `useradd UID -1` scenario.
- **Important symbols/configuration**:
  - Format: `group_name:password_placeholder:GID:members`.
  - System GIDs are densely pre-seeded (`root` 0 through common service groups).
  - `users:x:100:` and `nogroup:x:65534:` establish normal and overflow/nobody-style group baselines.
  - Presence of `crontab` (101) and `Debian-exim` (102) aligns with distro-like defaults.
- **Dependencies**:
  - Consumed with matching `gshadow`, `passwd`, and `shadow` fixtures for coherent account/group resolution.
  - Expected to be parsed by shadow-utils/libc NSS-compatible group readers.
- **Integration role**:
  - Provides group namespace and GID occupancy so `useradd` behavior around UID/GID selection can be validated against realistic collisions and reserved IDs.
- **Risks**:
  - Debian-specific group set may reduce portability of assertions across distros.
  - No explicit member lists means tests won’t cover supplementary group membership mutations.
- **Study notes**:
  - Confirm whether the test asserts primary-group auto-creation or reuse when UID is invalid (`-1`).
  - Check if group ordering itself is part of expected output comparisons.

### `sources/base-system/shadow/tests/usertools/01/26_useradd_UID_-1/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for group security metadata.
- **Important symbols/configuration**:
  - Format: `group_name:encrypted_password:admins:members`.
  - Most groups use `*` (locked/no direct group password).
  - `crontab:x::` and `Debian-exim:x::` differ (`x` placeholder), matching group entries and testing parser tolerance for mixed lock markers.
- **Dependencies**:
  - Must stay name-aligned with `group`; tooling often expects one-to-one group presence.
- **Integration role**:
  - Ensures `useradd`/group maintenance paths operate with both group databases present, not only `/etc/group`.
- **Risks**:
  - Inconsistent password markers (`*` vs `x`) could trigger behavior differences in stricter parsers.
  - Missing admin/member assignments means delegation/administrative edge cases are not exercised.
- **Study notes**:
  - Verify whether this case expects `gshadow` updates or only validates UID parsing failure/success.

### `sources/base-system/shadow/tests/usertools/01/26_useradd_UID_-1/passwd`

- **Purpose**: Fixture for `/etc/passwd` account identities before/for the UID `-1` test.
- **Important symbols/configuration**:
  - Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
  - System/service users occupy low IDs; `nobody` at `65534`.
  - `Debian-exim` uses `/bin/false`, showing non-login service-account pattern.
- **Dependencies**:
  - Paired with `shadow` for password aging/auth state and with `group` for primary GID resolution.
- **Integration role**:
  - Defines occupied UID space and canonical account records used by `useradd` conflict/validation logic.
- **Risks**:
  - Fixture age/legacy conventions (shells/homes) may not reflect modern distro defaults.
  - No regular human user entry means some interactive-user branch behavior may be untested.
- **Study notes**:
  - Check whether the test compares exact file output or just exit status/error message for `-1`.
  - Inspect neighboring cases (`25`, `27`, etc.) to infer intended UID boundary policy.

### `sources/base-system/shadow/tests/usertools/01/26_useradd_UID_-1/shadow`

- **Purpose**: `/etc/shadow` fixture containing authentication/aging state for accounts in the passwd file.
- **Important symbols/configuration**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`), others mostly `*` (locked), `Debian-exim:!` (explicitly disabled).
  - Aging defaults are consistent (`0:99999:7`) across accounts.
- **Dependencies**:
  - Must be username-aligned with `passwd`; consumed by shadow-utils during account operations.
- **Integration role**:
  - Supplies realistic account-security metadata so `useradd` execution path is tested in a full passwd+shadow environment.
- **Risks**:
  - Legacy hash scheme in fixture can be misleading if reused beyond testing.
  - Uniform aging values reduce coverage of expiry/inactive edge interactions.
- **Study notes**:
  - Determine if case `26` ever writes to `shadow`; if not, this may be baseline-only context.
  - Cross-check timestamp values (`12977`/`12991`) for deterministic test assumptions.

