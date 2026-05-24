# Research: sources/base-system/shadow/tests/usertools/44_usermod-l_existing_username/config/etc/gshadow

Source group: `group-007483-613af3848a53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/44_usermod-l_existing_username/config/etc/group`
- **Purpose**: Group database fixture for a `usermod -l` negative test (`existing_username`), providing baseline group memberships before rename attempt.
- **Important symbols/config**: Standard system groups plus `foo:x:1000:` and `foo2:x:1001:`; supplemental memberships include `foo` in `adm`, `lp`, `fax`, `floppy`, `users`.
- **Dependencies**: Must align with usernames and primary GIDs in `passwd`; should be mirrored semantically by `gshadow` entries.
- **Integration role**: Lets the test verify that a rename collision (`foo` -> `foo2`) does not incorrectly rewrite group member lists or group names.
- **Risks**: Drift between `group` and `gshadow` membership fields can cause failures unrelated to `usermod -l`; duplicated/legacy distro groups may hide minimal repro intent.
- **Study notes**: Focus on whether any entry contains literal username tokens that would need rename propagation in success paths; this fixture is useful for asserting “no mutation on failure.”

### `sources/base-system/shadow/tests/usertools/44_usermod-l_existing_username/config/etc/gshadow`
- **Purpose**: Shadow-group fixture paired with `group`, including admin/member lists and lock markers.
- **Important symbols/config**: Most entries use `*`; `crontab` and `Debian-exim` use `x`; explicit members/admins for `sys`, `adm`, `lp`, `fax`, `cdrom`, `floppy`; `foo` and `foo2` groups present.
- **Dependencies**: Must stay synchronized with `group` names and expected memberships; consumed by shadow utilities when group shadow support is enabled.
- **Integration role**: Ensures `usermod` behavior is validated against both public and shadow group metadata when username rename is rejected.
- **Risks**: Intentional inconsistencies vs `group` (for realism) can complicate assertions; parser sensitivity to field positions (`admins:members`) can create subtle test breakage.
- **Study notes**: Verify which assertions inspect `gshadow` directly vs only command exit/status; that determines how strict fixture consistency must be.

### `sources/base-system/shadow/tests/usertools/44_usermod-l_existing_username/config/etc/passwd`
- **Purpose**: Core account fixture for rename-collision scenario, defining two real test users: `foo` and `foo2`.
- **Important symbols/config**: `foo:x:1000:1000` and `foo2:x:1001:1001` are both present; shells for test users are `/bin/false`; system accounts resemble Debian-style defaults.
- **Dependencies**: Usernames/GIDs must match `group`; username set must match `shadow`.
- **Integration role**: Primary source for detecting `new login already exists` behavior in `usermod -l`; rename should fail because target `foo2` already exists.
- **Risks**: If either test user entry is altered/removed, scenario semantics change; UID/GID remaps could accidentally turn this into a different class of test.
- **Study notes**: Collision is name-based, not UID-based; keep both accounts distinct to avoid ambiguous diagnostics.

### `sources/base-system/shadow/tests/usertools/44_usermod-l_existing_username/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture corresponding to `passwd` users for the same negative rename test.
- **Important symbols/config**: `foo` and `foo2` entries exist with `!` (locked password); root has a hash; typical aging fields (`12977`, `0`, `99999`, `7`).
- **Dependencies**: Must maintain one-to-one username mapping with `passwd`; field format must be parseable by shadow tools.
- **Integration role**: Confirms rename-failure path does not alter shadow entries for either source or target username.
- **Risks**: Historical day counts may look stale but usually harmless; malformed lock/hash fields can fail setup before `usermod` logic is reached.
- **Study notes**: For this testcase, account existence is the key signal; password state is secondary but still must be syntactically valid to avoid false negatives.

