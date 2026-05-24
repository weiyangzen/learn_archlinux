# Research: sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/login.defs

Source group: `group-006083-bd95ae6f7398`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [`sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/group)
- **Purpose:** Primary group database fixture for a `groupadd -r` exhaustion scenario.
- **Important symbols/config:** `foo1:x:300:` and `foo2:x:301:` occupy the entire system-GID window configured in `login.defs` (`SYS_GID_MIN=300`, `SYS_GID_MAX=301`).
- **Dependencies:** Parsed together with `login.defs` for allocation policy and with `gshadow` for consistency checks.
- **Integration role:** Establishes “no free system GID remains” precondition so `groupadd -r` should fail on allocation.
- **Risks:** If any hidden fallback range is used by build/runtime config, expected failure may not occur.
- **Study notes:** Verify expected exit code/message for “no more system GIDs” and confirm allocator scans this range exactly.

### [`sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/gshadow)
- **Purpose:** Shadow-group database fixture paired with `etc/group`.
- **Important symbols/config:** Most entries are locked (`*`), with `crontab`/`Debian-exim` using `x`; contains `foo:*::` while `foo1`/`foo2` are not present.
- **Dependencies:** Consumed by shadow group tools alongside `etc/group`.
- **Integration role:** Supplies secondary group metadata during `groupadd` path and possible consistency validation.
- **Risks:** `group`/`gshadow` mismatch can introduce alternate failure modes (consistency error) that may mask GID-exhaustion intent.
- **Study notes:** Check whether this specific test expects/ignores db inconsistency warnings.

### [`sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/login.defs`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/login.defs)
- **Purpose:** Policy fixture controlling ID allocation and defaults for shadow utilities.
- **Important symbols/config:** `SYS_GID_MIN 300`, `SYS_GID_MAX 301` (critical); regular group window `GID_MIN 1000`, `GID_MAX 1001`.
- **Dependencies:** Read by `groupadd` to choose candidate GIDs for `-r` (system group creation).
- **Integration role:** Defines the tight system-GID range that is intentionally pre-exhausted by `etc/group`.
- **Risks:** If parser falls back to compiled defaults (bad parse/unsupported key), test semantics drift.
- **Study notes:** Confirm precedence/order of `SYS_GID_*` vs `GID_*` in the `-r` code path.

### [`sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/passwd)
- **Purpose:** Baseline account database to provide a realistic `/etc` state for tool execution.
- **Important symbols/config:** Standard system users plus `Debian-exim` (`uid/gid 102`); no normal users in `UID_MIN` range.
- **Dependencies:** Expected to align with `etc/shadow`; indirectly relevant for NSS/account sanity in tests.
- **Integration role:** Prevents unrelated account-resolution errors while testing group allocation behavior.
- **Risks:** Any user/group mismatch could cause unrelated failures during setup or helper checks.
- **Study notes:** Cross-check username coverage against `etc/shadow` (appears complete).

### [`sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/19_groupadd_-r_no_more_system_GID/config/etc/shadow)
- **Purpose:** Password-aging/authentication shadow database for the passwd fixture.
- **Important symbols/config:** `root` has a hash; service accounts mostly locked (`*` or `!`), with consistent aging fields.
- **Dependencies:** Must remain synchronized with `etc/passwd` usernames.
- **Integration role:** Completes minimal valid auth/account environment so group-tool tests focus on GID logic.
- **Risks:** Missing or mismatched shadow entries could fail early in utilities that validate account databases.
- **Study notes:** Security strength of hash is irrelevant here; structural consistency is the key test concern.

