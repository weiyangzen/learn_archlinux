# Research: sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/login.defs

Source group: `group-006020-263b0c54abfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/group)
- **Purpose:** Baseline group database fixture for a `groupadd` test focused on `-K GID_MIN` behavior.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, etc.), regular-group range already occupied at `100` (`users`), `101` (`crontab`), `102` (`Debian-exim`), plus sentinel `nogroup:65534`.
- **Dependencies:** Must stay consistent with `gshadow` entries; interacts with `login.defs` `GID_MIN/GID_MAX` when `groupadd` computes next GID.
- **Integration role:** Primary source of truth for existing GIDs; test likely verifies allocation/override logic against these occupied IDs.
- **Risks:** Any missing/extra line or reordered GID can change expected next-GID result and make test nondeterministic.
- **Study notes:** Pay attention to collision window around 100–102; that range is the key signal for this test case.

### [sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/gshadow)
- **Purpose:** Shadow group metadata fixture paired with `group`.
- **Important symbols/config:** One line per group; mostly locked (`*`), with `crontab` and `Debian-exim` using `x`; empty admin/member lists.
- **Dependencies:** Must mirror group names in `group`; consumed by shadow-utils when creating/updating groups.
- **Integration role:** Ensures `groupadd` updates both visible and shadow group stores in test environment.
- **Risks:** Name mismatch with `group` can fail operations or trigger inconsistent-state errors.
- **Study notes:** This file is structurally simple; correctness is mostly 1:1 name parity with `group`.

### [sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/login.defs)
- **Purpose:** Policy fixture controlling ID allocation and account defaults for shadow tools.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, plus many Debian-default auth/logging settings.
- **Dependencies:** Read by `groupadd`/`useradd`; `-K key=value` in test name suggests runtime override of `GID_MIN` against this baseline.
- **Integration role:** Defines default GID search floor unless overridden; central to expected result of this scenario.
- **Risks:** Editing unrelated defaults can introduce side effects in broader tool behavior; changing `GID_MIN` breaks test intent.
- **Study notes:** For this case, treat non-GID settings as background; `GID_MIN/GID_MAX` are the critical controls.

### [sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/passwd)
- **Purpose:** Minimal user account fixture for a realistic `/etc` dataset.
- **Important symbols/config:** System users mapped to existing groups; includes `Debian-exim` and `nobody`.
- **Dependencies:** Indirectly tied to `group` via primary GIDs; supports tool behavior expecting coherent NSS-style files.
- **Integration role:** Not the direct target of `groupadd`, but provides consistency for test harness environment.
- **Risks:** UID/GID mismatches versus `group` can cause validation noise unrelated to GID allocation logic.
- **Study notes:** Use as integrity context, not as primary assertion surface for this test.

### [sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/03_groupadd_add_group_-K_GID_MIN/config/etc/shadow)
- **Purpose:** Password-aging/auth shadow fixture paired with `passwd`.
- **Important symbols/config:** Locked service accounts (`*`/`!`), root hash present, uniform aging values (`99999:7` pattern).
- **Dependencies:** Must align with `passwd` usernames; usually read by login/auth paths rather than group creation.
- **Integration role:** Completes realistic account state for isolated test root; reduces false failures from missing standard files.
- **Risks:** Real-looking hash material in fixtures can be sensitive in other contexts; username mismatch with `passwd` breaks coherence.
- **Study notes:** Mostly orthogonal to `groupadd -K GID_MIN`; verify only structural consistency, not password semantics.

