# Research: sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/config/etc/gshadow

Source group: `group-006683-9f1070d4de47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `newusers` test case `22_create_user_GID_MAX`; provides existing group namespace before test mutations.
- **Important symbols/config:** Group entries are `name:x:GID:members`. Notable IDs: system range (`0..60`), regular `users` at `100`, service groups `101/102`, and sentinel `nogroup` at `65534`.
- **Dependencies:** Must stay consistent with matching names/GIDs in `gshadow` and with primary GIDs referenced by `passwd`.
- **Integration role:** Input state for shadow-utils parsers/writers (`newusers`, likely `groupio`/`gshadowio` paths) to validate behavior near configured GID limits.
- **Risks:** Any mismatch with `gshadow` or reused GID collisions can cause test failures unrelated to target logic; boundary value `65534` is easy to mishandle in signed/unsigned conversions.
- **Study notes:** This fixture is Debian-like and intentionally dense in low-numbered system groups, useful for checking allocator behavior when searching next available GID.

### `sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for `/etc/group`.
- **Important symbols/config:** Entries are `name:passwd:admins:members`; most passwords are `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** One-to-one name alignment with `/etc/group` is required for consistency checks (`grpck`-style validation behavior).
- **Integration role:** Ensures test exercises both visible group DB and shadow group DB updates/reads, not only `/etc/group`.
- **Risks:** Literal `x` in password field may be interpreted differently than `*`/`!` across tooling versions; this can surface parser/validation edge behavior.
- **Study notes:** Empty admin/member fields across all groups simplify focus to ID/allocation behavior rather than membership merge logic.

### `sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/config/etc/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture defining existing users and their primary GIDs.
- **Important symbols/config:** Format `name:x:UID:GID:gecos:home:shell`; includes core/system users plus `nobody` (`65534:65534`) and `Debian-exim` (`102:102`).
- **Dependencies:** Primary GIDs must exist in `/etc/group`; account names must match `/etc/shadow` entries.
- **Integration role:** Provides collision/availability context for `newusers` when creating accounts and assigning primary groups under GID constraints.
- **Risks:** Missing or inconsistent user-shadow pairings can fail early and mask GID_MAX-specific assertions; high ID `65534` is another boundary sentinel.
- **Study notes:** Shell/home choices indicate mostly non-login service accounts, reducing side effects and keeping the fixture focused on identity database semantics.

### `sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/config/etc/shadow`
- **Purpose:** Shadow password companion fixture for `/etc/passwd`.
- **Important symbols/config:** Format `name:passwd:lastchg:min:max:warn:inactive:expire:flag`; most service accounts use `*`, `Debian-exim` uses `!`, root has empty password field.
- **Dependencies:** Must maintain one-to-one account name mapping with `/etc/passwd`.
- **Integration role:** Lets `newusers` run in realistic account-db conditions where passwd/shadow synchronization is enforced.
- **Risks:** Empty root password field and mixed lock markers (`*` vs `!`) can trigger policy/tool-version-dependent behavior if tests accidentally touch auth semantics.
- **Study notes:** Date/aging fields are uniform (`min=0,max=99999,warn=7`), suggesting auth-aging is intentionally de-emphasized for this test scenario.

