# Research: sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/config/etc/login.defs

Source group: `group-005573-3654e675bd7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- Purpose: Baseline group database for the `userdel` failure fixture.
- Important symbols/config:
  - `foo:x:1000:` defines target primary group for user `foo`.
  - System groups are populated with standard low GIDs; `users:x:100:` and `nogroup:x:65534:` are present.
- Dependencies: Must stay consistent with [`config/etc/gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/config/etc/gshadow) and [`config/etc/passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/config/etc/passwd) (`foo` has GID 1000 there).
- Integration role: Input state for shadow utilities when `userdel` evaluates group cleanup behavior.
- Risks:
  - If `foo` group entry is missing/mismatched, test may fail for the wrong reason.
- Study notes: Looks like a Debian-like static fixture; no supplementary members assigned to `foo`.

### `config/etc/gshadow`
- Purpose: Shadowed group-password companion to `group`.
- Important symbols/config:
  - `foo:x::` mirrors `foo` group.
  - Most entries use `*` (locked/no usable group password), while some use `x`.
- Dependencies: Must align one-to-one with [`config/etc/group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/config/etc/group).
- Integration role: `userdel`/group-management code may touch or validate this file during account/group updates.
- Risks:
  - Divergence from `group` can trigger parsing/consistency errors unrelated to the intended subgid-open failure path.
- Study notes: No listed admins/members in gshadow fields, keeping fixture minimal.

### `config/etc/login.defs`
- Purpose: Runtime policy/config for shadow tools in this fixture.
- Important symbols/config:
  - `MAIL_DIR /var/mail`
  - `UID_MIN 1000`, `GID_MIN 100`
  - `USERGROUPS_ENAB yes` (relevant to user/group deletion behavior)
  - `USERDEL_CMD` is commented out (no external delete hook)
- Dependencies: Read by shadow utilities (`useradd/usermod/userdel`) to determine behavior defaults.
- Integration role: Shapes `userdel` policy decisions while reproducing the failure case.
- Risks:
  - Global defaults may influence side effects (mail spool handling, group removal policy), potentially masking the target failure if changed.
- Study notes: Mostly stock Debian template; many PAM-obsoleted options retained as comments only.

### `config/etc/passwd`
- Purpose: Primary account database fixture.
- Important symbols/config:
  - `foo:x:1000:1000::/home/foo:/bin/false` is the target removable account.
  - `Debian-exim` and system users included to mimic realistic environment.
- Dependencies: Must match [`config/etc/shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/config/etc/shadow) and group mappings in [`config/etc/group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/userdel/13_userdel_open_subgid_failure/config/etc/group).
- Integration role: Core input for `userdel` identity lookup and deletion operations.
- Risks:
  - UID/GID mismatches or absent `foo` entry would invalidate scenario setup.
- Study notes: `foo` uses `/bin/false`, indicating non-login test account.

### `config/etc/shadow`
- Purpose: Secure password-aging companion to `passwd`.
- Important symbols/config:
  - `foo:!:12977:0:99999:7:::` (locked password entry for target user).
  - Most system accounts are `*`; `root` has a hash.
- Dependencies: Must contain entries corresponding to passwd usernames.
- Integration role: `userdel` may remove/adjust shadow entries during account deletion.
- Risks:
  - Missing `foo` shadow entry could shift failure mode from subgid handling to shadow-account inconsistency.
- Study notes: Aging fields are uniform, minimizing unrelated variability.

### `config/etc/subgid`
- Purpose: Subordinate GID mapping file fixture for user namespace support.
- Important symbols/config:
  - File is present but empty in provided content.
- Dependencies: Accessed by shadow tools that manage subordinate ID ranges.
- Integration role: Central to this test’s theme (`userdel_open_subgid_failure`), where opening/processing `subgid` is expected to hit an error path.
- Risks:
  - Because content is empty, failure likely depends on file metadata or harness manipulation not visible here.
- Study notes: With no ranges, deletion logic should not remove mappings; focus is likely open/IO error handling, not parsing.

### `config/etc/subuid`
- Purpose: Subordinate UID mapping companion fixture.
- Important symbols/config:
  - File is present but empty.
- Dependencies: Typically processed alongside `subgid` by account-management utilities.
- Integration role: Keeps namespace-mapping environment structurally complete while test targets `subgid` path.
- Risks:
  - If harness expects both files accessible/consistent, external permission/state changes could affect observed failure.
- Study notes: Empty file reduces noise; test intent appears to isolate `subgid` open-failure behavior.

