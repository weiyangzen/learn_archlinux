# Research: sources/base-system/shadow/tests/grouptools/groupadd/05_groupadd_set_GID/config/etc/login.defs

Source group: `group-006028-abed903730ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for `groupadd` test case `05_groupadd_set_GID`, providing a realistic pre-existing group database.
- **Important symbols/config:** Standard `name:x:GID:members` format; includes low system GIDs (`0..60`), regular groups (`users:100`), and high reserved (`nogroup:65534`).
- **Key test-relevant entries:** `crontab:101` and `Debian-exim:102` are present, so adjacent GID space near `GID_MIN=100` is partially occupied.
- **Dependencies:** Must stay consistent with `gshadow`; indirectly related to `passwd` primary GIDs.
- **Integration role:** Input state for `groupadd` resolution logic (collision checks, explicit `-g` behavior, and allocator behavior when explicit GID is requested).
- **Risks/study notes:** Any mismatch with `gshadow` or accidental duplicate GIDs can change expected test outcomes; group membership columns are empty, so this fixture isolates GID allocation behavior from membership behavior.

### `config/etc/gshadow`
- **Purpose:** Secure group database companion for `/etc/group` in the same test fixture.
- **Important symbols/config:** `name:passwd:admins:members` format; mostly `*` (locked/no usable group password), with `x` for `crontab` and `Debian-exim`.
- **Dependencies:** Must mirror group names from `/etc/group`; tools may require synchronized updates across both files.
- **Integration role:** Ensures `groupadd` and related tools can operate in an environment with both group databases enabled.
- **Risks/study notes:** Divergence from `/etc/group` can cause tool errors or undefined test behavior not related to target GID logic.

### `config/etc/login.defs`
- **Purpose:** Global shadow-suite policy fixture controlling defaults for account/group tools.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000` are central for automatic group ID selection; `UID_MIN 1000`, `UID_MAX 60000` are also defined.
- **Dependencies:** Consumed by `groupadd`/`useradd` logic for default ranges; interacts with current occupancy in `/etc/group`.
- **Integration role:** Defines allocator boundaries so the test can validate explicit GID setting against realistic policy constraints.
- **Risks/study notes:** Changes to `GID_MIN/GID_MAX` or parser-sensitive formatting can silently alter expected groupadd behavior; many other options are PAM-obsoleted and mostly noise for this specific test.

### `config/etc/passwd`
- **Purpose:** User account fixture backing NSS consistency and primary-group relationships.
- **Important symbols/config:** Standard `name:x:UID:GID:gecos:home:shell`; system users map to existing groups (e.g., `www-data:33:33`, `Debian-exim:102:102`).
- **Dependencies:** Primary GIDs should exist in `/etc/group`; password status is delegated to `/etc/shadow`.
- **Integration role:** Provides realistic account context so group database operations run against coherent passwd/group state.
- **Risks/study notes:** Inconsistencies between user primary GIDs and group entries can introduce failures unrelated to `groupadd -g` semantics.

### `config/etc/shadow`
- **Purpose:** Secure password/aging fixture paired with `/etc/passwd`.
- **Important symbols/config:** Root has an old MD5-style hash (`$1$...`), most system accounts are locked (`*`), `Debian-exim` is disabled (`!`); aging fields are populated.
- **Dependencies:** Must align 1:1 with `/etc/passwd` usernames.
- **Integration role:** Completes a realistic `/etc` auth dataset for shadow tool execution, even though `groupadd` itself is group-focused.
- **Risks/study notes:** Crypt format is legacy/insecure for production but acceptable in test fixtures; username mismatches with `/etc/passwd` can break tool assumptions during setup.

