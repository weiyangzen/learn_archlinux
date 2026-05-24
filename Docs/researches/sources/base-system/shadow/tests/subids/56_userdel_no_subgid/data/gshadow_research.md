# Research: sources/base-system/shadow/tests/subids/56_userdel_no_subgid/data/gshadow

Source group: `group-007201-9a6c07f479a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/data/group`
- **Purpose:** Fixture `group` database for a Shadow test case (`56_userdel_no_subgid`), defining system groups and GIDs.
- **Important symbols/config:** Standard `name:passwd:GID:members` format; includes many Debian-style system groups; explicit memberships for `root` in `sys`, `adm`, `lp`.
- **Dependencies:** Must stay consistent with `gshadow` group names/GIDs and with `passwd` users’ primary GIDs.
- **Integration role:** Baseline group state used by the test harness when running `userdel` behavior with subid-related inputs.
- **Risks:** If group names/GIDs drift from `gshadow` or `passwd`, test failures may reflect fixture inconsistency instead of product behavior.
- **Study notes:** No obvious custom groups for a target deletable user; this looks like a minimal system-account baseline.

### FILE: `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/data/gshadow`
- **Purpose:** Secure-group companion fixture to `group`, used for group admin/member metadata.
- **Important symbols/config:** `name:passwd:admins:members`; mostly `*` (no usable group password), with `sys/adm/lp` member `root`; `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must track `group` entries 1:1 by name and ordering expectations in tooling.
- **Integration role:** Ensures group-side auth/admin data is present so user/group operations run against realistic paired files.
- **Risks:** Any mismatch with `group` can cause parser/sync errors or misleading test outcomes.
- **Study notes:** Data is intentionally sparse; emphasizes structural validity over complex membership scenarios.

### FILE: `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/data/passwd`
- **Purpose:** Fixture `passwd` database containing system accounts for test execution.
- **Important symbols/config:** Standard `name:x:UID:GID:gecos:home:shell`; mostly service/system users; `Debian-exim` has `/bin/false`; `nobody` uses `65534`.
- **Dependencies:** Primary GIDs should exist in `group`; usernames should align with `shadow`.
- **Integration role:** Input identity set on which `userdel` and subid logic operate.
- **Risks:** Missing target non-system user may limit scenario scope to system-account behavior; UID/GID mismatches would invalidate test assumptions.
- **Study notes:** No ordinary interactive user appears in this snapshot; fixture is deliberately lean.

### FILE: `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/data/shadow`
- **Purpose:** Fixture `shadow` credential/aging database paired with `passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; most accounts `*` (non-login), `Debian-exim` is locked (`!`), root has an MD5-style hash marker (`$1$...`).
- **Dependencies:** Username alignment with `passwd` is required.
- **Integration role:** Provides account lock/password-aging state so account deletion logic runs with realistic shadow metadata present.
- **Risks:** Legacy hash format in fixture could be mistaken as policy guidance (it is test data); username drift vs `passwd` would break test semantics.
- **Study notes:** Aging fields are uniform (`0:99999:7`) for most entries, suggesting credential policy is not the focus of this test.

### FILE: `sources/base-system/shadow/tests/subids/56_userdel_no_subgid/data/subuid`
- **Purpose:** Subordinate UID mapping fixture.
- **Important symbols/config:** File is empty.
- **Dependencies:** Interacts conceptually with subid handling (`subuid`/`subgid`) in `userdel` tests.
- **Integration role:** Encodes “no subordinate UID allocations present” condition for this case.
- **Risks:** Empty file can be interpreted differently from missing file by some code paths; test meaning depends on harness expectations.
- **Study notes:** Together with directory name `no_subgid`, this strongly signals a negative-path scenario around absent subid mappings.

