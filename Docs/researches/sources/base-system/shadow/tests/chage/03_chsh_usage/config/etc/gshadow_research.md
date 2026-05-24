# Research: sources/base-system/shadow/tests/chage/03_chsh_usage/config/etc/gshadow

Source group: `group-004555-90e6bc7f7e28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chage/03_chsh_usage/config/etc/group`
- **Purpose:** Test fixture for local group database used by `shadow` test scenario `03_chsh_usage`.
- **Important symbols/configuration:** Standard Debian-like system groups plus custom `myuser:x:424242:`; no explicit member lists in any group entry.
- **Dependencies:** Must stay name-aligned with `gshadow`; primary GIDs in `passwd` (notably `424242`) should exist here.
- **Integration role:** Provides group-name/GID resolution for accounts in `passwd` during tool behavior under test.
- **Risks:** Sparse membership fields can hide membership-related bugs; `myuser` group exists but no matching `myuser` account (only `myuser1..7`), which may be intentional but can confuse assumptions.
- **Study notes:** Check whether tests depend only on primary GID linkage vs supplemental group membership.

## FILE: `sources/base-system/shadow/tests/chage/03_chsh_usage/config/etc/gshadow`
- **Purpose:** Secure group metadata companion to `group` fixture.
- **Important symbols/configuration:** One record per group; most password fields are `*` (locked/no group password), but `crontab`, `Debian-exim`, and `myuser` use `x`; admin/member lists are empty.
- **Dependencies:** Should remain one-to-one with group names in `group`.
- **Integration role:** Supplies privileged group password/admin/member metadata when tools parse full group state.
- **Risks:** Mixed password markers (`*` vs `x`) can change parser paths; mismatch with `group` would break consistency checks.
- **Study notes:** Confirm whether test assertions intentionally cover mixed marker handling in `gshadow`.

## FILE: `sources/base-system/shadow/tests/chage/03_chsh_usage/config/etc/passwd`
- **Purpose:** User account fixture for system + custom users used by the test.
- **Important symbols/configuration:** `myuser1..myuser7` have UIDs `424242..424248`, shared primary GID `424242`, shell `/bin/bash`, home `/home`; system users mostly `/bin/sh`; `Debian-exim` uses `/bin/false`.
- **Dependencies:** Usernames should map to `shadow`; primary GIDs must exist in `group`.
- **Integration role:** Defines login shell, UID/GID, and home fields that `chsh`-related logic reads/updates.
- **Risks:** Shared home path `/home` for all custom users is non-realistic and may mask per-user-home assumptions; group name `myuser` vs users `myuser1..7` may surprise tests expecting naming symmetry.
- **Study notes:** For `chsh` behavior, focus on custom users with `/bin/bash` and verify shell-policy checks happen elsewhere (e.g., `/etc/shells`, not shown here).

## FILE: `sources/base-system/shadow/tests/chage/03_chsh_usage/config/etc/shadow`
- **Purpose:** Password and aging-policy fixture corresponding to `passwd` users.
- **Important symbols/configuration:** Uses classic 9-field `shadow` format; custom users vary aging values to exercise boundary cases (`min`, `max`, `warn`, `inactive`, `expire` combinations); `Debian-exim:!` is locked; hashes use `$1$` (MD5-crypt-style fixture values).
- **Dependencies:** Usernames must match `passwd`; aging interpretation depends on shadow-aware tools in `shadow` suite.
- **Integration role:** Drives account-aging and lock-state code paths while `passwd` provides identity/shell basics.
- **Risks:** Day-count values (`12991`, etc.) are fixed historical epoch-day numbers and can be misread as timestamps; subtle differences between empty vs `0` vs `1` in `inactive/expire` fields are easy to mishandle.
- **Study notes:** Compare `myuser2..myuser7` row-by-row to map exactly which aging dimension each case isolates; this appears to be the core coverage mechanism in this fixture set.

