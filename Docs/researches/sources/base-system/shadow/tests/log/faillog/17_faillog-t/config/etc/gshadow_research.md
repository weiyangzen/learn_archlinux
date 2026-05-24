# Research: sources/base-system/shadow/tests/log/faillog/17_faillog-t/config/etc/gshadow

Source group: `group-006359-8851b247a3fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/log/faillog/17_faillog-t/config/etc/group`
- **Purpose**: Group database fixture for `shadow` test case `faillog/17_faillog-t`; defines GIDs and supplemental memberships used during test execution.
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, `adm`, `sudo`, etc.) plus test user group `foo:x:1000:`.
  - Memberships for `foo` and `root` are intentionally spread across multiple groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - Includes high GID sentinel-style entry `nogroup:x:65534:`.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and usernames.
  - Should be cross-validated against `gshadow` for admin/member consistency.
- **Integration role**: Provides group-resolution context for account/login-related behavior under test (including permission/membership lookups that may influence logging tools).
- **Risks**:
  - Divergence from `gshadow` can create ambiguous expected behavior.
  - If parser assumptions differ (empty member lists, ordering), test brittleness can appear.
- **Study notes**: Compare each group line with `gshadow` to identify intentional inconsistencies used as edge cases.

## `sources/base-system/shadow/tests/log/faillog/17_faillog-t/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group`; models group passwords/admins/members for the same test environment.
- **Important symbols/configuration**:
  - Predominantly `*` locked group passwords.
  - Notable unlocked marker lines with `x` for `crontab` and `Debian-exim`.
  - Contains explicit admin/member tuples (for example `fax:*:foo:foo`, `cdrom:*:foo:foo`).
- **Dependencies**:
  - Semantic pairing with `/etc/group` names and membership fields.
  - Consumer tools must handle `gshadow` precedence/merging rules.
- **Integration role**: Exercises how tooling behaves when secure-group metadata is present, including admin/member interpretations beyond plain `/etc/group`.
- **Risks**:
  - Inconsistencies vs `group` (for example `tty` has member `foo` here but not in `group`) may cause nondeterminism if code path preference changes.
  - `x` vs `*` handling can vary across implementations.
- **Study notes**: Track whether the test expects strict consistency checks or tolerant parsing when `group` and `gshadow` disagree.

## `sources/base-system/shadow/tests/log/faillog/17_faillog-t/config/etc/passwd`
- **Purpose**: User account fixture defining UID/GID, homes, and shells for the faillog test sandbox.
- **Important symbols/configuration**:
  - Test users: `foo` (UID/GID 1000), `bar` (1001), `baz` (1002).
  - Mix of login-capable shells (`/bin/sh`, `/bin/bash`) and blocked/system shells (`/bin/false` for `Debian-exim`).
  - Includes service/system users and `nobody` (`65534`).
- **Dependencies**:
  - Username and UID/GID links to `shadow` and `group`.
  - Shell/home settings may affect whether login attempts are considered valid by surrounding tooling.
- **Integration role**: Source of account identity for faillog-related operations; determines which principals exist and how they map to password and group records.
- **Risks**:
  - Missing/misaligned shadow or group entries for a passwd user can trigger error branches.
  - Presence of disabled shells may alter test outcomes if login simulation does shell checks.
- **Study notes**: Focus on `foo/bar/baz` paths, since these are likely the intended actors for faillog assertions.

## `sources/base-system/shadow/tests/log/faillog/17_faillog-t/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture for passwd users in this test case.
- **Important symbols/configuration**:
  - `root` has real hash (`$1$...`), many system users are `*` (non-login), and `bar`/`Debian-exim`/`foo`/`baz` use `!` (locked).
  - Uniform aging policy fields (`min=0`, `max=99999`, `warn=7`) across entries.
  - Date field values (`12977`, `12991`) are fixed historical-style constants for deterministic behavior.
- **Dependencies**:
  - Must cover users from `passwd`; entry type (`hash`, `*`, `!`) drives auth path outcomes.
  - Interacts with faillog logic that records failed attempts for locked/invalid credentials.
- **Integration role**: Core auth-state input that likely defines which login attempts should fail and be logged in this test.
- **Risks**:
  - Behavior differences between `*` and `!` handling across PAM/shadow consumers can affect expected logs.
  - Any missing shadow entry for passwd accounts can switch from “auth fail” to “account unknown” semantics.
- **Study notes**: For faillog-focused analysis, map each test actor to shadow state (`valid hash` vs `locked` vs `nologin`) before interpreting expected log deltas.

