# Research: sources/base-system/shadow/tests/convtools/01/data/2/gshadow

Source group: `group-005031-d0d755a9c8ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/01/data/2/group`
- **Purpose**: Test fixture for `/etc/group`-style data in `shadow` convtools tests.
- **Important symbols/config**: `name:x:GID:members` format; mostly system groups (`0..102` range), plus high-ID custom group `myuser:x:424242:`.
- **Dependencies**: Should align with `passwd` primary GIDs and with matching group names in `gshadow`.
- **Integration role**: Baseline group database input for conversion/consistency tooling.
- **Risks/edge cases**:
  - `passwd` contains `testsuite` with primary GID `424243`, but no corresponding group entry here.
  - Uses `nogroup` at `65534` while `passwd` uses user `nobody` with GID `65534` (name mismatch but numeric match).
  - High numeric IDs (`424242`) test non-default UID/GID ranges.
- **Study notes**: Useful for checking how convtools handles missing primary groups and numeric-vs-name linkage.

### FILE: `sources/base-system/shadow/tests/convtools/01/data/2/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture for secure group metadata.
- **Important symbols/config**: `group:passwd:admins:members`; mostly `*` (locked/no group password), but `crontab`, `Debian-exim`, `myuser` use `x`.
- **Dependencies**: Name-level correspondence with `group` entries is expected.
- **Integration role**: Lets convtools validate/transform paired `group` + `gshadow` data.
- **Risks/edge cases**:
  - Password marker variance (`*` vs `x`) may exercise conversion normalization paths.
  - Empty admin/member fields everywhere; tests behavior with minimal group membership metadata.
- **Study notes**: Compare tool behavior for preserving markers versus canonicalizing them.

### FILE: `sources/base-system/shadow/tests/convtools/01/data/2/passwd`
- **Purpose**: `/etc/passwd` fixture defining account identities and login shells.
- **Important symbols/config**: `user:x:UID:GID:GECOS:home:shell`; includes system users, `myuser` (`424242`), and `testsuite` (`424243`).
- **Dependencies**:
  - UID/GID relationships with `group`.
  - Usernames should exist in `shadow`.
- **Integration role**: Primary account source for conversion tools; drives shadow/group cross-checks.
- **Risks/edge cases**:
  - `testsuite` has GID `424243` not present in `group`.
  - Mix of service shells (`/bin/false`) and interactive shells (`/bin/bash`) can expose policy-sensitive behavior.
  - Empty GECOS fields for several users.
- **Study notes**: Good fixture for validating orphan-GID handling and preservation of shell/home fields.

### FILE: `sources/base-system/shadow/tests/convtools/01/data/2/shadow`
- **Purpose**: `/etc/shadow` fixture for password hashes and aging policy.
- **Important symbols/config**: `user:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - `root` and `myuser` use `$1$...` (MD5-crypt style).
  - `Debian-exim` has `!` (locked).
  - `testsuite` has empty hash field.
  - Aging values mostly `0:99999:7`.
- **Dependencies**: Username correspondence with `passwd`.
- **Integration role**: Security/auth side of account conversion tests (hash states + lock/empty semantics).
- **Risks/edge cases**:
  - Empty password field for `testsuite` may imply null-password semantics depending on parser/tool policy.
  - Mixed hash/locked/empty states test branchy logic in converters.
- **Study notes**: Key file for verifying that conversion preserves account lock state and aging fields exactly.

