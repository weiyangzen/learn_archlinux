# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/16_chpasswd_password_NONE/config/etc/gshadow

Source group: `group-007607-7f233a4e7d00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/16_chpasswd_password_NONE/config/etc/group`
- **Purpose**: Static group database fixture for a `shadow` PAM test scenario (`chpasswd_password_NONE`), providing deterministic GID/name mapping.
- **Important symbols/config**: Standard `group` format `name:passwd:GID:members`; nearly all entries use `x` (shadowed group password), empty member lists, and classic low/system GIDs plus `nogroup:65534`.
- **Dependencies**: Consumed with matching `passwd`/`gshadow` fixtures by tools that parse NSS-style local files (`chpasswd`, account/group lookup paths, PAM-backed user tooling).
- **Integration role**: Establishes baseline system-like groups so password-change behavior can be tested without host `/etc/group` variance.
- **Risks**: Fixture is distro-era specific (Debian-style accounts like `Debian-exim`), so tests may encode assumptions about exact group set/GIDs.
- **Study notes**: Check cross-file consistency for names/GIDs vs `passwd` primary groups and `gshadow` entries; empty membership is intentional and keeps focus on password/auth behavior.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/16_chpasswd_password_NONE/config/etc/gshadow`
- **Purpose**: Shadowed group-password companion to `group`, enabling realistic secure-group metadata in the test fixture.
- **Important symbols/config**: `gshadow` format `name:passwd:admins:members`; most entries are `*` (no usable group password), with empty admin/member fields. `crontab` and `Debian-exim` use `x` instead of `*`.
- **Dependencies**: Must align with `group` names; parsed by shadow utilities and group-management code paths.
- **Integration role**: Ensures group password/admin state is explicit and local to test sandbox, avoiding system contamination.
- **Risks**: Mixed use of `*` and `x` can affect semantics in some parsers/tool versions; inconsistency sensitivity is a likely test edge.
- **Study notes**: Verify whether the specific test expects any behavior from group password sentinels (`*` vs `x`) or only requires presence/parseability.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/16_chpasswd_password_NONE/config/etc/passwd`
- **Purpose**: User account fixture defining login names, UID/GID, home, and shell for the PAM `chpasswd` test environment.
- **Important symbols/config**: `passwd` format `name:x:UID:GID:GECOS:home:shell`; password field is `x` (deferred to `shadow`), mostly system/service users, `root` present, `nobody` UID/GID `65534`, `Debian-exim` shell `/bin/false`.
- **Dependencies**: Coupled with `shadow` (password aging/hash state) and `group` (primary GID mappings).
- **Integration role**: Provides canonical account list that `chpasswd`/PAM logic will target or validate during test execution.
- **Risks**: Limited user set means behavior for non-system interactive users is not represented; distro-specific service accounts may reduce portability of expectations.
- **Study notes**: Cross-check each `GID` exists in `group`; confirm shells/homes imply non-login service accounts except root.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/16_chpasswd_password_NONE/config/etc/shadow`
- **Purpose**: Sensitive password/aging fixture used by `chpasswd` PAM tests to validate password update semantics.
- **Important symbols/config**: `shadow` format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-style hash (`$1$...`), most others are `*` (locked/no password), `Debian-exim` is `!` (locked), aging fields largely `0:99999:7`.
- **Dependencies**: Must align by username with `passwd`; interpreted by shadow utilities and PAM modules during password changes.
- **Integration role**: Core state file for asserting how `chpasswd` handles special password markers and aging metadata under PAM.
- **Risks**: MD5 hash marker for root is cryptographically obsolete (fine for fixture, but can bias assumptions); sentinel distinctions (`*` vs `!` vs real hash) are parser/behavior critical and version-sensitive.
- **Study notes**: For this test family, focus on how “no password” markers interact with PAM policy and whether updates preserve/replace aging fields consistently.

