# Research: sources/base-system/shadow/tests/subids/01_useradd_no_subids/config/etc/gshadow

Source group: `group-006979-fa0626b8b333`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/01_useradd_no_subids/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a test sandbox before running `useradd` in a “no subids” scenario.
- **Important symbols/config:**
  - Standard group format `name:x:GID:members`.
  - `x` in field 2 indicates group password data is delegated to `/etc/gshadow`.
  - Mostly system groups (low GIDs), plus `users` (`100`) and `nogroup` (`65534`), no explicit member lists.
- **Dependencies:** Must stay consistent with `/etc/gshadow` group names/GIDs and with `/etc/passwd` primary GIDs.
- **Integration role:** Defines canonical group namespace so test outcomes are about subid behavior, not missing groups.
- **Risks:** Debian-like static group set may encode distro assumptions; changes can cause unrelated test diffs.
- **Study notes:** Compare post-test file diff to confirm only expected user/group mutations happen.

### `sources/base-system/shadow/tests/subids/01_useradd_no_subids/config/etc/gshadow`
- **Purpose:** Secure group metadata companion to `/etc/group` for the same fixture.
- **Important symbols/config:**
  - Format `name:passwd:admins:members`.
  - Most entries use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x`, a notable non-`*` special value in this fixture.
- **Dependencies:** Group names must match `/etc/group` exactly.
- **Integration role:** Ensures group-password semantics are defined so `useradd` tests run in realistic NSS/shadow conditions.
- **Risks:** Any name mismatch with `/etc/group` can create false failures unrelated to subids.
- **Study notes:** Verify whether test logic cares about `*` vs `x`; it may be fixture realism rather than assertion target.

### `sources/base-system/shadow/tests/subids/01_useradd_no_subids/config/etc/passwd`
- **Purpose:** Initial account database fixture with only system/service users.
- **Important symbols/config:**
  - Format `name:x:UID:GID:GECOS:home:shell`.
  - No normal interactive user besides `root`; many service shells are `/bin/sh`, `sync`, or `/bin/false`.
  - `Debian-exim` and `nobody` included; high UID `65534` present.
- **Dependencies:** UID/GID references must align with `/etc/group` and password state in `/etc/shadow`.
- **Integration role:** Provides a controlled pre-state so created users and ID allocation effects are attributable to test actions.
- **Risks:** Reordering or editing IDs can affect allocator behavior and make assertions brittle.
- **Study notes:** Track inserted UID/GID for newly added user and ensure no unintended system-account edits.

### `sources/base-system/shadow/tests/subids/01_useradd_no_subids/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `/etc/passwd`.
- **Important symbols/config:**
  - Format `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most service accounts use `*` (locked); `Debian-exim` uses `!`; `root` has empty password field.
  - Aging fields are mostly fixed (`12977`, `0`, `99999`, `7`) for determinism.
- **Dependencies:** Usernames must match `/etc/passwd`.
- **Integration role:** Keeps authentication state explicit so `useradd` behavior is evaluated without auth-config noise.
- **Risks:** Empty `root` password is safe only in isolated test environments; dangerous if reused elsewhere.
- **Study notes:** Confirm test assertions do not accidentally depend on specific `lastchg` values unless intended.

### `sources/base-system/shadow/tests/subids/01_useradd_no_subids/config/etc/subgid`
- **Purpose:** Subordinate GID database fixture for the test case.
- **Important symbols/config:** File is intentionally empty.
- **Dependencies:** Used by shadow tools that manage subordinate ID ranges.
- **Integration role:** Establishes “no preexisting subgid allocations” baseline.
- **Risks:** Ambiguity between “empty file” and “missing file” behavior in some tools; this fixture explicitly chooses empty-present.
- **Study notes:** Key assertion target: whether `useradd` leaves this file unchanged in this scenario.

### `sources/base-system/shadow/tests/subids/01_useradd_no_subids/config/etc/subuid`
- **Purpose:** Subordinate UID database fixture for the test case.
- **Important symbols/config:** File is intentionally empty.
- **Dependencies:** Consumed by `useradd`/shadow subid allocation logic.
- **Integration role:** Mirrors `subgid` to represent a clean “no subids assigned” starting state.
- **Risks:** Test behavior may differ if environment/tooling auto-creates ranges despite empty baseline.
- **Study notes:** Primary check is post-run diff: no unintended `name:start:count` entries unless the test explicitly expects them.

