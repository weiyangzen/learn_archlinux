# Research: sources/base-system/shadow/tests/newusers/06_create_user_gid/config/etc/gshadow

Source group: `group-006619-ba702bb4e626`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/06_create_user_gid/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `newusers` test case `06_create_user_gid`; defines existing group namespace before the test runs.
- **Important symbols/config**:
  - Standard `name:x:GID:members` format.
  - Includes many low/system GIDs (`0..60`), regular/shared groups (`users:x:100`), and sentinel `nogroup:x:65534`.
  - Explicit entries for `crontab` (101) and `Debian-exim` (102), relevant to collision/selection behavior when assigning GIDs.
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - Interacts with `passwd` primary GID values (users reference group IDs here).
- **Integration role**:
  - Defines occupied/free GID space used by `newusers` when creating users/groups in this scenario.
- **Risks**:
  - Any mismatch with `gshadow` or `passwd` can make failures ambiguous (parser vs logic failure).
  - Sparse/non-contiguous GIDs can hide assumptions in allocator logic.
- **Study notes**:
  - Verify whether test expects exact GID reuse, next-free allocation, or strict supplied GID honoring against this map.

### `sources/base-system/shadow/tests/newusers/06_create_user_gid/config/etc/gshadow`
- **Purpose**: Shadow-group fixture paired with `/etc/group`; supplies secure group metadata for same pre-test state.
- **Important symbols/config**:
  - `name:password:admins:members` format.
  - Most groups use `*` (locked/no direct group password); `crontab` and `Debian-exim` use `x`.
- **Dependencies**:
  - Group names must mirror `/etc/group`.
  - Used by shadow tools expecting both group databases to be coherent.
- **Integration role**:
  - Ensures `newusers`/related helpers operate in a realistic shadow-enabled environment, not only plain `group`.
- **Risks**:
  - Password marker differences (`*` vs `x`) may affect edge-path behavior if tooling distinguishes them.
  - Missing/extra groups relative to `/etc/group` can trigger unrelated validation errors.
- **Study notes**:
  - Confirm whether test assertions include `gshadow` updates or only `group`/`passwd` outcomes.

### `sources/base-system/shadow/tests/newusers/06_create_user_gid/config/etc/passwd`
- **Purpose**: Baseline account database fixture defining existing users and primary GIDs.
- **Important symbols/config**:
  - `name:x:UID:GID:gecos:home:shell` format.
  - System/service users dominate; includes `nobody` (`65534:65534`) and `Debian-exim` (`102:102`).
  - Primary GIDs map into `/etc/group` IDs, forming cross-file integrity checks.
- **Dependencies**:
  - Requires matching GID presence in `/etc/group`.
  - Password placeholders defer actual credential state to `/etc/shadow`.
- **Integration role**:
  - Establishes pre-existing UID/GID landscape `newusers` must avoid conflicting with during creation.
- **Risks**:
  - If a new test user reuses existing UID/GID without explicit policy, behavior may differ by implementation/settings.
  - Shell/home defaults here may influence unrelated validation in broader test harnesses.
- **Study notes**:
  - For `create_user_gid`, focus on whether new primary GID creation/selection is validated against this occupied set.

### `sources/base-system/shadow/tests/newusers/06_create_user_gid/config/etc/shadow`
- **Purpose**: Secure password-aging fixture complementing `/etc/passwd`.
- **Important symbols/config**:
  - `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has empty password field; many system accounts are locked with `*`; `Debian-exim` locked with `!`.
  - Aging fields mostly uniform (`0:99999:7`) with fixed `lastchg` values (`12977/12991`).
- **Dependencies**:
  - Usernames must mirror `/etc/passwd`.
  - Parsed by shadow-aware account tools during user creation/update flows.
- **Integration role**:
  - Keeps fixture realistic for code paths that read/write shadow entries when adding users.
- **Risks**:
  - Different lock markers (`*` vs `!`) can matter in auth/account-state logic.
  - An empty root password may be intentional fixture data but could surprise generic safety checks.
- **Study notes**:
  - Check whether this test expects `newusers` to append/update shadow entries for created users in addition to GID behavior.

