# Research: sources/base-system/shadow/tests/split_groups/08_useradd_no_split_group_already_split/config/etc/login.defs

Source group: `group-006932-b316e2536fdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/split_groups/08_useradd_no_split_group_already_split/config/etc/group`
- **Purpose:** Primary fixture for split-group behavior; models a group (`foo`, GID 999) already split across multiple lines before `useradd` runs.
- **Important symbols/configuration:** Two `foo:x:999:` entries (`foo1,foo2` and `foo3`), plus standalone users/groups `foo1`/`foo2`/`foo3` with GIDs 1000/1001/1002.
- **Dependencies:** Parsed together with `gshadow`, `login.defs`, and account files by shadow tools (`useradd`/group handling code).
- **Integration role:** Creates the precondition “already split group” for test 08; expected behavior is likely “do not re-split or corrupt existing split layout.”
- **Risks:** Duplicate group-name entries are fragile for tooling that assumes unique names; ordering-sensitive parsers could merge incorrectly.
- **Study notes:** Verify whether test assertions preserve two `foo` lines and only append/change membership minimally.

### `sources/base-system/shadow/tests/split_groups/08_useradd_no_split_group_already_split/config/etc/gshadow`
- **Purpose:** Shadow-group counterpart for group membership/admin/password metadata.
- **Important symbols/configuration:** Single `foo:*::foo1,foo2,foo3` entry (not split), while `/etc/group` is split for `foo`; `foo3:!::` indicates locked group password entry for user-group.
- **Dependencies:** Must stay semantically aligned with `/etc/group` despite different physical representation.
- **Integration role:** Tests whether tools reconcile split `/etc/group` with unsplit `/etc/gshadow` safely.
- **Risks:** Representation mismatch (`group` split vs `gshadow` unsplit) can expose sync bugs between membership sources.
- **Study notes:** Check whether mutation paths update both files consistently and avoid duplicating `foo` in `gshadow`.

### `sources/base-system/shadow/tests/split_groups/08_useradd_no_split_group_already_split/config/etc/login.defs`
- **Purpose:** Policy fixture controlling shadow tool behavior during account/group operations.
- **Important symbols/configuration:** `MAX_MEMBERS_PER_GROUP 0` (no automatic split threshold), `UID_MIN 1000`, `GID_MIN 100`, `USERGROUPS_ENAB yes`.
- **Dependencies:** Consumed by `useradd`/`groupadd` logic to decide allocation and group-member formatting behavior.
- **Integration role:** Critical to test intent: with split groups already present, config does not request further splitting.
- **Risks:** If harness or binary uses different defaults, behavior may drift; this file anchors determinism.
- **Study notes:** For this case, focus on interaction between pre-split input and `MAX_MEMBERS_PER_GROUP=0` semantics.

### `sources/base-system/shadow/tests/split_groups/08_useradd_no_split_group_already_split/config/etc/passwd`
- **Purpose:** Baseline account database for users referenced by group fixtures.
- **Important symbols/configuration:** `foo1`, `foo2`, `foo3` exist with UIDs 1000–1002; `foo1`/`foo2` shells `/bin/false`; `foo3` has `/home/foo3` and `/bin/sh`.
- **Dependencies:** Group membership lines in `/etc/group` and `/etc/gshadow` reference these usernames.
- **Integration role:** Ensures member names in split `foo` entries resolve to real accounts during tool operations.
- **Risks:** Mixed shell/home setups may affect unrelated account-validation code paths if test is not tightly scoped.
- **Study notes:** Confirm test assertions are about group splitting, not loginability or home-directory policy.

### `sources/base-system/shadow/tests/split_groups/08_useradd_no_split_group_already_split/config/etc/shadow`
- **Purpose:** Password-aging/lock-state companion to `passwd` fixture.
- **Important symbols/configuration:** `foo1`, `foo2`, `foo3` all locked (`!`), with `foo3` having a different last-change day (`13946`) than `foo1`/`foo2` (`12977`).
- **Dependencies:** Must align with usernames in `passwd`; read by account-management utilities during updates.
- **Integration role:** Keeps account database complete so user/group commands can run without missing shadow entries.
- **Risks:** Date/lock-state variance could introduce incidental diffs if commands touch aging fields.
- **Study notes:** Treat as supporting fixture; unless test explicitly checks shadow aging, ignore timestamp differences and focus on group file effects.

