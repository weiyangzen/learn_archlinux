# Research: sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/config/etc/gshadow

Source group: `group-007379-fbc186948b99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/config/etc/group)
- **Purpose**: Primary group database fixture for a `usermod` test focused on changing supplementary groups when at least one requested group is unknown.
- **Important symbols/config**: `foo` user/group at UID/GID `1000`; `foo` appears in several supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`). Standard system groups are present to mimic a realistic `/etc/group`.
- **Dependencies**: Must align with `passwd` (user existence), and ideally `gshadow` (member/admin parity).
- **Integration role**: Provides the authoritative list of valid group names for the test; any group name not listed here should trigger “unknown group” behavior in `usermod`.
- **Risks**: Member lists are intentionally noisy; if test assertions are too broad, unrelated membership differences can mask the unknown-group failure path.

### [/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/config/etc/gshadow)
- **Purpose**: Shadow-group companion fixture for `/etc/group`, used by shadow-utils when updating secure group metadata.
- **Important symbols/config**: Mostly `*`-locked group passwords; notable explicit `x` entries (`crontab`, `Debian-exim`). Admin/member fields include `foo` in selected groups.
- **Dependencies**: Paired with `/etc/group`; tools may expect same group set and coherent membership semantics across both files.
- **Integration role**: Ensures `usermod` group-change logic exercises both public and shadow group backends, not just `/etc/group`.
- **Risks**: There are parity mismatches vs `/etc/group` (e.g., some member/admin differences). If the harness validates strict synchronization, this can introduce side effects unrelated to unknown-group handling.

### [/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/config/etc/passwd)
- **Purpose**: User account fixture defining login identities and primary GIDs for the test namespace.
- **Important symbols/config**: Target account `foo:x:1000:1000`; system/service users included for realism; `foo` has `/bin/false` shell (non-login).
- **Dependencies**: `foo` must exist here for `usermod` to proceed to group-processing logic; primary GID `1000` ties to `foo` group in `/etc/group`.
- **Integration role**: Enables the test to isolate supplementary-group mutation behavior instead of failing early on missing user/account.
- **Risks**: If test accidentally targets another user, many groups in fixtures won’t match expectations; non-login shells are fine for metadata tests but can confuse interactive debugging.

### [/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/18_usermod_change_supplementary_groups-unknown_group/config/etc/shadow)
- **Purpose**: Password-aging/authentication shadow fixture paired with `/etc/passwd`.
- **Important symbols/config**: `root` has a hash; most service users are `*`-locked; `Debian-exim` and `foo` are `!`-locked.
- **Dependencies**: Must contain entries for users in `/etc/passwd`; shadow-utils may read/write this file even when group operations are the main target.
- **Integration role**: Keeps account database complete so `usermod` execution path is realistic and not blocked by missing shadow entries.
- **Risks**: Legacy hash/aging values are test artifacts; if environment enforces stricter auth policy parsing, unrelated validation failures may occur.

**Study notes**
- Confirm in the driving test script whether expected behavior is full failure on unknown supplementary group, partial update rejection, and exact exit code/message.
- Check whether assertions compare both `/etc/group` and `/etc/gshadow` after failure; current fixture asymmetries may be deliberate to test non-destructive behavior.

