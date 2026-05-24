# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/29_chgpasswd-e_no_gshadow_entry/config/etc/gshadow

Source group: `group-005732-68707884bc40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/29_chgpasswd-e_no_gshadow_entry/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `chgpasswd` grouptools test case.
- **Important symbols/config**: Standard `name:x:GID:members` entries; includes system groups plus `crontab` (GID 101) and `Debian-exim` (GID 102).
- **Dependencies**: Must align with `/etc/gshadow` for group-security metadata and with `/etc/passwd` for primary GID references.
- **Integration role**: Defines authoritative group list that `chgpasswd` will target when applying group password changes.
- **Risks/edge signals**: Contains `lp` group, which is absent in paired `gshadow`; this mismatch is likely the core precondition for the “no gshadow entry” scenario.
- **Study notes**: Track one-to-one group name presence between `group` and `gshadow`; this test fixture appears to intentionally violate it for at least one group.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/29_chgpasswd-e_no_gshadow_entry/config/etc/gshadow`
- **Purpose**: Shadow-group fixture (`/etc/gshadow`) used to validate behavior when a group entry is missing.
- **Important symbols/config**: `name:passwd:admins:members`; mostly `*` (locked/unused group password field), with `crontab:x::` and `Debian-exim:x::`.
- **Dependencies**: Should mirror `/etc/group` group names; consumed by shadow-utils group password tooling.
- **Integration role**: Secondary authority for secure group password/admin/member metadata during `chgpasswd` execution.
- **Risks/edge signals**: Missing `lp` entry despite `lp` existing in `/etc/group`; this can trigger failure/skip/special handling paths depending on `chgpasswd` logic.
- **Study notes**: Focus on how `chgpasswd -e` handles encrypted input when target group exists in `group` but not in `gshadow`.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/29_chgpasswd-e_no_gshadow_entry/config/etc/passwd`
- **Purpose**: User database fixture providing account and primary GID context.
- **Important symbols/config**: Classic system users; `Debian-exim` uses `/bin/false`; `nobody` uses UID/GID 65534.
- **Dependencies**: Primary GIDs should resolve in `/etc/group`; authentication aging/password state lives in `/etc/shadow`.
- **Integration role**: Indirect support fixture; ensures user/group namespace looks realistic while testing group password behavior.
- **Risks/edge signals**: If any primary GID lacked a group entry, test behavior could be confounded; in this snapshot, key GIDs appear represented.
- **Study notes**: Not the direct mutation target for `chgpasswd` grouptools, but needed for coherent NSS-style account context in tests.

### `sources/base-system/shadow/tests/grouptools/chgpasswd/29_chgpasswd-e_no_gshadow_entry/config/etc/shadow`
- **Purpose**: Password-shadow fixture for users in the test environment.
- **Important symbols/config**: `root` has a hash (`$1$...`), most system accounts `*`, `Debian-exim` is `!`; includes aging fields.
- **Dependencies**: Must correspond to `/etc/passwd` usernames; separate from group password state in `/etc/gshadow`.
- **Integration role**: Environmental completeness; ensures account password backend exists while the test focuses on group password tooling.
- **Risks/edge signals**: Real hash material in fixture can be sensitive in non-test contexts; otherwise typical locked-service-account setup.
- **Study notes**: Distinguish user password path (`passwd`/`shadow`) from group password path (`group`/`gshadow`) to avoid mixing failure causes during analysis.

