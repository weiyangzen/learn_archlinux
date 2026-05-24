# Research: sources/base-system/shadow/tests/grouptools/gpasswd/30_gpasswd_lock_password-no_gshadow_file/config/etc/gshadow

Source group: `group-005855-e40892b97000`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/30_gpasswd_lock_password-no_gshadow_file/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `gpasswd` test case focused on group-password locking behavior.
- **Important symbols/config**: Standard 4-field format `name:passwd:GID:members`; most passwords are `x` (shadowed). `users:x:100:foo` makes `foo` a supplementary member of `users`. `foo:x:1000:` defines `foo`’s primary group.
- **Dependencies**: Must align with `passwd` (usernames/primary GIDs) and ideally with `gshadow` (group names/password metadata).
- **Integration role**: `gpasswd` reads/writes this file directly; test assertions likely inspect password-field transitions and membership stability.
- **Risks**: Cross-file drift (e.g., group present here but missing in `gshadow`) can change failure mode from “lock behavior” to “database inconsistency handling.”
- **Study notes**: This fixture is Debian-like, intentionally small but realistic enough to exercise parser and writeback logic.

## `sources/base-system/shadow/tests/grouptools/gpasswd/30_gpasswd_lock_password-no_gshadow_file/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same test scenario.
- **Important symbols/config**: 4-field format `name:passwd:admins:members`; mostly `*` (no valid group password). `crontab:x::` and `Debian-exim:x::` are notable non-`*` entries. `foo:*::` exists.
- **Dependencies**: Should correspond to `/etc/group` names; parser behavior depends on exact entry presence and password tokens.
- **Integration role**: `gpasswd` usually prefers `gshadow` for group passwords; in a “no gshadow file” test (from directory name), this file is likely a seed or control artifact before removal/absence is simulated.
- **Risks**: Apparent mismatch (`users` exists in `group` but not here) may intentionally test resilience, but can also mask the specific lock-password objective.
- **Study notes**: Key semantic axis is token meaning (`*`, `x`) and how `gpasswd` migrates/falls back when secure group DB is unavailable.

## `sources/base-system/shadow/tests/grouptools/gpasswd/30_gpasswd_lock_password-no_gshadow_file/config/etc/passwd`
- **Purpose**: User identity fixture needed for name/GID resolution during group-tool operations.
- **Important symbols/config**: Standard 7-field passwd format. `foo:x:1000:1000:::/bin/false` matches group `foo` (GID 1000). Service users and system accounts mirror a Debian-style base.
- **Dependencies**: Must stay consistent with `/etc/group` for primary GIDs and referenced usernames.
- **Integration role**: Supports account existence checks and membership semantics when `gpasswd` validates targets.
- **Risks**: If `foo` or system users diverge from group files, test could fail for identity-resolution reasons instead of group-password logic.
- **Study notes**: `foo` is the main non-system actor; `/bin/false` indicates non-login test account.

## `sources/base-system/shadow/tests/grouptools/gpasswd/30_gpasswd_lock_password-no_gshadow_file/config/etc/shadow`
- **Purpose**: Secure password fixture for user accounts, completing NSS-like test state.
- **Important symbols/config**: `!` for locked logins (`Debian-exim`, `foo`), `*` for non-login/system entries, hashed root password present. Standard aging fields included.
- **Dependencies**: Coupled with `/etc/passwd` usernames; not directly a group DB, but part of realistic auth environment.
- **Integration role**: Ensures toolchain runs in a coherent shadow-enabled setup; prevents unrelated auth parsing errors during group-tool tests.
- **Risks**: Semantics of `!` vs `*` are implementation-sensitive; stale assumptions across shadow versions can affect expected outcomes.
- **Study notes**: For this work item, user password state is mostly background context; group/gshadow interaction is the primary test surface.

