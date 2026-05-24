# Research: sources/base-system/shadow/tests/log/lastlog/07_lastlog-u_ID_invalid/config/etc/gshadow

Source group: `group-006539-644756b5c8b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/07_lastlog-u_ID_invalid/config/etc/group`
- **Purpose**: Test fixture for NSS group database in the `07_lastlog-u_ID_invalid` scenario.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `bin`, …) plus regular/user groups (`users`, `foo`).
  - Explicit memberships for `foo`/`root` across several groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - High-ID sentinel group: `nogroup:x:65534:`.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and `gshadow` group names.
  - Parsed through libc/NSS paths used by `lastlog` tests.
- **Integration role**:
  - Provides group-name/GID lookup and supplementary membership context while `lastlog -u` input is validated.
- **Risks / edge signals**:
  - Membership differences vs `gshadow` may be intentional; tests relying on strict parity could fail.
  - Presence of both legacy/system and user-defined groups can expose parser assumptions about ID ranges.
- **Study notes**:
  - Check which IDs/usernames in the test are considered “invalid” and whether failure is from user lookup vs ID range checks.

### FILE: `sources/base-system/shadow/tests/log/lastlog/07_lastlog-u_ID_invalid/config/etc/gshadow`
- **Purpose**: Shadow-group fixture complementing `etc/group` for the same test case.
- **Important symbols/config**:
  - Most group passwords locked (`*`), with a few using `x` (`crontab`, `Debian-exim`).
  - Admin/member fields populated selectively (for example `adm`, `tty`, `fax`, `cdrom`, `floppy`).
- **Dependencies**:
  - Group names must match `etc/group`.
  - Consumed by shadow suite utilities when secure group metadata is needed.
- **Integration role**:
  - Adds privileged group metadata; helps ensure tooling behaves with mixed admin/member and password-state patterns.
- **Risks / edge signals**:
  - Non-identical membership/admin data vs `group` can trigger surprising behavior in tools expecting synchronized entries.
- **Study notes**:
  - Verify whether this specific `lastlog` test actually reads `gshadow` or only needs name-resolution consistency.

### FILE: `sources/base-system/shadow/tests/log/lastlog/07_lastlog-u_ID_invalid/config/etc/passwd`
- **Purpose**: Primary user-account fixture for resolving usernames/UIDs in the invalid-`-u` test.
- **Important symbols/config**:
  - Includes system accounts and normal users `foo` (UID 1000), `bar` (1001), `baz` (1002).
  - `nobody` at UID/GID `65534`; service account `Debian-exim` with `/bin/false`.
  - Varied shells/homes to simulate realistic account set.
- **Dependencies**:
  - Usernames must map to `shadow` entries.
  - Primary GIDs should exist in `group`.
- **Integration role**:
  - Core lookup source for `lastlog -u` argument parsing and account existence checks.
- **Risks / edge signals**:
  - Sparse but mixed UID ranges may expose off-by-one or signed/unsigned handling for invalid numeric IDs.
- **Study notes**:
  - Compare tested `-u` inputs against this UID set to distinguish “nonexistent valid-form UID” vs “syntactically invalid UID”.

### FILE: `sources/base-system/shadow/tests/log/lastlog/07_lastlog-u_ID_invalid/config/etc/shadow`
- **Purpose**: Password-aging/auth-state fixture paired with `passwd`.
- **Important symbols/config**:
  - Root has a real hash; most system users are locked with `*`; several regular/service users locked with `!`.
  - Consistent aging fields (`12977`/`12991`, `0:99999:7`) across entries.
- **Dependencies**:
  - One-to-one username mapping with `passwd` is required.
  - Parsed by shadow-aware account utilities in the test environment.
- **Integration role**:
  - Ensures account records are complete enough for shadow tools even when authentication state varies.
- **Risks / edge signals**:
  - Any missing/misaligned username between `passwd` and `shadow` would cause hard failures unrelated to `-u` invalid-ID logic.
- **Study notes**:
  - For this test, auth lock state is likely secondary; focus on whether user/UID validation happens before shadow auth data is consulted.

