# Research: sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/gshadow

Source group: `group-007091-654effdec0a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for a `shadow` test case focused on `usermod` + subid behavior.
- **Important symbols/configuration:** Standard `name:x:GID:members` entries; user `foo` appears in multiple supplemental groups (`adm`, `lp`, `fax`, `floppy`, `users`) and has primary private group `foo:x:1000:`.
- **Dependencies:** Must align with `passwd` (user `foo`, GID 1000) and usually with `gshadow` group names.
- **Integration role:** Provides group-state control so the test can isolate subid-range mutation effects from unrelated account/group failures.
- **Risks:** Group/gshadow membership mismatches can affect `usermod` behavior or error paths; fixture includes broad memberships that may hide minimal-cause failures.
- **Study notes:** Verify post-test whether only subid files changed, or whether group membership normalization was unexpectedly triggered.

### FILE: [sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/gshadow)
- **Purpose:** Shadow-group companion fixture for `/etc/group`.
- **Important symbols/configuration:** `name:passwd:admins:members` format; mostly locked `*`; `crontab`/`Debian-exim` use `x`; `foo` appears in some member/admin fields.
- **Dependencies:** Paired with `/etc/group` by group name; used by tools that maintain secure group metadata.
- **Integration role:** Ensures `usermod` test runs with realistic presence of gshadow so updates/checks don’t fail due to missing secure-group state.
- **Risks:** Notable inconsistencies vs `/etc/group` (for example `tty` member placement differs) can intentionally or unintentionally alter code paths.
- **Study notes:** Track whether test assertions tolerate pre-existing group/gshadow drift or expect strict synchronization.

### FILE: [sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/passwd)
- **Purpose:** Account database fixture including target user `foo`.
- **Important symbols/configuration:** `foo:x:1000:1000::/home/foo:/bin/false`; mostly Debian-like system accounts; `nobody` and service users included.
- **Dependencies:** Must match `/etc/shadow` usernames and `/etc/group` primary GID definitions.
- **Integration role:** Supplies identity context for `usermod` when applying subid range operations to `foo`.
- **Risks:** Any username/GID mismatch across passwd/group/shadow can cause test failure unrelated to subuid/subgid logic.
- **Study notes:** Confirm test operation targets `foo` specifically and does not rely on login shell/home side effects.

### FILE: [sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/shadow)
- **Purpose:** Secure password-aging fixture corresponding to `/etc/passwd`.
- **Important symbols/configuration:** Most system users have `*`; `foo` and `Debian-exim` are locked with `!`; standard aging fields present.
- **Dependencies:** Username parity with `/etc/passwd` is required for account-modification tools.
- **Integration role:** Keeps account DB complete so `usermod` can execute in a realistic environment while subid behavior is tested.
- **Risks:** Corrupt or missing shadow entry for `foo` could short-circuit `usermod` before subid logic is reached.
- **Study notes:** In this scenario, authentication state is likely non-essential; integrity of record linkage is essential.

### FILE: [sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/subgid](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/subgid)
- **Purpose:** Baseline subordinate GID allocation for `foo`.
- **Important symbols/configuration:** Single range `foo:100000:10000` (start/count form).
- **Dependencies:** Consumed with `subuid` by shadow subid management code and `usermod` subid options.
- **Integration role:** Provides control case for group-subid side; may remain unchanged or be validated alongside `subuid`.
- **Risks:** If test expects mirrored uid/gid operations, single-range `subgid` vs multi-range `subuid` can expose asymmetric handling bugs.
- **Study notes:** Check whether assertions include `subgid` no-op guarantees.

### FILE: [sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/subuid](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/config/etc/subuid)
- **Purpose:** Core fixture for subordinate UID range mutation.
- **Important symbols/configuration:** Two non-overlapping ranges for `foo`: `100000:10000` and `200000:10000`.
- **Dependencies:** Parsed by libsubid/shadow utilities; tied to `foo` identity from passwd/shadow.
- **Integration role:** Primary input for the `remove_range_partial_middle` scenario; multi-range layout enables partial-removal edge-case validation.
- **Risks:** Off-by-one or split/merge logic bugs are likely around “partial middle” removals; preserving unaffected ranges is critical.
- **Study notes:** After operation, inspect exact resulting intervals and ordering, not just line count.

