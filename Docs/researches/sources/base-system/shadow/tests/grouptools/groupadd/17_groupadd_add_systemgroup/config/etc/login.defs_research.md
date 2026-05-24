# Research: sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/login.defs

Source group: `group-006075-630f750a8277`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/group)
- **Purpose:** Seed `/etc/group` fixture for `groupadd` system-group test; defines pre-existing group namespace and occupied GIDs.
- **Important symbols/config:** Standard Debian-like system groups (`root`, `daemon`, `sudo`, `www-data`, etc.), regular `users` at GID `100`, `nogroup` at `65534`, plus `crontab:101` and `Debian-exim:102`.
- **Dependencies:** Must stay consistent with paired [gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/gshadow) entries by group name.
- **Integration role:** Primary input DB that `groupadd` edits; test likely asserts new system group placement against current GID occupancy.
- **Risks:** Name/order mismatches with `gshadow`, duplicate GIDs, or fixture drift can make test failures look like `groupadd` regressions.
- **Study notes:** Given [login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/login.defs) (`SYS_GID_MIN 500`, `GID_MIN 1000`), expected system-group allocation behavior is likely in the `500..999` band (inference).

### [sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/gshadow)
- **Purpose:** Shadow-group companion fixture for `/etc/group`, storing secure group password/admin/member fields.
- **Important symbols/config:** Most groups have `*` (locked/disabled group password); `crontab` and `Debian-exim` use `x`; admin/member lists are empty.
- **Dependencies:** One-to-one alignment with [group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/group) names is required for coherent group DB state.
- **Integration role:** `groupadd` and related shadow tools may update both group and gshadow; fixture verifies dual-file behavior.
- **Risks:** Missing corresponding entries or inconsistent password markers may trigger tool warnings or unexpected code paths.
- **Study notes:** Mixed `*`/`x` markers indicate this fixture preserves distro-realistic variance rather than a normalized synthetic state.

### [sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/login.defs)
- **Purpose:** Policy fixture controlling default UID/GID allocation and account-management behavior for shadow tools.
- **Important symbols/config:** `SYS_GID_MIN 500`, `GID_MIN 1000`, `GID_MAX 60000`; `UID_MIN 1000`; password-aging defaults; many PAM-obsoleted options documented.
- **Dependencies:** Read by `groupadd` logic to choose default GID ranges when CLI does not override.
- **Integration role:** Critical determinant for this specific test (`add_systemgroup`), since system-group creation semantics depend on `SYS_GID_*` and regular `GID_*` boundaries.
- **Risks:** If parser behavior or defaults change between shadow versions, test expectations can become version-sensitive.
- **Study notes:** `SYS_GID_MAX` is not explicitly set here, so upper bound behavior depends on tool defaults (important when reproducing failures).

### [sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/passwd)
- **Purpose:** Baseline user-account fixture for a realistic system state during group tool tests.
- **Important symbols/config:** Service accounts mapped to matching low UID/GID pairs; `nobody` at `65534`; `Debian-exim` user at UID/GID `102`.
- **Dependencies:** Should align with [shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/shadow) by username and with [group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/group) for primary GIDs.
- **Integration role:** Not the direct target of `groupadd`, but stabilizes NSS/account context for integration-style tests.
- **Risks:** UID/GID mismatches across fixture files can create side effects that obscure the groupadd-focused assertion.
- **Study notes:** Presence of `/bin/false` and non-login shells reflects service-account realism useful for broader test suites.

### [sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/shadow)
- **Purpose:** Secure password-aging fixture paired with `/etc/passwd`.
- **Important symbols/config:** `root` has hashed password; most system users `*` (locked), `Debian-exim` has `!`; aging fields generally `0:99999:7`.
- **Dependencies:** One-to-one username alignment with [passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/17_groupadd_add_systemgroup/config/etc/passwd).
- **Integration role:** Indirect for `groupadd`; provides complete account DB so tests run in a coherent “real system” fixture.
- **Risks:** Legacy hash format and static aging epochs can be portability noise if tests unexpectedly validate auth-related behavior.
- **Study notes:** This file mostly acts as environmental ballast; groupadd-specific assertions should not depend on its password content unless test harness does extra account checks.

