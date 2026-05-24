# Research: sources/base-system/shadow/tests/grouptools/groupmod/34_groupmod_set_password_group_without_shadow_pwd/config/etc/login.defs

Source group: `group-006286-a3675e4fcbd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Primary fixture for the test case; defines group database state before running `groupmod` in scenario `34_groupmod_set_password_group_without_shadow_pwd`.
- **Important symbols/configuration:** Entry `foo:oldpass:1000:` is the key test subject. Most other groups use `x` in password field, with typical system GIDs.
- **Dependencies:** Paired with `config/etc/gshadow`; consistency between `group` and `gshadow` for `foo` is intentionally non-standard (`oldpass` vs `*`).
- **Integration role:** Gives `groupmod` an existing non-shadow group password to mutate/validate when shadow-group password is not present.
- **Risks:** If parser logic assumes `x`-style placeholders only, `foo:oldpass` can trigger edge behavior; numeric/GID assumptions may be distro-sensitive.
- **Study notes:** Focus on how test expects password updates for `foo` to land (in `group`, `gshadow`, or both) when `gshadow` has no usable password hash.

### `config/etc/gshadow`
- **Purpose:** Shadow group fixture companion to `/etc/group`.
- **Important symbols/configuration:** `foo:*::` marks no usable group password for `foo` in `gshadow`; most system groups are `*`, while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must be read in tandem with `/etc/group` to resolve where effective group password storage is for `foo`.
- **Integration role:** Creates the “without shadow pwd” precondition implied by test directory name.
- **Risks:** Mixed markers (`*` and `x`) can expose assumptions in `groupmod` about lock vs placeholder semantics.
- **Study notes:** Verify whether `groupmod -p` should replace `*` for `foo` or fall back to updating `/etc/group` password field.

### `config/etc/login.defs`
- **Purpose:** Generic shadow-suite configuration fixture; provides defaults required by account/group tools in test environment.
- **Important symbols/configuration:** `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, password aging defaults, logging flags, `USERGROUPS_ENAB yes`.
- **Dependencies:** Consumed by shadow utilities (`groupadd/groupmod/user*`) for policy defaults, though this specific case is likely minimally affected.
- **Integration role:** Stabilizes tool behavior by providing a complete, Debian-like `login.defs`.
- **Risks:** Large legacy config includes PAM-obsoleted keys/comments; if parsing changes, unrelated defaults could affect tests indirectly.
- **Study notes:** For this case, `login.defs` is mostly environmental scaffolding, not the primary assertion target.

### `config/etc/passwd`
- **Purpose:** Baseline user database fixture for the test rootfs.
- **Important symbols/configuration:** Standard system accounts plus `Debian-exim`; no `foo` user (only `foo` group exists).
- **Dependencies:** Works with `/etc/shadow`; provides UID/GID namespace context for tools touching account/group files.
- **Integration role:** Ensures NSS/account files are present and coherent enough for shadow tools to operate.
- **Risks:** Missing user corresponding to test group is intentional but could break tests that incorrectly require user-group coupling.
- **Study notes:** Confirms the test is group-focused, not user-password focused.

### `config/etc/shadow`
- **Purpose:** Baseline user shadow-password fixture paired with `/etc/passwd`.
- **Important symbols/configuration:** Root has a hashed password; many service accounts are locked (`*`), `Debian-exim` uses `!`.
- **Dependencies:** Coupled strictly to `/etc/passwd`; not directly tied to group password storage.
- **Integration role:** Completes authentication-file set so shadow utilities run in realistic conditions.
- **Risks:** Realistic-but-static hashes/aging fields can become brittle if tests compare full file text instead of targeted fields.
- **Study notes:** In this work item, `/etc/shadow` is background context; group password behavior should be validated via `group`/`gshadow` deltas.

