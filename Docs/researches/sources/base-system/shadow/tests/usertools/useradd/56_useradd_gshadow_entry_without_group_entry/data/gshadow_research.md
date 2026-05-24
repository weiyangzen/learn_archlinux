# Research: sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/data/gshadow

Source group: `group-007920-e340373aec7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/data/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/data/group)
- **Purpose**: Baseline `/etc/group` fixture for a `useradd` regression test around group/gshadow consistency.
- **Important symbols/config**: Standard `name:x:GID:members` layout; includes `foo:x:1000:` and many system groups.
- **Dependencies**: Must align with `passwd` primary GIDs and mostly mirror `gshadow` group names.
- **Integration role**: Provides the authoritative group list used when `useradd` checks/creates group metadata.
- **Risks**: Deliberate inconsistency with `gshadow` (there is no `test` group here) is central to test behavior; accidental normalization would invalidate test intent.
- **Study notes**: Compare this file against `gshadow` to identify orphan secure-group entries.

### [sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/data/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/data/gshadow)
- **Purpose**: Baseline `/etc/gshadow` fixture to exercise `useradd` handling when secure-group data exists without matching `/etc/group` data.
- **Important symbols/config**: `group:passwd:admins:members`; mostly `*` locked entries, `foo:!::`, and key orphan entry `test:x::`.
- **Dependencies**: Parsed together with `/etc/group`; semantic pairing of group names is expected by account tools.
- **Integration role**: Introduces the fault condition for test `56_useradd_gshadow_entry_without_group_entry`.
- **Risks**: Inconsistent passwd markers (`*`, `x`, `!`) may trigger different code paths; the orphan `test` entry is the critical trigger.
- **Study notes**: The `test` entry appears only here, making this file the main anomaly source.

### [sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/data/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/data/passwd)
- **Purpose**: Baseline `/etc/passwd` user database for the same test environment.
- **Important symbols/config**: `name:x:UID:GID:gecos:home:shell`; includes `foo:x:1000:1000::/tmp/foo:/bin/foobar`.
- **Dependencies**: GID values must resolve via `/etc/group`; usernames must align with `/etc/shadow`.
- **Integration role**: Supplies existing accounts so `useradd` behavior can be tested in a realistic populated system state.
- **Risks**: Nonstandard shell path (`/bin/foobar`) is synthetic fixture data and could affect unrelated validation paths in stricter environments.
- **Study notes**: `foo` user/group pairing (UID/GID 1000) is consistent with `group` and `shadow` fixtures.

### [sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/data/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/56_useradd_gshadow_entry_without_group_entry/data/shadow)
- **Purpose**: Baseline `/etc/shadow` fixture with password lock/aging metadata.
- **Important symbols/config**: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `foo:!:@TODAY@:0:99999:7:12:13849:` uses `@TODAY@` token.
- **Dependencies**: Must match usernames from `passwd`; test harness likely substitutes `@TODAY@` at runtime.
- **Integration role**: Ensures user aging/password state is deterministic while testing group/gshadow edge handling.
- **Risks**: If `@TODAY@` substitution is skipped, parser/logic may fail or produce date-sensitive nondeterminism.
- **Study notes**: Most system accounts are locked (`*`/`!`), reinforcing that this is a controlled test fixture, not a live system snapshot.

