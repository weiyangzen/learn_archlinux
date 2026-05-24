# Research: sources/base-system/shadow/tests/cktools/grpck/28_grpck_usage/config/etc/gshadow

Source group: `group-004914-7b0817c3e4f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/28_grpck_usage/config/etc/group`
- **Purpose**: Test fixture for group database content (`/etc/group`) in `grpck` test case `28_grpck_usage`.
- **Important symbols/config**:
  - Standard 4-field format: `group_name:password_placeholder:GID:members`.
  - Mostly system groups with low GIDs (`root`, `daemon`, `bin`, etc.), plus Debian-style service groups (`www-data`, `Debian-exim`) and admin/access groups (`sudo`, `audio`, `plugdev`).
  - `x` in password field indicates shadowed group passwords (paired with `gshadow`).
- **Dependencies**:
  - Must align with matching entries in `gshadow`.
  - GID relationships are consumed by `passwd` primary-group assignments.
- **Integration role**:
  - Provides the canonical group-side input for `grpck` consistency checks in this fixture set.
- **Risks/notes**:
  - Empty member lists throughout reduce coverage of member-list validation paths.
  - Static distro-flavored IDs/names may not reflect non-Debian defaults but are fine for deterministic tests.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/28_grpck_usage/config/etc/gshadow`
- **Purpose**: Companion shadow group database fixture (`/etc/gshadow`) for the same `grpck` test.
- **Important symbols/config**:
  - 4-field format: `group_name:group_password:admins:members`.
  - Most group passwords are `*` (not usable), while `crontab` and `Debian-exim` use `x`.
  - No admins/members declared (empty trailing fields).
- **Dependencies**:
  - Entry names must match `/etc/group` one-for-one for `grpck` validity checks.
- **Integration role**:
  - Enables `grpck` to validate cross-file group metadata consistency (group presence and password-field semantics).
- **Risks/notes**:
  - Mixed `*`/`x` is intentional-looking but could trigger behavior differences depending on strictness settings.
  - Lack of admins/member entries limits test coverage for gshadow membership/admin parsing.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/28_grpck_usage/config/etc/passwd`
- **Purpose**: User account fixture (`/etc/passwd`) included in the same test environment.
- **Important symbols/config**:
  - Standard 7-field records with service/system accounts.
  - Primary GIDs map to groups in `group` (for example `root:0`, `games:60`, `Debian-exim:102`, `nobody:65534`).
  - Shells mostly `/bin/sh`, with special cases (`root` uses `/bin/bash`, `Debian-exim` uses `/bin/false`).
- **Dependencies**:
  - Depends on `group` for valid primary GID references.
  - Username alignment with `shadow` is expected.
- **Integration role**:
  - Supports broader account-database realism in the test root; may be indirectly consulted by account/group check tooling.
- **Risks/notes**:
  - Minimal user set and no regular human users means limited coverage of real-world membership complexity.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/28_grpck_usage/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture (`/etc/shadow`) paired with `passwd` entries.
- **Important symbols/config**:
  - Standard shadow fields present: hash/lock marker plus aging values (`lastchg:min:max:warn`).
  - Most system accounts use `*` (non-login), `Debian-exim` uses `!` (locked), `root` has an MD5-style hash (`$1$...`).
  - Aging defaults are mostly `0:99999:7`.
- **Dependencies**:
  - Username set should match `/etc/passwd`.
- **Integration role**:
  - Completes the account database fixture so tools running in this test root see coherent passwd/shadow state.
- **Risks/notes**:
  - Embedded real-looking hash material is fine for fixtures but should never be reused outside tests.
  - MD5 hash format is legacy/insecure by modern policy; acceptable only as static test data.

**Study notes across the group**
- This fixture set looks like a mostly consistent Debian-like baseline for identity databases under `config/etc`.
- For a `grpck` “usage” test, these files may primarily satisfy harness setup rather than drive edge-case validation; content is valid-looking and low-variance.

