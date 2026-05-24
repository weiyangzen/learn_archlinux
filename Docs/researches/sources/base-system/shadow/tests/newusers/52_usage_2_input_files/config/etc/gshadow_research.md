# Research: sources/base-system/shadow/tests/newusers/52_usage_2_input_files/config/etc/gshadow

Source group: `group-006799-2b262dfbc5c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/52_usage_2_input_files/config/etc/group`

- Purpose: Baseline `/etc/group` fixture for a `shadow`/`newusers` test case; defines pre-existing groups before test mutation.
- Important symbols/configuration: Standard `name:passwd:GID:members` format; mostly system groups with low GIDs plus `users:100`, `nogroup:65534`, service groups (`crontab:101`, `Debian-exim:102`), and custom `myuser:x:424242:`.
- Dependencies: Must stay consistent with `/etc/gshadow` for group names and with `/etc/passwd` for primary GID mappings (notably GID `424242`).
- Integration role: Acts as authoritative group namespace and numeric GID map that `newusers` must not corrupt while processing multiple input files.
- Risks: Group/GID drift across files can break account resolution; duplicate/missing group entries would cause test failures or undefined behavior in account tools.
- Study notes: `myuser` is a group, while users are `myuser1..7` in passwd; membership list is empty, so primary-group linkage is via passwd GID, not supplemental member list.

### FILE: `sources/base-system/shadow/tests/newusers/52_usage_2_input_files/config/etc/gshadow`

- Purpose: Companion secure group database fixture paired with `etc/group`.
- Important symbols/configuration: `group:passwd:admins:members` format; mostly `*` (locked/no usable group password), with `x` for `crontab`, `Debian-exim`, and `myuser` to exercise non-uniform password markers.
- Dependencies: One-to-one name alignment with `/etc/group` is required; tools in `shadow` suite expect both files to be coherent.
- Integration role: Lets the test validate `newusers` behavior when group metadata exists in both classic and shadow group files.
- Risks: Any missing counterpart group entry or inconsistent naming/order can trigger parser/checker errors (`grpck`-style integrity issues).
- Study notes: Empty admin/member fields across all entries indicates fixture focus is on password-field semantics and file consistency, not membership admin workflows.

### FILE: `sources/base-system/shadow/tests/newusers/52_usage_2_input_files/config/etc/passwd`

- Purpose: Baseline `/etc/passwd` fixture with system accounts plus seven test users.
- Important symbols/configuration: `name:x:UID:GID:GECOS:home:shell`; custom users `myuser1..7` use UIDs `424242..424248`, all primary GID `424242`, shell `/bin/bash`; service user `Debian-exim` uses `/bin/false`.
- Dependencies: Each passwd entry should have matching `/etc/shadow` entry; referenced GIDs must exist in `/etc/group` (especially `424242`).
- Integration role: Input state for validating that multi-file `newusers` operations preserve existing system users while handling high UID/GID ranges and shared primary group.
- Risks: UID/GID collisions or missing shadow counterparts would break account management invariants; shared home `/home` across many users may be intentional test simplification.
- Study notes: Presence of both normal interactive shells and non-login service shell helps exercise mixed account classes in one fixture.

### FILE: `sources/base-system/shadow/tests/newusers/52_usage_2_input_files/config/etc/shadow`

- Purpose: Secure password/aging fixture aligned with passwd entries, including edge-case aging values.
- Important symbols/configuration: `login:hash:lastchg:min:max:warn:inactive:expire:flag`; MD5-style hashes (`$1$...`) for root and test users; many system accounts locked with `*`; `Debian-exim` disabled with `!`.
- Dependencies: Strict name parity with `/etc/passwd`; aging fields interpreted by `shadow` utilities during validation and updates.
- Integration role: Enables test coverage for password aging semantics when `newusers` processes multiple input files (default rows + deliberately varied rows).
- Risks: Aging edge cases (`inactive`/`expire` set to `0` or `1`, altered `min/max/warn` for `myuser2`) are sensitive to parser behavior and can regress silently if field indexing changes.
- Study notes: `myuser3..7` appear crafted to isolate differences between `expire` vs `inactive` columns; this is useful for checking column-position correctness in import/update logic.

