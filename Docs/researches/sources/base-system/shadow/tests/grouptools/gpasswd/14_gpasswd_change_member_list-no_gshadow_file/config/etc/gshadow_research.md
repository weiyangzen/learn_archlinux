# Research: sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config/etc/gshadow

Source group: `group-005799-7541d2e2f098`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `gpasswd` test case focused on changing group member lists.
- **Important symbols/config**:
  - `users:x:100:foo,bin` is the key target-looking entry (explicit member list).
  - `foo:x:1000:` creates a regular user-private group.
  - System groups are mostly standard Debian-style IDs (`root`, `daemon`, `sudo`, `nogroup`, etc.).
- **Dependencies**:
  - Must align with usernames in [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config/etc/passwd).
  - Member lists should correspond to [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config/etc/gshadow) when present.
- **Integration role**: Primary source that `gpasswd` edits when membership changes are applied.
- **Risks**:
  - If `gshadow` is missing at runtime (implied by test name), tool behavior may differ by build/runtime flags.
  - Mismatch with `gshadow` fixture can hide whether failure is logic vs fixture inconsistency.
- **Study notes**: Track before/after for `users` membership specifically; this file is the authoritative visible group membership store.

## `sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config/etc/gshadow`

- **Purpose**: Shadow-group metadata fixture mirroring `/etc/group` entries.
- **Important symbols/config**:
  - Format `group:passwd:admins:members`.
  - `users:*::foo,bin` mirrors `/etc/group` member list.
  - `crontab:x::` and `Debian-exim:x::` stand out (`x` vs `*` in password field).
- **Dependencies**:
  - Names and member lists should stay synchronized with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config/etc/group).
- **Integration role**: Secondary/secure group database used by shadow tools when available.
- **Risks**:
  - Directory name says “no_gshadow_file”; if harness deletes/omits this file, this fixture may only be for setup variants.
  - Divergence from `/etc/group` can cause false positives/negatives in membership-change tests.
- **Study notes**: Confirm whether this file is expected to exist during command execution or only in fixture preparation.

## `sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config/etc/passwd`

- **Purpose**: User account fixture to validate group membership operations against real usernames.
- **Important symbols/config**:
  - `foo:x:1000:1000:::/bin/false` provides a non-login regular user used in group membership.
  - `bin:x:2:2:...` is also present and is a member of `users` group in `/etc/group`.
  - Service/system users follow expected UID/GID mapping.
- **Dependencies**:
  - Usernames referenced in group members (`foo`, `bin`) must exist here.
  - Primary GIDs should correspond to groups defined in [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config/etc/group).
- **Integration role**: Identity source for validating member existence during `gpasswd` operations.
- **Risks**:
  - Missing or renamed users would make member-list tests ambiguous (parser behavior vs identity resolution).
- **Study notes**: `foo` being non-login reduces side effects; it is likely a pure test identity.

## `sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config/etc/shadow`

- **Purpose**: Password-aging/auth fixture for accounts in `passwd`; mostly incidental to group-tool tests.
- **Important symbols/config**:
  - `root` has a hash; many system users are locked with `*`.
  - `Debian-exim` and `foo` use `!` (locked).
  - Standard aging fields (`lastchg:min:max:warn`) are populated.
- **Dependencies**:
  - Account names must match [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/gpasswd/14_gpasswd_change_member_list-no_gshadow_file/config/etc/passwd).
- **Integration role**: Completes a realistic `/etc` account database for tool behavior under test harness.
- **Risks**:
  - Usually low direct impact on `gpasswd` member-list logic, but malformed entries could break setup scripts or NSS behavior.
- **Study notes**: Treat this as environmental completeness; membership assertions should focus on `group`/`gshadow` deltas.

