# Research: sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/config/etc/login.defs

Source group: `group-006914-b0ea17f0eefd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/config/etc/group)
- **Purpose**: Primary fixture for split-group behavior. It intentionally stores group `foo` across two records with the same GID `999`.
- **Important symbols/config**:  
  `foo:x:999:foo1,foo2` and `foo:x:999:foo3` are the core test data.  
  `foo1`, `foo2`, `foo3` also exist as standalone groups (`gid 1000/1001/1002`).
- **Dependencies**: Parsed with `login.defs` policy (`MAX_MEMBERS_PER_GROUP=2`) and cross-checked with `gshadow`.
- **Integration role**: Supplies the “already split” starting state for `useradd` tests so tools should append/maintain split entries instead of collapsing them.
- **Risks**: Duplicate group names with same GID are unusual in real systems; code paths that assume unique group names can mis-handle this.
- **Study notes**: Verify whether test expects preservation of split layout and member ordering after user operations.

### [config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/config/etc/gshadow)
- **Purpose**: Shadow-group companion fixture for group membership/admin/password metadata.
- **Important symbols/config**:  
  `foo:*::foo1,foo2,foo3` is **not split** even though `/etc/group` is split.  
  `foo3:!::` indicates locked group password for `foo3`.
- **Dependencies**: Must stay logically aligned with `/etc/group` membership sets; used by shadow utilities when updating group data.
- **Integration role**: Tests behavior when visible group file is split while shadow-group side remains single-line.
- **Risks**: Divergence between `/etc/group` and `/etc/gshadow` formats can expose sync bugs in `useradd/usermod/gpasswd` update routines.
- **Study notes**: Check whether implementation rewrites `gshadow` on split updates or only adjusts `/etc/group`.

### [config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/config/etc/login.defs)
- **Purpose**: Policy/config fixture controlling account/group management behavior in test environment.
- **Important symbols/config**:  
  `MAX_MEMBERS_PER_GROUP 2` is the critical knob that enables split-group behavior.  
  `UID_MIN 1000`, `GID_MIN 100`, `USERGROUPS_ENAB yes` provide standard user/group defaults.
- **Dependencies**: Read by shadow tools (`useradd`, `groupadd`, related utilities) during account/group mutation.
- **Integration role**: Forces splitting threshold low enough that the `foo` group’s 3 members require multiple `/etc/group` lines.
- **Risks**: If parser ignores or misreads `MAX_MEMBERS_PER_GROUP`, test semantics collapse and fixture no longer represents “already split”.
- **Study notes**: Confirm precedence and exact parsing rules for this key in current shadow version.

### [config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/config/etc/passwd)
- **Purpose**: User account fixture backing group-membership test identities.
- **Important symbols/config**:  
  `foo1`, `foo2`, `foo3` users exist with UIDs 1000/1001/1002.  
  `foo3` has `/home/foo3` and `/bin/sh`; `foo1/foo2` use `/bin/false`.
- **Dependencies**: Correlates with `/etc/shadow` passwords and `/etc/group` member lists.
- **Integration role**: Provides valid principals referenced in split group `foo` membership.
- **Risks**: Mixed shells/home fields can affect side effects if tests invoke login-capable paths vs non-login service accounts.
- **Study notes**: Ensure tests focus on account database mutation, not authentication behavior.

### [config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/split_groups/03_useradd_split_group_already_split/config/etc/shadow)
- **Purpose**: Password-aging/auth state fixture paired with `/etc/passwd`.
- **Important symbols/config**:  
  `foo1`, `foo2`, `foo3` are locked (`!`), consistent with non-interactive test identities.  
  Standard aging fields (`:0:99999:7:::`) are present.
- **Dependencies**: Requires username parity with `/etc/passwd`; used by shadow suite utilities for account validity checks.
- **Integration role**: Keeps user records complete so group-management tests run in a realistic shadow-enabled environment.
- **Risks**: Any mismatch with `/etc/passwd` usernames can cause tool failures unrelated to split-group logic.
- **Study notes**: Treat this file as environmental completeness; split-group behavior is primarily driven by `/etc/group` + `login.defs`.

