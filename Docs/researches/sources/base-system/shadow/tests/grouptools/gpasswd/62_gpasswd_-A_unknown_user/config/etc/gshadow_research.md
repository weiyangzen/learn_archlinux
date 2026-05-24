# Research: sources/base-system/shadow/tests/grouptools/gpasswd/62_gpasswd_-A_unknown_user/config/etc/gshadow

Source group: `group-005981-ecde41df3560`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/62_gpasswd_-A_unknown_user/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `gpasswd -A <unknown_user>` negative test.
- **Important symbols/config**: Standard 4-field group records (`name:passwd:gid:members`), with many system groups plus local `foo:x:1000:` and memberships like `adm`/`lp`/`users` including `foo`.
- **Dependencies**: Must align with `/etc/passwd` for member name resolution and with `/etc/gshadow` for admin/member state used by `gpasswd`.
- **Integration role**: Input state that `gpasswd` reads/rewrites; expected to remain unchanged when `-A` references a nonexistent user.
- **Risks**: Some member data differs from `gshadow` (intentional in fixtures, but easy to misread as corruption). Test behavior may be sensitive to exact ordering/content.
- **Study notes**: Confirm in test driver which target group is modified and which nonexistent username is passed; verify no mutation assertions on this file.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/62_gpasswd_-A_unknown_user/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture for validating `gpasswd` admin assignment failure path.
- **Important symbols/config**: 4-field gshadow format (`name:passwd:admins:members`); admin-bearing entries like `fax:*:foo:foo`, `cdrom:*:foo:foo`; mixed password markers (`*`, `x`).
- **Dependencies**: Coupled to `/etc/group` group names and to `/etc/passwd` usernames (`foo` and system users).
- **Integration role**: Primary source `gpasswd` uses for `-A` admin updates; unknown admin user should trigger validation failure before write.
- **Risks**: Cross-file inconsistencies (for example `users` membership differs from `/etc/group`) can affect tooling that assumes strict sync. Mixed `*`/`x` markers may exercise parser edge behavior.
- **Study notes**: Check whether test expects specific stderr text, exit code, and unchanged admin fields after failed `-A`.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/62_gpasswd_-A_unknown_user/config/etc/passwd`
- **Purpose**: User database fixture used to validate whether `gpasswd -A` supplied usernames exist.
- **Important symbols/config**: Includes `root`, many service accounts, `Debian-exim`, and local `foo:x:1000:1000`; shells mostly `/bin/sh`, with some disabled (`/bin/false`).
- **Dependencies**: Must stay consistent with `/etc/shadow` for account entries and with `/etc/group`/`/etc/gshadow` for group member/admin names.
- **Integration role**: Lookup source for “known user vs unknown user” decision in gpasswd code path.
- **Risks**: If fixture user set changes, the “unknown user” chosen by the test could accidentally become valid and invalidate the negative test.
- **Study notes**: Identify the exact username passed in this test case and ensure it is absent here.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/62_gpasswd_-A_unknown_user/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture companion to `/etc/passwd`; mostly needed for a realistic NSS-style account set.
- **Important symbols/config**: Standard shadow fields; system accounts mostly `*`, `Debian-exim` and `foo` locked (`!`), root has an MD5-style hash.
- **Dependencies**: One-to-one account names with `/etc/passwd`.
- **Integration role**: Likely incidental for this specific `gpasswd -A` validation, but required by full test environment setup.
- **Risks**: Legacy hash format and fixed aging values are historical fixtures; not a security posture issue here, but can confuse modern expectations.
- **Study notes**: For this case, verify whether shadow is read at all by the tested path; if not, treat as environment completeness data rather than assertion target.

