# Research: sources/base-system/shadow/tests/usertools/46_usermod-l_existing_username_shadow/config/etc/gshadow

Source group: `group-007491-7880c729cd5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Group database fixture for `usermod -l` test case targeting rename-to-existing-name behavior.
- **Important symbols/configuration:** Includes system groups plus user-facing groups `foo:x:1000:` and `foo2:x:1001:`; memberships reference `foo` in multiple places (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies:** Must be interpreted with matching `passwd`/`shadow` user identities and `gshadow` group-security metadata.
- **Integration role:** Provides pre-rename group namespace and membership map; collision target appears to be `foo2` existing in group namespace.
- **Risks:** Cross-file identity drift is present (`foo2` exists here, while `passwd` has `foo3` at UID 1001), which can mask whether failures come from rename logic vs fixture inconsistency.
- **Study notes:** Track whether test assertions validate group-name conflicts, member-list rewrites, and consistency checks after failed rename.

### `config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `group`.
- **Important symbols/configuration:** Entries for `foo`/`foo2` exist; several groups explicitly list `foo` as member/admin (for example `adm`, `fax`, `cdrom`, `floppy`), while many use locked `*` passwords; `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Should align one-to-one with `group` names and membership semantics; consumed by shadow-utils group handling.
- **Integration role:** Ensures `usermod` rename path is evaluated against both visible group DB (`group`) and secure group DB (`gshadow`).
- **Risks:** Membership and account-name references can become stale if rename partially updates only one file; this fixture is good at exposing split-brain updates.
- **Study notes:** Compare post-operation behavior for member/admin fields that contain old username tokens.

### `config/etc/passwd`
- **Purpose:** Primary account database fixture for the test.
- **Important symbols/configuration:** Normal system accounts plus `foo:x:1000:1000` and `foo3:x:1001:1001`; shell for both is `/bin/false`; home for `foo3` is `/home/foo2` (name/home mismatch).
- **Dependencies:** Must correspond with `shadow` for login/password metadata and with `group` for primary GIDs.
- **Integration role:** Source of truth for username existence checks during `usermod -l`; existing `foo` is explicit.
- **Risks:** `foo3` (not `foo2`) at UID/GID 1001 conflicts with `shadow`/`group` naming, potentially intentional but easy to misread in debugging.
- **Study notes:** Verify whether the test is meant to check strict username collision (`foo`) only, or robustness under already-inconsistent account files.

### `config/etc/shadow`
- **Purpose:** Password-aging/authentication metadata fixture paired with `passwd`.
- **Important symbols/configuration:** Locked accounts (`!`) for `Debian-exim`, `foo`, `foo2`; `foo2` exists here even though `passwd` has `foo3`; root has hashed password, most system users have `*`.
- **Dependencies:** Username keys should match `passwd` entries; shadow-utils may enforce/assume this during modifications.
- **Integration role:** Validates whether rename operations touch shadow entry names and how tools behave when target/current names already exist.
- **Risks:** `passwd`/`shadow` mismatch (`foo3` vs `foo2`) can trigger errors unrelated to rename collision logic, depending on strictness of parser/validator.
- **Study notes:** Useful fixture for studying failure precedence: collision detection vs account DB consistency validation.

