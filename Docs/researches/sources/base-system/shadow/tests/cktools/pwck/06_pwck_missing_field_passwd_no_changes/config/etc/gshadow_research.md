# Research: sources/base-system/shadow/tests/cktools/pwck/06_pwck_missing_field_passwd_no_changes/config/etc/gshadow

Source group: `group-004955-21baf7280814`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/06_pwck_missing_field_passwd_no_changes/config/etc/group`
- **Purpose**: Group database fixture for a `pwck` test case; provides group-side context while passwd/shadow integrity is checked.
- **Important symbols/configuration**: Standard `name:passwd:gid:members` lines; most entries are well-formed (`x` in password field), but `foo:x` is malformed (missing `gid` and `members` fields).
- **Dependencies**: Should align with `gshadow` by group name; indirectly affects passwd checks where a user primary GID must exist.
- **Integration role**: Enables cross-file validation pressure in the scenario (not just passwd syntax), especially for user `foo` with `gid=1000` in passwd but no valid `gid=1000` group entry here.
- **Risks**: Malformed `foo` line can trigger fatal/early-stop style behavior in check tools, potentially masking later warnings.
- **Study notes**: This file deliberately mixes realistic system groups with one structural corruption to test tool behavior under broken group metadata.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/06_pwck_missing_field_passwd_no_changes/config/etc/gshadow`
- **Purpose**: Shadow-group companion file for `group`, used to keep name-level group shadow data present during checks.
- **Important symbols/configuration**: Four-field format `group:passwd:admins:members`; mostly `*` (locked/no usable group password), with `crontab` and `Debian-exim` using `x`; `foo:*::` is structurally valid.
- **Dependencies**: Name consistency with `group` entries (including `foo`) is the key dependency.
- **Integration role**: Prevents the test from being only “missing gshadow entry” noise; keeps focus on malformed passwd/group fields rather than absent gshadow names.
- **Risks**: `group` is malformed for `foo` while `gshadow` is valid for `foo`; mismatch in structural quality across paired files can produce multiple diagnostics.
- **Study notes**: Useful to isolate parser behavior differences: group parser strictness vs gshadow parser strictness.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/06_pwck_missing_field_passwd_no_changes/config/etc/passwd`
- **Purpose**: Primary target fixture for this test case (`missing_field_passwd_no_changes`).
- **Important symbols/configuration**: Canonical passwd format `name:passwd:uid:gid:gecos:home:shell`; user `foo` is `foo:x:1000:1000::` (only 6 fields, missing final shell field), intentionally malformed.
- **Dependencies**: Username parity with `shadow`; primary GID should resolve in `group` (here `1000` does not resolve due to malformed `foo` group entry).
- **Integration role**: Drives the core condition: passwd entry with wrong field count, likely the trigger for “no changes” behavior in this specific test scenario.
- **Risks**: Wrong field count is typically a hard-format error; downstream checks for that user may be skipped or reduced.
- **Study notes**: Compare with adjacent test variants (e.g., “keep” vs “no_changes”) to understand expected interaction mode (prompt/decision/read-only) when encountering malformed passwd lines.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/06_pwck_missing_field_passwd_no_changes/config/etc/shadow`
- **Purpose**: Authentication-shadow companion to passwd, ensuring each passwd user has a shadow entry.
- **Important symbols/configuration**: Standard 9-field shadow lines; system users use `*` (locked), `foo` uses `!` (explicitly locked), root has a hash; day counters and aging fields are populated.
- **Dependencies**: Must stay username-synchronized with passwd; here entries match including `foo`.
- **Integration role**: Keeps passwd/shadow mapping intact so the test emphasizes passwd field corruption rather than missing shadow mapping.
- **Risks**: If passwd parser treats malformed `foo` as invalid line, shadow `foo` may become effectively orphaned during checks, yielding secondary warnings.
- **Study notes**: This file is intentionally clean/consistent, acting as a control surface against the malformed passwd/group data.

