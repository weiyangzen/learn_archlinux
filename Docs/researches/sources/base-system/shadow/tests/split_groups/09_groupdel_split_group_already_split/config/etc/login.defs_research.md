# Research: sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/config/etc/login.defs

Source group: `group-006935-9d57b92aa2f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/config/etc/group)
- **Purpose**: Primary group database fixture for a split-group test case.
- **Important symbols/config**: Two `foo` entries share `gid=999` (`foo1,foo2` and `foo3`), which is the core split-group condition. `foo1/foo2/foo3` also exist as standalone groups (`gid 1000/1001/1002`).
- **Dependencies**: Must stay consistent with `gshadow` group names and with `passwd` users (`foo1..foo3`) referenced as members.
- **Integration role**: Exercises shadow-tools behavior when a group is already split across multiple `/etc/group` lines before running `groupdel`-related logic.
- **Risks**: Duplicate-name groups are valid only in split-group semantics; tools that assume unique group names may mis-handle deletion or membership updates.
- **Study notes**: This file encodes the split physically; compare with `login.defs: MAX_MEMBERS_PER_GROUP=2` to understand why split layout is expected.

### [sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/config/etc/gshadow)
- **Purpose**: Secure group metadata fixture paired with `group`.
- **Important symbols/config**: `foo:*::foo1,foo2,foo3` is a single logical membership list, unlike split `group` lines. `foo3:!::` indicates locked password for user `foo3` group entry.
- **Dependencies**: Must align with `/etc/group` on group existence and with `/etc/passwd` user names used in member lists.
- **Integration role**: Validates whether tools reconcile split `/etc/group` representation with unsplit `/etc/gshadow` membership during deletion flows.
- **Risks**: Divergence between split `group` and unsplit `gshadow` can expose sync bugs (partial deletion, stale member lists).
- **Study notes**: Useful for checking whether code treats split entries as one logical group across both files.

### [sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/config/etc/login.defs)
- **Purpose**: Global shadow/login configuration fixture controlling group/user management behavior.
- **Important symbols/config**: `MAX_MEMBERS_PER_GROUP 2` is the key switch enabling split-group output format. `USERGROUPS_ENAB yes` may influence related user/group cleanup semantics in tests.
- **Dependencies**: Consumed by shadow utilities (`groupadd/groupdel/usermod/userdel`, etc.) during test execution.
- **Integration role**: Provides the policy context that makes the pre-split `foo` representation valid and expected.
- **Risks**: If parser ignores this setting, tests may fail by merging/splitting unexpectedly. Changes to defaults can invalidate fixture assumptions.
- **Study notes**: Most of file is baseline Debian-style defaults; only a small subset materially impacts split-group tests.

### [sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/config/etc/passwd)
- **Purpose**: User account fixture backing group membership references.
- **Important symbols/config**: Test actors `foo1`, `foo2`, `foo3` exist with UIDs 1000–1002 and primary GIDs matching their own groups, while being supplementary members of `foo` via group files.
- **Dependencies**: Cross-referenced by `group/gshadow` membership lists and by `shadow` for authentication state.
- **Integration role**: Ensures member names in split-group records resolve to real accounts during utility operations.
- **Risks**: `foo3` has interactive shell `/bin/sh` and home `/home/foo3`, unlike `foo1/foo2` (`/bin/false`), which can create behavioral differences in broader tests if reused.
- **Study notes**: Primary group IDs are not `999`; this isolates `foo` as supplementary-group logic.

### [sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/09_groupdel_split_group_already_split/config/etc/shadow)
- **Purpose**: Password-aging/authentication fixture corresponding to `passwd`.
- **Important symbols/config**: System/service users mostly `*`-locked; test users `foo1/foo2/foo3` use `!` (locked) with standard aging fields.
- **Dependencies**: One-to-one username mapping with `passwd`; read by account-management utilities and PAM-aware flows.
- **Integration role**: Mostly supportive for account validity; not split-group specific, but required for realistic shadow test environment.
- **Risks**: If test harness unexpectedly requires login-capable users, locked entries could mask unrelated failures.
- **Study notes**: No special split-group knobs here; this file is primarily consistency scaffolding for the fixture set.

