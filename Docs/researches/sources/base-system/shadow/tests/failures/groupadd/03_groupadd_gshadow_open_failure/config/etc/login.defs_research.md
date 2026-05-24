# Research: sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/config/etc/login.defs

Source group: `group-005265-4a9513e0f805`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `groupadd` failure test case; provides an existing group database before the test triggers a `gshadow` open-path failure.
- **Important symbols/config:** Standard `name:x:GID:members` entries; includes system groups and explicit high/low GIDs (`0`, `100`, `65534`), plus `crontab`/`Debian-exim` to mirror a realistic distro state.
- **Dependencies:** Parsed by shadow-utils group database code (`groupadd`, `grpck` paths) and libc NSS file backend behavior.
- **Integration role:** Used alongside fixture `gshadow`, `login.defs`, `passwd`, `shadow` so `groupadd` runs in a coherent account namespace while specifically failing on `gshadow` handling.
- **Risks:** If this file diverges from `gshadow` group names/GIDs, failures may be from consistency errors instead of the intended open failure.
- **Study notes:** Check whether test assertions depend on next allocatable GID from this exact set.

### `sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture expected to be opened/updated by `groupadd`; central to this failure scenario.
- **Important symbols/config:** `name:passwd:admins:members` format; mostly locked `*`, with `crontab` and `Debian-exim` using `x`; membership/admin fields empty.
- **Dependencies:** `groupadd`/libshadow gshadow I/O path (`open`, parse, lock/update semantics).
- **Integration role:** Provides nominal valid `gshadow` content so test can isolate an *open failure* condition (likely induced externally via permissions/path setup in test harness).
- **Risks:** Minor format mistakes can shift failure mode from I/O open failure to parse/validation failure.
- **Study notes:** Confirm test harness manipulates file accessibility (mode/ownership/missing file) rather than content.

### `sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/config/etc/login.defs`
- **Purpose:** Configuration fixture for shadow tools behavior under test environment.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000` define automatic GID allocation range; logging/auth defaults (`FAILLOG_ENAB`, `SYSLOG_SU_ENAB`, etc.) mostly incidental here.
- **Dependencies:** Parsed by shadow-utils config loader; affects `groupadd` defaults and policy decisions.
- **Integration role:** Stabilizes environment so `groupadd` has deterministic policy inputs while the test targets `gshadow` open failure handling.
- **Risks:** Changed `GID_MIN/GID_MAX` can alter code path (allocation failures/collisions) and mask the intended failure.
- **Study notes:** For this test family, `GID_*` is usually the key setting; many other directives are inert for `groupadd`.

### `sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/config/etc/passwd`
- **Purpose:** Minimal realistic `/etc/passwd` fixture to complete account database context.
- **Important symbols/config:** Service/system accounts with matching primary GIDs; includes `Debian-exim` and `nobody`; shell mix (`/bin/sh`, `/bin/false`).
- **Dependencies:** Read by shadow/NSS routines when resolving user/group relationships during account tool execution.
- **Integration role:** Prevents unrelated lookup failures and keeps fixture internally consistent with `/etc/group`.
- **Risks:** UID/GID mismatches against group file could produce side effects in validation tooling, confusing failure attribution.
- **Study notes:** No direct `groupadd` write target, but necessary for realistic chroot-style test environments.

### `sources/base-system/shadow/tests/failures/groupadd/03_groupadd_gshadow_open_failure/config/etc/shadow`
- **Purpose:** Password-shadow fixture paired with `passwd`, mainly to provide full system account state.
- **Important symbols/config:** Standard `login:hash:lastchg:min:max:warn:inactive:expire:flag`; mostly locked `*`, one disabled `!`, root has legacy hash.
- **Dependencies:** Parsed by shadow account utilities and potentially by common initialization checks in test harness.
- **Integration role:** Completes `/etc` auth dataset consistency; not the direct failure trigger for this `groupadd` case.
- **Risks:** Real hash material in fixtures can be sensitive in other contexts; here it appears synthetic/legacy but still should be treated as test-only data.
- **Study notes:** If tests unexpectedly touch auth aging logic, these fields can affect behavior; otherwise mostly background fixture state.

