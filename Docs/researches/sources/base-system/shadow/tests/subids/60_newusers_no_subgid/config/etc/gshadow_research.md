# Research: sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/gshadow

Source group: `group-007215-681ba88b6f64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/group`
- **Purpose:** Seed `/etc/group` for this test fixture with a realistic Debian-like baseline of system groups.
- **Important symbols/configuration:** Standard `name:x:GID:members` entries; key IDs include `root(0)`, `users(100)`, `nogroup(65534)`, plus service groups like `www-data(33)` and `Debian-exim(102)`.
- **Dependencies:** Must stay coherent with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/passwd ) primary GIDs and with [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/gshadow ) group names.
- **Integration role:** Provides group namespace against which `newusers` and subid-related behavior is exercised.
- **Risks:** Any UID/GID mismatch across files can cause failures unrelated to subid logic; duplicate/missing group names can invalidate fixture assumptions.
- **Study notes:** This file is broad baseline data, not minimal-test-only data; breadth helps catch accidental interactions.

### FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/gshadow`
- **Purpose:** Companion secure group database for the same baseline group set.
- **Important symbols/configuration:** `group:password_field:admins:members`; most entries use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Name set should mirror [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/group ).
- **Integration role:** Ensures group-security metadata exists so account-management tools operate in normal mode during tests.
- **Risks:** Drift from `group` causes parser/update errors; differing lock markers (`*` vs `x`) may affect edge-path behavior if test manipulates group passwords.
- **Study notes:** Presence/consistency is likely more important here than specific admin/member lists (all empty).

### FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/passwd`
- **Purpose:** Seed `/etc/passwd` with system/service users for fixture realism.
- **Important symbols/configuration:** Standard `name:x:UID:GID:gecos:home:shell`; includes `root`, system daemons, `nobody(65534)`, and `Debian-exim(102)` with `/bin/false`.
- **Dependencies:** Primary GIDs must exist in [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/group ); usernames should match [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/shadow ).
- **Integration role:** Baseline identity database used by `newusers` operations in this subid scenario.
- **Risks:** UID/GID collisions or missing shadow entries can break tests before subid codepaths are reached.
- **Study notes:** No regular human users are precreated; this keeps fixture focused on system-state transformations.

### FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/shadow`
- **Purpose:** Secure password-aging companion for the passwd fixture.
- **Important symbols/configuration:** `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`; mostly `*` (disabled), `Debian-exim` uses `!`, `root` has empty password field.
- **Dependencies:** Username set should align with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/passwd ).
- **Integration role:** Allows `newusers` and related shadow tools to run with a complete account database model.
- **Risks:** Empty root password field may be security-sensitive outside isolated tests; inconsistent date/aging fields can trigger unrelated validation issues.
- **Study notes:** Aging values are largely uniform, suggesting fixture stability over realism in password policy variance.

### FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/subgid`
- **Purpose:** Define starting subordinate GID allocations for subid testing.
- **Important symbols/configuration:** File is empty (no allocations).
- **Dependencies:** Read/updated by shadow subid logic during `newusers` workflows.
- **Integration role:** Critical precondition for a “no_subgid” case: tests behavior when no subordinate GID ranges are preconfigured.
- **Risks:** If harness expects file existence vs content, missing trailing newline/true emptiness can matter; behavior may differ from “file absent” scenarios.
- **Study notes:** Empty file indicates intentional state, not missing fixture data.

### FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/subuid`
- **Purpose:** Define starting subordinate UID allocations for subid testing.
- **Important symbols/configuration:** File is empty (no allocations).
- **Dependencies:** Used alongside `subgid` by subid allocation codepaths.
- **Integration role:** Establishes clean baseline with no subordinate UID ranges before test actions.
- **Risks:** If test intent is specifically “no subgid,” empty `subuid` too may broaden scenario scope; interpretation depends on unseen test driver.
- **Study notes:** Together with empty `subgid`, this fixture models fully unallocated subordinate-ID state.

