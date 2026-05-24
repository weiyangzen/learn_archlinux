# Research: sources/base-system/shadow/tests/failures/grpck/05_grpck_sort_group_rename_failure/config/etc/login.defs

Source group: `group-005340-a1c76e1714d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/grpck/05_grpck_sort_group_rename_failure/config/etc/group`
- **Purpose**: Primary group database fixture for a `grpck` failure test case (`sort_group_rename_failure`).
- **Important symbols/config**: Standard `/etc/group` 4-field format; includes system groups plus `foo:x:1000:foo`. Presence of `nogroup:x:65534:` before lower GIDs (`101`, `102`, `1000`) suggests intentionally non-canonical ordering.
- **Dependencies**: Must stay consistent with `/etc/gshadow` by group name; referenced by `/etc/passwd` GID values (e.g., `foo` user GID `1000`).
- **Integration role**: Input state for `grpck` logic that likely rewrites/sorts group files and then performs atomic rename/write steps.
- **Risks**: If tooling assumes strict sort order or perfect `/etc/group`↔`/etc/gshadow` lockstep, this fixture can surface rename/rewrite edge cases; malformed edits would break cross-file integrity.
- **Study notes**: Verify how test harness checks ordering and whether expected failure is on filesystem rename operation vs semantic validation.

### `sources/base-system/shadow/tests/failures/grpck/05_grpck_sort_group_rename_failure/config/etc/gshadow`
- **Purpose**: Shadow group database paired with the `group` fixture for the same failure scenario.
- **Important symbols/config**: `/etc/gshadow` 4-field format (`group:passwd:admins:members`); mostly `*` locked entries; `crontab` and `Debian-exim` use `x`; `foo:*::foo` defines member `foo`.
- **Dependencies**: Name-level parity with `/etc/group` is required; membership semantics tie back to user identities in `/etc/passwd`.
- **Integration role**: Companion file `grpck` validates/repairs alongside `/etc/group`; likely rewritten in tandem during sort/repair.
- **Risks**: Divergence from `/etc/group` during partial write/rename failure can leave inconsistent auth/group state.
- **Study notes**: Check whether test expects transactional behavior across both files when one rename path fails.

### `sources/base-system/shadow/tests/failures/grpck/05_grpck_sort_group_rename_failure/config/etc/login.defs`
- **Purpose**: Global shadow-tools configuration fixture controlling defaults and behavior for account/group utilities.
- **Important symbols/config**: Includes `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, `USERGROUPS_ENAB yes`, `MAIL_DIR /var/mail`, auth/logging toggles, path defaults.
- **Dependencies**: Consumed by shadow suite tools (including group/user management); indirectly frames interpretation of IDs and defaults used during checks.
- **Integration role**: Provides realistic distro-like environment (Debian-style comments/settings) so `grpck` runs under representative policy.
- **Risks**: Test fragility if parser behavior changes for legacy/obsolete keys or comments; policy changes (e.g., GID ranges) can affect generated expectations.
- **Study notes**: For this case, `GID_*` and `USERGROUPS_ENAB` are the most relevant knobs; most login/session options are background context.

### `sources/base-system/shadow/tests/failures/grpck/05_grpck_sort_group_rename_failure/config/etc/passwd`
- **Purpose**: User account fixture establishing UID/GID mappings referenced by group consistency checks.
- **Important symbols/config**: System users plus `foo:x:1000:1000::/home/foo:/bin/false`; service accounts like `Debian-exim:x:102:102`.
- **Dependencies**: Primary GIDs must exist in `/etc/group`; usernames may appear in group member lists (`foo`).
- **Integration role**: Supplies user-side linkage so `grpck` can validate membership and ownership relationships.
- **Risks**: Any mismatch between user primary GIDs and group records can be interpreted as semantic corruption, obscuring rename-failure-specific assertions.
- **Study notes**: Cross-check `foo` and service-account IDs with group/gshadow fixtures to isolate filesystem failure from data-model failure.

### `sources/base-system/shadow/tests/failures/grpck/05_grpck_sort_group_rename_failure/config/etc/shadow`
- **Purpose**: Password shadow fixture paired with `/etc/passwd` for complete account database realism.
- **Important symbols/config**: Mostly locked (`*`/`!`) passwords; `root` has hash; aging fields populated (`:12977:0:99999:7:::` pattern).
- **Dependencies**: Entry-name parity with `/etc/passwd` is required by shadow-account tooling.
- **Integration role**: Not the primary `grpck` target, but part of coherent NSS/auth fixture set used by shadow test environments.
- **Risks**: If account-file consistency checks run broadly in harness setup, passwd/shadow divergence could fail early and mask intended group rename failure path.
- **Study notes**: Treat this as supporting fixture integrity; main failure mechanics are likely in `/etc/group` and `/etc/gshadow` rewrite/rename handling.

