# Research: sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/config/etc/gshadow

Source group: `group-007339-7db8d11aab8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/config/etc/group`
- **Purpose:** Group database fixture for a `userdel` test focused on removing user `foo` from supplementary group memberships.
- **Important symbols/config:** Standard `group` format `name:passwd:gid:members`. Key lines are `mail:x:8:foo`, `users:x:100:foo,root`, and `foo:x:1000:` (group named after the user).
- **Dependencies:** Must align with `passwd`/`shadow` user existence (`foo`) and with `gshadow` for corresponding secure-group metadata.
- **Integration role:** Input state before running `userdel`; test likely checks that `foo` is removed from member lists while unrelated members (for example `root`) remain.
- **Risks:** Any parser or test expecting strict `group`↔`gshadow` symmetry may fail because this fixture intentionally contains asymmetries.
- **Study notes:** Watch both supplementary groups and the user-private group (`foo`, gid `1000`) behavior after deletion.

### `sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `group` to verify `userdel` updates both files.
- **Important symbols/config:** `gshadow` format `name:passwd:admins:members`. Key line: `users:*:foo,root:root,foo` (user appears in both admin and member fields). Also `disk:*::foo` and `audio:*::foo`.
- **Dependencies:** Coupled to `/etc/group` entries by group name; coupled to `/etc/passwd` by account names referenced in admin/member lists.
- **Integration role:** Ensures deletion logic removes `foo` from all gshadow positions (admins and members), not just one field.
- **Risks:** Divergent entries vs `group` (for example `mail` vs `disk`/`audio`) can mask bugs unless test assertions explicitly cover both files.
- **Study notes:** Validate that post-`userdel` state preserves delimiters/empty fields and does not corrupt unrelated admin/member lists.

### `sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/config/etc/passwd`
- **Purpose:** Account database fixture defining `foo` as a real account subject to deletion.
- **Important symbols/config:** `passwd` format `name:passwd:uid:gid:gecos:home:shell`. `foo:x:1000:1000:::/bin/false` ties user to gid `1000` (`foo` group) with non-login shell.
- **Dependencies:** Cross-referenced by `group`/`gshadow` member names and by `shadow` password-aging entry.
- **Integration role:** Provides the canonical account record that `userdel` removes; group cleanup behavior depends on this account existing pre-test.
- **Risks:** Minimal user profile (`:::`) can expose edge handling in tools that assume non-empty home/gecos.
- **Study notes:** Confirm whether test expects only membership cleanup or full account removal side effects across all account DB files.

### `sources/base-system/shadow/tests/usertools/08_userdel_del_from_group_and_gshadow/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture for users in the test environment, including `foo`.
- **Important symbols/config:** `shadow` format `name:passwd:lastchg:min:max:warn:inactive:expire:flag`. `foo:!:` indicates locked password; most system users use `*`; `Debian-exim` and `foo` are locked with `!`.
- **Dependencies:** Must match usernames in `passwd`; used by account-management tools during deletion workflows.
- **Integration role:** Completes realistic account state so `userdel` operates on a coherent NSS-style dataset.
- **Risks:** If tests assert shadow updates, locked-password markers (`!`/`*`) can be mishandled by naive parsers/writers.
- **Study notes:** Main relevance here is consistency and presence of `foo`; group-removal logic is centered in `group`/`gshadow`, but account deletion may touch this file too.

