# Research: sources/base-system/shadow/tests/grouptools/groupdel/01_groupdel_delete_group/data/gshadow

Source group: `group-006120-2cb7b06f7d91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/grouptools/groupdel/01_groupdel_delete_group/data/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupdel/01_groupdel_delete_group/data/group)

- **Purpose**: Test fixture for `/etc/group` input in `groupdel` test `01_groupdel_delete_group`.
- **Important symbols/configuration**:
  - Standard `group` format: `name:passwd:gid:members`.
  - Mostly system-style groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) with fixed numeric GIDs.
  - Password field is mostly `x`, and member lists are empty.
- **Dependencies**:
  - Parsed by shadow’s group database handling used by `groupdel`.
  - Paired with the matching `gshadow` fixture; both must stay consistent by group name.
- **Integration role**:
  - Provides the pre-delete state for group removal behavior checks (likely asserting one target group is removed cleanly while others remain unchanged).
- **Risks**:
  - Any mismatch with `gshadow` entries can cause failures unrelated to delete logic.
  - Hardcoded distro-like names/GIDs can make tests brittle if assertions assume exact ordering/content.
- **Study notes**:
  - This file models a realistic baseline with many non-target groups, useful for regression checks against accidental collateral edits.

### [sources/base-system/shadow/tests/grouptools/groupdel/01_groupdel_delete_group/data/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupdel/01_groupdel_delete_group/data/gshadow)

- **Purpose**: Companion fixture for `/etc/gshadow` during the same `groupdel` delete-group test.
- **Important symbols/configuration**:
  - `gshadow` format: `name:passwd:admins:members`.
  - Most groups use `*` in password field; `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty across entries.
- **Dependencies**:
  - Consumed alongside `group` fixture by shadow tooling; group names must align one-to-one with `group`.
- **Integration role**:
  - Verifies that deleting a group updates secure group metadata as well, not only `/etc/group`.
- **Risks**:
  - Divergence from `group` fixture can mask real `groupdel` behavior with fixture-consistency errors.
  - Mixed `*` vs `x` password markers may affect parser/normalization expectations if tests compare raw text.
- **Study notes**:
  - Presence of both marker styles (`*`, `x`) suggests intentional coverage of typical gshadow variants while keeping membership/admin complexity minimal.

