# Research: sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/gshadow

Source group: `group-007099-b8d12fb6c02d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture loaded before running `usermod -V ... -W ... foo`; expected to remain unchanged after attempting to remove non-overlapping subordinate ID ranges.
- **Important symbols/config:** `foo` is primary group `1000` (`foo:x:1000:`) and also appears as member in `adm`, `lp`, `fax`, `floppy`, `users`; this gives broad membership coverage.
- **Dependencies:** Must stay coherent with `passwd` primary GID `1000` and mostly with `gshadow` membership/admin metadata.
- **Integration role:** Verified post-command via `compare_file.pl config/etc/group /etc/group` in `usermod.test`; asserts no side-effect edits to classic group DB.
- **Risks/study notes:** Intentional mismatch exists (`users:x:100:foo` here vs `users:*::` in `gshadow`), so this fixture also validates that the operation does not “repair” preexisting group/gshadow inconsistencies.

### [sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/gshadow)
- **Purpose:** Baseline `/etc/gshadow` fixture for protected group metadata during the same `usermod` run.
- **Important symbols/config:** `foo` appears in member/admin slots across entries (`tty`, `disk`, `fax`, `cdrom`, `floppy`) with mixed placement to exercise parser/write stability.
- **Dependencies:** Semantic counterpart to `/etc/group`; field structure (`group:passwd:admins:members`) is critical.
- **Integration role:** Post-action immutability check via `compare_file.pl config/etc/gshadow /etc/gshadow`.
- **Risks/study notes:** Contains deliberate asymmetries relative to `/etc/group` (for example `tty` includes `foo` only here), useful for catching accidental normalization behavior in `usermod`.

### [sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/passwd)
- **Purpose:** User/account baseline; ensures `usermod` subid operations do not alter standard passwd records when no subid range overlaps.
- **Important symbols/config:** Target account is `foo:x:1000:1000::/home/foo:/bin/false`; system accounts provide realistic surrounding dataset.
- **Dependencies:** Must align with `/etc/group` (`foo` primary group 1000) and `/etc/shadow` (matching usernames).
- **Integration role:** Compared unchanged after command via `compare_file.pl config/etc/passwd /etc/passwd`.
- **Risks/study notes:** Because shell is `/bin/false`, login behavior is irrelevant; fixture isolates subid logic from authentication/session concerns.

### [sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/shadow)
- **Purpose:** Password-aging/auth baseline expected unchanged by subuid/subgid removal attempt.
- **Important symbols/config:** `foo:!:` and `Debian-exim:!:` indicate locked accounts; root has hashed password; standard aging columns present.
- **Dependencies:** Username set must match `/etc/passwd`; consumed by shadow-utils account-modification paths.
- **Integration role:** Checked with `compare_file.pl config/etc/shadow /etc/shadow` to detect any unintended writes.
- **Risks/study notes:** Presence of realistic mixed password states helps catch broad rewrite bugs (not just target-user row edits).

### [sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/subgid](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/subgid)
- **Purpose:** Initial subordinate GID allocations for `foo`.
- **Important symbols/config:** Two ranges: `100000:10000` and `200000:10000`.
- **Dependencies:** Directly targeted by `usermod -W 110000-199999 foo`; requested removal interval sits between defined blocks and should match nothing.
- **Integration role:** Test compares `/etc/subgid` against `data/subgid` after command (expected unchanged content).
- **Risks/study notes:** Critical boundary case: verifies non-overlap handling and guards against accidental truncation/merging when interval falls in a gap.

### [sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/subuid](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/config/etc/subuid)
- **Purpose:** Initial subordinate UID allocations mirroring subgid scenario.
- **Important symbols/config:** Same two ranges for `foo`: `100000:10000`, `200000:10000`.
- **Dependencies:** Targeted by `usermod -V 1000-99999 foo`; removal interval is fully below existing allocations.
- **Integration role:** Compared against `data/subuid` post-run to assert no modifications.
- **Risks/study notes:** Tests lower-bound non-overlap path; together with `subgid` gap case, this validates robust “no-op when outside range” behavior for both uid/gid subordinate maps.

