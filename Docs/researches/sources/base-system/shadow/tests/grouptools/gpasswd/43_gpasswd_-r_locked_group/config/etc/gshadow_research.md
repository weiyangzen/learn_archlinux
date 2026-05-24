# Research: sources/base-system/shadow/tests/grouptools/gpasswd/43_gpasswd_-r_locked_group/config/etc/gshadow

Source group: `group-005907-b50ea5f2082b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/43_gpasswd_-r_locked_group/config/etc/group`
- Purpose: Primary group database fixture for this `gpasswd` test case; defines group IDs and member lists that `gpasswd` will read/update.
- Important symbols/config:
  - Format: `group_name:passwd_placeholder:GID:members`.
  - Test-relevant groups/users include `foo` (GID 1000), `users` (contains `foo`), and multiple groups where `foo` appears (`adm`, `lp`, `fax`, `floppy`).
  - Many system groups mirror a Debian-like baseline, giving realistic parser coverage.
- Dependencies: Must stay consistent with `etc/gshadow` for same group names and expected membership/admin semantics.
- Integration role: Acts as one half of group state for `gpasswd`; likely compared against `gshadow` after `-r` operations.
- Risks:
  - Membership/admin drift vs `gshadow` can make results ambiguous.
  - Non-empty member lists in many groups increase side effects if test target is not isolated.
- Study notes: Treat this as fixture input, not canonical OS policy; focus on cross-file deltas before/after test execution.

### `sources/base-system/shadow/tests/grouptools/gpasswd/43_gpasswd_-r_locked_group/config/etc/gshadow`
- Purpose: Secure group database fixture controlling group passwords/admins for the locked-group `gpasswd -r` scenario.
- Important symbols/config:
  - Format: `group_name:passwd:admins:members`.
  - Most groups use `*` in password field (locked/disabled style state).
  - `crontab` and `Debian-exim` use `x`, which stands out from the dominant locked pattern.
  - `foo:*::` indicates the `foo` group is already in locked-style state.
- Dependencies: Coupled to `etc/group` names and (ideally) members; consumed by shadow-utils group tools.
- Integration role: Likely the authoritative target for password-state mutation during `gpasswd -r` and subsequent synchronization behavior.
- Risks:
  - Inconsistencies with `group` can hide whether failures are from lock-state handling or sync behavior.
  - Mixed password markers (`*` vs `x`) may encode edge conditions; changing them can invalidate test intent.
- Study notes: For this test family, track second-field transitions precisely; that field is the core signal for lock/remove-password behavior.

### `sources/base-system/shadow/tests/grouptools/gpasswd/43_gpasswd_-r_locked_group/config/etc/passwd`
- Purpose: User account fixture providing UID/GID identities referenced by group membership.
- Important symbols/config:
  - Format: `user:passwd_placeholder:UID:GID:gecos:home:shell`.
  - `foo:x:1000:1000::/home/foo:/bin/false` is the main non-system test user.
  - Includes required system accounts (`root`, `daemon`, `www-data`, `Debian-exim`, etc.) to keep NSS/user lookups realistic.
- Dependencies: Must align with `etc/group`/`etc/gshadow` member names; primary GIDs should exist in `group`.
- Integration role: Supports identity resolution for membership/admin validation inside `gpasswd` tooling.
- Risks:
  - Missing user/group correspondences would create lookup errors unrelated to `gpasswd -r`.
  - Login shell values (`/bin/false` for `foo`) are likely irrelevant here but can affect broader test reuse.
- Study notes: Key check is name/ID coherence, not authentication policy.

### `sources/base-system/shadow/tests/grouptools/gpasswd/43_gpasswd_-r_locked_group/config/etc/shadow`
- Purpose: Password-aging/auth fixture for users; mostly background context so account lookups behave like a real system.
- Important symbols/config:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash; most system accounts are `*` (non-login).
  - `Debian-exim` and `foo` use `!` (explicitly locked).
- Dependencies: Must match usernames from `etc/passwd`.
- Integration role: Indirect for `gpasswd`; mainly ensures complete `/etc` identity set in the test root.
- Risks:
  - If usernames drift from `passwd`, tools may fail early on account parsing rather than group logic.
  - Aging fields are old/static and should not be interpreted as current policy.
- Study notes: For this work item, `shadow` is supporting fixture context; group behavior is driven primarily by `group` + `gshadow`.

