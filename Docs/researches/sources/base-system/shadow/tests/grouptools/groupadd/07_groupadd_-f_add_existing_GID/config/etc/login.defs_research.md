# Research: sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/config/etc/login.defs

Source group: `group-006035-5cf107685dc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/config/etc/group)
- **Purpose:** Seed `groupadd` test state for scenario “`-f` with an already-used GID”.
- **Important symbols/configuration:** Contains many baseline system groups plus `foo:x:1003:`. `1003` is the key collision target. `GID_MIN`/`GID_MAX` constraints come from `login.defs`.
- **Dependencies:** Must stay consistent with `gshadow` group-name set; indirectly related to `passwd` via primary GID references.
- **Integration role:** Core input file that `groupadd` reads/writes; test likely validates force behavior when requested GID already exists.
- **Risks:** Any accidental change to `foo` or its GID alters test semantics; mismatched group lists vs `gshadow` can cause failures unrelated to `-f`.
- **Study notes:** Track pre/post diff of this file first when debugging expected fallback GID allocation behavior.

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/config/etc/gshadow)
- **Purpose:** Shadow-group companion fixture for group metadata/password/admin/member fields.
- **Important symbols/configuration:** Includes `foo:*::` matching `group`. Most entries use `*`; `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must remain one-to-one aligned with `group` entries by group name.
- **Integration role:** `groupadd` updates this alongside `group`; test harness expects both files coherent after execution.
- **Risks:** Name drift between `group` and `gshadow` creates false negatives that look like `groupadd` logic bugs.
- **Study notes:** For this case, focus less on password markers and more on structural parity with `group`.

### [config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/config/etc/login.defs)
- **Purpose:** Policy/config fixture that controls ID allocation behavior for shadow tools.
- **Important symbols/configuration:** `GID_MIN 100`, `GID_MAX 60000` are the critical knobs for fallback group ID selection; `UID_*` settings are present but secondary here.
- **Dependencies:** Consumed by `groupadd` during automatic/non-conflicting GID selection.
- **Integration role:** Determines what “next valid GID” means when `-f` suppresses conflict failure.
- **Risks:** Changing GID range shifts expected output and can silently break assertions.
- **Study notes:** If expected GID differs from observed, verify `login.defs` parsing and range boundaries before checking group-file logic.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/config/etc/passwd)
- **Purpose:** Baseline account database fixture for the test environment.
- **Important symbols/configuration:** Standard system users plus `Debian-exim`; primary GIDs map to existing groups.
- **Dependencies:** Coupled with `shadow` by username set; coupled with `group` by primary GID references.
- **Integration role:** Mostly environmental context; `groupadd` target behavior is group-centric, but account/group consistency matters for realism.
- **Risks:** Inconsistent user/group IDs can introduce side effects in tool behavior or validation scripts.
- **Study notes:** No direct `foo` user here, reinforcing that `foo` is a pure group-collision fixture.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/07_groupadd_-f_add_existing_GID/config/etc/shadow)
- **Purpose:** Password-aging/auth fixture paired with `passwd`.
- **Important symbols/configuration:** One hashed root entry, mostly locked (`*`) system accounts, `Debian-exim` set to `!`.
- **Dependencies:** Username set must match `passwd`.
- **Integration role:** Peripheral to `groupadd` logic; included to make the test rootfs-like and internally consistent.
- **Risks:** Username mismatch with `passwd` can break setup scripts and obscure groupadd-specific failures.
- **Study notes:** Treat as supporting fixture; only investigate if test setup/teardown fails before `groupadd` execution.

