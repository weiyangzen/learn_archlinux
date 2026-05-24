# Research: sources/base-system/shadow/tests/cktools/04_pwck_sort_missing_shadow_user/config/etc/gshadow

Source group: `group-004837-3bcb08371f42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/04_pwck_sort_missing_shadow_user/config/etc/group`
- Purpose: Test fixture for `/etc/group` in a shadow `cktools` scenario; provides group database input with realistic system/service groups plus a test user group.
- Important symbols/configuration: Uses standard `name:x:GID:members` format; notable entries are `users:x:100:foo`, `Debian-exim:x:102:`, and `foo:x:1000:`.
- Dependencies: Should align with `/etc/gshadow` by group name and membership fields, and with `/etc/passwd` by referenced primary GIDs.
- Integration role: Supplies group-side context so consistency tools can validate cross-file relationships while focusing on the passwd/shadow defect in this test case.
- Risks: `users` membership (`foo`) is present here but not mirrored in `gshadow`; if strict group consistency checks run, this can introduce extra warnings outside the main missing-shadow condition.
- Study notes: Ordering is mostly GID-ascending but not purely canonical; good for testing parser/checker behavior with near-real distro-like data.

### `sources/base-system/shadow/tests/cktools/04_pwck_sort_missing_shadow_user/config/etc/gshadow`
- Purpose: Companion fixture for `/etc/gshadow`, providing secure-group metadata for the same group set.
- Important symbols/configuration: Format is `name:passwd:admins:members`; most entries use `*` (locked/no usable password), while `crontab` and `Debian-exim` use `x`; members/admin lists are empty throughout.
- Dependencies: Expected to pair 1:1 with `/etc/group` group names.
- Integration role: Lets test runs include both public and shadow group files so tools can evaluate full account database consistency.
- Risks: `users:*::` has no member list while `/etc/group` has `users:x:100:foo`; this intentional/accidental drift may affect `grpck`-style checks.
- Study notes: Presence of `foo:*::` confirms test includes custom user-group objects, not only base system groups.

### `sources/base-system/shadow/tests/cktools/04_pwck_sort_missing_shadow_user/config/etc/passwd`
- Purpose: Primary account fixture for `/etc/passwd`, intentionally containing the account that will be missing from `/etc/shadow`.
- Important symbols/configuration: Includes `Debian-exim:x:102:102::/var/spool/exim4:/bin/false` and `foo:x:1000:1000:::/bin/false`; mixed account types and shells (`/bin/bash`, `/bin/sh`, `/bin/false`).
- Dependencies: Must map usernames to `/etc/shadow` entries and primary GIDs to `/etc/group`.
- Integration role: Acts as the authoritative visible user list that `pwck` compares against shadow data.
- Risks: File is not sorted by UID (e.g., `list` before `bin`, `root` after low UIDs), so tests may be exercising ordering handling in addition to missing-shadow detection.
- Study notes: `Debian-exim` exists here but not in shadow fixture, which is the central inconsistency for this work item.

### `sources/base-system/shadow/tests/cktools/04_pwck_sort_missing_shadow_user/config/etc/shadow`
- Purpose: Secure password-aging fixture for `/etc/shadow`, paired to passwd but with one deliberate omission.
- Important symbols/configuration: Format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an actual hash (`$1$...`, MD5-style), most system accounts use `*`, and `foo` uses `!` (locked).
- Dependencies: Username set should match `/etc/passwd`; this file intentionally breaks that for test behavior.
- Integration role: Triggers `pwck`-style “missing shadow entry” validation by excluding `Debian-exim`.
- Risks: If additional validation enforces modern hash policy, legacy MD5 root hash could create unrelated warnings; omission of `Debian-exim` is expected test noise.
- Study notes: Ordering mirrors passwd sequence for shared accounts, making the missing `Debian-exim` line easy to isolate as the principal defect under test.

