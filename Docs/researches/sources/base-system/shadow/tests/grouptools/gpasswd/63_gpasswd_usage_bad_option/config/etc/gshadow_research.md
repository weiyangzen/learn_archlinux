# Research: sources/base-system/shadow/tests/grouptools/gpasswd/63_gpasswd_usage_bad_option/config/etc/gshadow

Source group: `group-005985-69e0b9427142`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/63_gpasswd_usage_bad_option/config/etc/group`
- **Purpose**: Static group database fixture for test `63_gpasswd_usage_bad_option`, giving `gpasswd` a realistic `/etc/group` to parse while validating bad-option usage behavior.
- **Important symbols/config**:
  - Standard 4-field group format: `name:passwd:GID:members`.
  - Mostly empty member lists, so test focus stays on option parsing rather than membership mutation.
  - Includes common system groups plus `crontab` and `Debian-exim` with explicit GIDs (`101`, `102`).
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - Implicitly tied to `passwd` via primary GIDs used by accounts.
- **Integration role**: Baseline NSS-style group source for a hermetic test root under `config/etc`.
- **Risks**:
  - Name/GID drift vs `passwd` or `gshadow` can cause failures unrelated to “bad option” handling.
  - Adding members could introduce side effects in tests that inspect output diffs.
- **Study notes**:
  - Good minimal-realistic fixture pattern: broad group coverage, low semantic noise.
  - For usage-error tests, data richness matters less than structural validity.

### `sources/base-system/shadow/tests/grouptools/gpasswd/63_gpasswd_usage_bad_option/config/etc/gshadow`
- **Purpose**: Secure group shadow fixture paired with `/etc/group`, ensuring `gpasswd` can open/validate group shadow state even when invocation is invalid.
- **Important symbols/config**:
  - 4-field format: `group:passwd:admins:members`.
  - Most groups use `*` (locked/no direct group password); `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty throughout.
- **Dependencies**:
  - One-to-one group-name alignment with `/etc/group` is required.
  - Consumed by `gpasswd` code paths that check or update group credentials/admin lists.
- **Integration role**: Companion authority for group-password/admin metadata in the test environment.
- **Risks**:
  - Mismatch with `/etc/group` can trigger parse/sync errors that mask option-parsing assertions.
  - Different lock markers (`*`, `x`, `!`) may change branch behavior in some tools.
- **Study notes**:
  - Fixture intentionally avoids populated admins/members to isolate CLI validation behavior.
  - Useful reference for how shadow tests keep writable structures syntactically complete.

### `sources/base-system/shadow/tests/grouptools/gpasswd/63_gpasswd_usage_bad_option/config/etc/passwd`
- **Purpose**: Account database fixture so user/group lookups succeed during `gpasswd` test execution.
- **Important symbols/config**:
  - Standard 7-field passwd entries.
  - Contains root, system users, `nobody`, and `Debian-exim`; shells mostly non-interactive (`/bin/sh`, `/bin/false`).
  - Primary GIDs align with defined groups (e.g., `www-data:33`, `Debian-exim:102`).
- **Dependencies**:
  - Requires matching GIDs in `/etc/group`.
  - Paired with `/etc/shadow` for password-aging/auth metadata.
- **Integration role**: Provides UID/GID identity context for any account resolution `gpasswd` or helper libs perform.
- **Risks**:
  - UID/GID inconsistencies can produce lookup failures unrelated to tested bad-option path.
  - Missing service users may break tests if harness assumes Debian-like baseline identities.
- **Study notes**:
  - Classic Debian-style minimal passwd snapshot, useful for deterministic low-level account tool testing.

### `sources/base-system/shadow/tests/grouptools/gpasswd/63_gpasswd_usage_bad_option/config/etc/shadow`
- **Purpose**: Shadow password fixture backing `/etc/passwd` for completeness of auth/account files in test sandbox.
- **Important symbols/config**:
  - 9-field shadow format with aging values (`lastchg:min:max:warn...`).
  - `root` has a hash; most system accounts use `*` (disabled), `Debian-exim` uses `!` (locked).
  - Uniform aging defaults (`0:99999:7`) across entries.
- **Dependencies**:
  - Username alignment with `/etc/passwd` is mandatory.
  - May be opened by account-management libraries even when test target is group-tool usage output.
- **Integration role**: Prevents incidental failures from missing shadow state when tools initialize account backends.
- **Risks**:
  - Username mismatch vs `passwd` causes hard errors and can invalidate test intent.
  - Real hash material in fixtures is sensitive style-wise (even if test-only); avoid reuse elsewhere.
- **Study notes**:
  - Demonstrates common test strategy: provide full `/etc` quartet (`passwd/group/shadow/gshadow`) so parser and lockfile paths are stable while testing CLI argument errors.

