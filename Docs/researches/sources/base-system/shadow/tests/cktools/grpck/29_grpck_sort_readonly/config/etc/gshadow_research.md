# Research: sources/base-system/shadow/tests/cktools/grpck/29_grpck_sort_readonly/config/etc/gshadow

Source group: `group-004918-b6a9f157f586`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/grpck/29_grpck_sort_readonly/config/etc/group`
- **Purpose**: Test fixture for `grpck` group-database validation in a `sort_readonly` scenario.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - Most entries use `x` in password field, empty member lists.
  - Notably ordered so high GID `nogroup:65534` appears before lower GIDs `crontab:101` and `Debian-exim:102` (likely intentional unsorted condition).
- **Dependencies**:
  - Must align by group name with `config/etc/gshadow`.
  - GIDs should map to primary GIDs used in `config/etc/passwd` (e.g., `games:60`, `man:12`, `Debian-exim:102`, `nogroup:65534`).
- **Integration role**:
  - Primary input for `grpck`; likely used to trigger sort/order diagnostics while validating behavior under read-only constraints.
- **Risks**:
  - If test logic assumes strict ordering semantics, fixture ordering is central and easy to break accidentally.
  - Empty member lists reduce coverage for member-validation branches.
- **Study notes**:
  - Focus on whether `grpck` reports ordering issues but avoids mutation in read-only mode.

## `sources/base-system/shadow/tests/cktools/grpck/29_grpck_sort_readonly/config/etc/gshadow`
- **Purpose**: Shadow group companion fixture for `grpck` consistency checks against `/etc/group`.
- **Important symbols/config**:
  - Format: `name:passwd:admins:members`.
  - Most entries use `*`; `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty across all records.
- **Dependencies**:
  - One-to-one name correspondence expected with `config/etc/group`.
  - Ordering mirrors `/etc/group`, including trailing `crontab`/`Debian-exim`.
- **Integration role**:
  - Enables cross-file consistency checks (`group` vs `gshadow`) during `grpck`.
- **Risks**:
  - Password-field variation (`*` vs `x`) may be deliberate; changing it could alter expected diagnostics.
- **Study notes**:
  - Verify test expectations about acceptable gshadow password tokens and ordering preservation in read-only runs.

## `sources/base-system/shadow/tests/cktools/grpck/29_grpck_sort_readonly/config/etc/passwd`
- **Purpose**: User database fixture providing UID/GID context for group checks.
- **Important symbols/config**:
  - Standard `/etc/passwd` entries with system users.
  - Primary GIDs align with many groups in `/etc/group` (e.g., `www-data:33`, `backup:34`, `Debian-exim:102`, `nobody:65534`).
  - `Debian-exim` shell is `/bin/false`.
- **Dependencies**:
  - References group IDs defined in `config/etc/group`.
  - Account names correspond to `config/etc/shadow`.
- **Integration role**:
  - Supports `grpck` validation paths that rely on user/group coherence, even with empty group member lists.
- **Risks**:
  - Partial account set (not all groups have matching users) is normal for system fixtures but can confuse assumptions in custom checks.
- **Study notes**:
  - Track which checks in `grpck` use primary GID linkage vs explicit group member fields.

## `sources/base-system/shadow/tests/cktools/grpck/29_grpck_sort_readonly/config/etc/shadow`
- **Purpose**: Password-aging/auth companion fixture for `/etc/passwd`.
- **Important symbols/config**:
  - Standard `/etc/shadow` format with aging fields.
  - `root` has a real MD5-crypt style hash (`$1$...`), most service users are locked with `*`, `Debian-exim` uses `!`.
- **Dependencies**:
  - Name correspondence with `config/etc/passwd`.
  - Indirectly supports full account-database realism for tool behavior in this fixture set.
- **Integration role**:
  - Likely not the primary target of `grpck`, but included as part of a coherent NSS-style test environment.
- **Risks**:
  - Real hash material in test data can be sensitive if reused elsewhere; keep fixture scoped.
- **Study notes**:
  - Useful for distinguishing account lock token handling (`*` vs `!`) in broader account-tool tests, though group checks may ignore most fields.

