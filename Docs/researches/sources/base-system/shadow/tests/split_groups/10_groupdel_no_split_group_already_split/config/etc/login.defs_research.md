# Research: sources/base-system/shadow/tests/split_groups/10_groupdel_no_split_group_already_split/config/etc/login.defs

Source group: `group-006938-048685d6312e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/10_groupdel_no_split_group_already_split/config/etc/group)
- **Purpose:** Group database fixture for a `groupdel` split-group edge case.
- **Important symbols/config:** Two `foo` entries share name+GID `999` (`foo1,foo2` and `foo3`), representing an already-split logical group in `/etc/group`.
- **Dependencies:** Must align with `/etc/gshadow` group names and membership; user names referenced (`foo1`, `foo2`, `foo3`) must exist in `/etc/passwd`.
- **Integration role:** Core trigger for the scenario: deletion logic must treat multiple physical lines as one logical group.
- **Risks:** Duplicate group-name rows can cause partial deletion, stale membership, or parser/tool disagreement if code assumes unique group names.
- **Study notes:** Verify whether `groupdel foo` removes all `foo` rows (not just first match) when split-group creation is disabled but split rows already exist.

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/10_groupdel_no_split_group_already_split/config/etc/gshadow)
- **Purpose:** Shadow-group companion fixture for access/membership consistency.
- **Important symbols/config:** Single `foo:*::foo1,foo2,foo3` entry consolidates members; `foo3:!::` shows locked group password semantics for another group.
- **Dependencies:** Name-level synchronization with `/etc/group`; membership should reflect merged logical `foo` group.
- **Integration role:** Validates that group deletion updates both visible and shadow group databases coherently.
- **Risks:** `/etc/group` is split while `/etc/gshadow` is not; deletion code that does one-to-one line assumptions may desync files.
- **Study notes:** Check if cleanup removes the `foo` gshadow entry exactly once while deleting multiple `foo` lines in `/etc/group`.

### [config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/10_groupdel_no_split_group_already_split/config/etc/login.defs)
- **Purpose:** Shadow tools runtime policy fixture.
- **Important symbols/config:** `MAX_MEMBERS_PER_GROUP 0` (no split-group generation), `USERGROUPS_ENAB yes` (user private group behavior), standard UID/GID ranges.
- **Dependencies:** Consumed by shadow utilities (`groupadd/groupdel/user*`) as policy input.
- **Integration role:** Establishes “no split” policy while test data is already split, forcing deletion-path robustness.
- **Risks:** Implementations may incorrectly infer “no split configured” means “no split present,” causing incomplete cleanup.
- **Study notes:** This file is mostly baseline Debian-like config; the high-value test knob here is `MAX_MEMBERS_PER_GROUP`.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/10_groupdel_no_split_group_already_split/config/etc/passwd)
- **Purpose:** User account fixture backing group membership references.
- **Important symbols/config:** `foo1`, `foo2`, `foo3` users exist; primary GIDs are `1000/1001/1002` (not `999`), so `foo` is supplementary-only from this file’s perspective.
- **Dependencies:** Usernames must match members listed in group/gshadow fixtures.
- **Integration role:** Ensures deleting group `foo` should not conflict with any user primary group ownership.
- **Risks:** If code wrongly checks supplementary membership as primary-group usage, it may block deletion unnecessarily.
- **Study notes:** `foo1`/`foo2` use `/bin/false`, `foo3` uses `/bin/sh`; shell differences are likely irrelevant to this test.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/10_groupdel_no_split_group_already_split/config/etc/shadow)
- **Purpose:** Password-aging/authentication companion for `/etc/passwd`.
- **Important symbols/config:** `foo1`, `foo2`, `foo3` have `!` (locked password) entries; standard aging fields present.
- **Dependencies:** Strict account-name alignment with `/etc/passwd`.
- **Integration role:** Completes a realistic account database environment so group operations run under normal shadow-aware assumptions.
- **Risks:** Minimal direct risk to group deletion; main risk is fixture inconsistency if account names drift from `/etc/passwd`.
- **Study notes:** Included mainly for environment completeness, not as a primary split-group behavior driver.

