# Research: sources/base-system/shadow/tests/newusers/13_create_user_new-home/data/newusers.list

Source group: `group-006649-3c5822ea22d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/13_create_user_new-home/data/group`
- **Purpose:** Baseline `/etc/group` fixture plus expected post-run state for `newusers` test creating `foo` with a new home.
- **Important symbols/config:** `foo:x:1000:` is the key expected addition; system groups use fixed low GIDs; `nogroup` at `65534`.
- **Dependencies:** Must align with `passwd` (`foo` primary GID `1000`) and `gshadow` (same group names).
- **Integration role:** Input/expected authority for group database state after processing `newusers.list`.
- **Risks:** Test is sensitive to exact group membership formatting and fixed numeric IDs; distro-specific defaults could break expectations.
- **Study notes:** Confirms user-creation path also ensures matching primary group creation.

### `sources/base-system/shadow/tests/newusers/13_create_user_new-home/data/gshadow`
- **Purpose:** Shadow-group companion fixture for group security metadata.
- **Important symbols/config:** Most entries are locked (`*`); `crontab` and `Debian-exim` use `x`; `foo:*::` expected for new group.
- **Dependencies:** Must stay name-synchronized with `group`; consumed by shadow-utils group handling.
- **Integration role:** Verifies `newusers` updates both public and shadow group stores consistently.
- **Risks:** Any mismatch with `group` names or entry count can signal inconsistent account DB update logic.
- **Study notes:** New `foo` group is present but locked/no admins/members, which is expected default minimal state.

### `sources/base-system/shadow/tests/newusers/13_create_user_new-home/data/home_ls-a`
- **Purpose:** Expected directory listing evidence that home directory creation happened.
- **Important symbols/config:** `drwxr-xr-x foo:foo` for `/tmp/test-newusers/.`; parent `/tmp/test-newusers/..` is sticky world-writable (`drwxrwxrwt root:root`).
- **Dependencies:** Depends on filesystem permissions, ownership mapping from `passwd/group`, and test harness `ls -a` formatting.
- **Integration role:** Assertion artifact for “new home exists and owned by new user/group.”
- **Risks:** Output-format brittle (locale/tool variant); permission mask assumptions can fail if umask or defaults differ.
- **Study notes:** Ownership is the core invariant; parent entry indicates path rooted under `/tmp`.

### `sources/base-system/shadow/tests/newusers/13_create_user_new-home/data/newusers.list`
- **Purpose:** Input record fed to `newusers` for this scenario.
- **Important symbols/config:** `foo:fooPass:::User Foo - Gecos Field:/tmp/test-newusers:/bin/sh` sets login, plaintext source password, GECOS, home, shell.
- **Dependencies:** Parsed by `newusers`; password handling interacts with `shadow` template placeholders and hashing policy.
- **Integration role:** Single-source instruction driving creation of user/group/home in the test.
- **Risks:** Plaintext test password is intentional but sensitive; field-position correctness is critical (colon-delimited schema).
- **Study notes:** Empty UID/GID fields force tool-assigned IDs, expected here as `1000`.

### `sources/base-system/shadow/tests/newusers/13_create_user_new-home/data/passwd`
- **Purpose:** Expected `/etc/passwd` state after run.
- **Important symbols/config:** `foo:x:1000:1000:User Foo - Gecos Field:/tmp/test-newusers:/bin/sh` is the target entry.
- **Dependencies:** Must match `group` (`gid 1000`) and `shadow` (`foo` password-aging record).
- **Integration role:** Validates account creation, metadata propagation (GECOS/home/shell), and numeric ID assignment.
- **Risks:** Hardcoded UID/GID may be environment-sensitive; ordering of entries may matter if test compares full file text.
- **Study notes:** Existing system users provide realistic baseline; `foo` appended as newly created regular account.

### `sources/base-system/shadow/tests/newusers/13_create_user_new-home/data/shadow`
- **Purpose:** Expected `/etc/shadow` state including password hash and aging data.
- **Important symbols/config:** `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::` uses harness placeholders for hashed password and current day index.
- **Dependencies:** Placeholder expansion depends on test framework macros and active hash algorithm support (DES marker in token name).
- **Integration role:** Confirms password set from `newusers.list` and proper aging defaults for new user.
- **Risks:** Time-dependent field (`@TODAY@`) and hash-policy differences can cause nondeterminism if harness substitution fails.
- **Study notes:** Other accounts mostly locked (`*`/`!`), making `foo` the only newly activated credential path in this case.

