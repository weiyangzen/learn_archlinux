# Research: sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/data/gshadow

Source group: `group-007189-d63d06786e66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/data/group`
- **Purpose:** Fixture for `/etc/group` in a shadow-utils test case (`userdel` + subid behavior).
- **Important symbols/config:**
  - Standard Debian-like system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`).
  - Membership examples (`sys` and `adm` include `root`).
  - Includes service groups like `crontab` (101) and `Debian-exim` (102).
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Provides group namespace/state before `userdel` operations; supports integrity checks after deletion.
- **Risks:** Name/GID drift versus `passwd`/`gshadow` can cause false test failures unrelated to subuid logic.
- **Study notes:** Verify whether target user for deletion is expected here or created later by test harness.

### FILE: `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/data/gshadow`
- **Purpose:** Fixture for `/etc/gshadow` paired with `group`.
- **Important symbols/config:**
  - Most entries use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x`, indicating password data expected elsewhere conventionally.
  - Admin/member fields mostly empty; some include `root` for admin/member alignment with `group`.
- **Dependencies:** Must match `group` entry names exactly; parser behavior depends on field count/order.
- **Integration role:** Ensures group-shadow consistency during `userdel` test execution.
- **Risks:** Any mismatch with `group` may fail early in account DB validation, masking subid-specific assertions.
- **Study notes:** Check whether test asserts updates to `gshadow` or only validates absence of corruption.

### FILE: `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/data/passwd`
- **Purpose:** Fixture for `/etc/passwd` user database state.
- **Important symbols/config:**
  - System accounts only (`root`, `daemon`, `www-data`, `Debian-exim`, etc.); no obvious regular login user.
  - `Debian-exim` uses `/bin/false`; many service users use `/bin/sh`.
  - UID/GID pairings include edge/system values (`nobody` at `65534`).
- **Dependencies:** Must align with `group` (primary GIDs) and `shadow` (same usernames).
- **Integration role:** Primary source for `userdel` target resolution and UID-linked subid cleanup behavior.
- **Risks:** If intended deletion target is absent here, test likely creates it dynamically; misunderstanding this can misread test intent.
- **Study notes:** Locate test driver/setup to see when the “one subuid range” user is introduced.

### FILE: `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/data/shadow`
- **Purpose:** Fixture for `/etc/shadow` password-aging/auth metadata.
- **Important symbols/config:**
  - `root` has an MD5-style hash (`$1$...`), others mostly locked (`*`) or disabled (`!` for `Debian-exim`).
  - Aging fields look uniform for service users (`lastchg 12977`, `min 0`, `max 99999`, `warn 7`).
- **Dependencies:** Username set must match `passwd`; parser expects 9 colon-separated fields.
- **Integration role:** Completes account DB realism so `userdel` exercises normal shadow-utils file handling paths.
- **Risks:** Legacy hash format in fixture is test-only acceptable but could confuse security reviews if read out of context.
- **Study notes:** Confirm whether test checks shadow entry deletion for target user in addition to subuid effects.

### FILE: `sources/base-system/shadow/tests/subids/53_userdel_one_subuid_range/data/subuid`
- **Purpose:** Fixture for `/etc/subuid` subordinate UID allocations.
- **Important symbols/config:** File is empty in this snapshot.
- **Dependencies:** Consumed by subid management code paths in shadow-utils (`userdel` cleanup logic).
- **Integration role:** Likely baseline before test setup injects one range, or a case asserting no-op behavior when no ranges exist.
- **Risks:** Test name says “one_subuid_range” but fixture is empty; behavior depends on setup steps not shown here.
- **Study notes:** Highest-priority follow-up is the test script/assert file to confirm when/where the single subuid range is created and expected to be removed.

