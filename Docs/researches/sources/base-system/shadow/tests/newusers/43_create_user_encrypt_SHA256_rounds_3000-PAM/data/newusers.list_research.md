# Research: sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/data/newusers.list

Source group: `group-006766-faadba56b383`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/data/group`
- **Purpose:** Fixture for `/etc/group` state in this `newusers` PAM/SHA256 test case.
- **Important symbols/config:** `foo:x:1000:` establishes primary group `foo` with GID `1000`; system groups use conventional low GIDs.
- **Dependencies:** Must align with `passwd` (`foo` user has GID `1000`) and `gshadow` (`foo` group entry exists there too).
- **Integration role:** Provides expected/seed group database so test can validate user/group creation side effects.
- **Risks:** Any UID/GID mismatch across files will cause false failures unrelated to password hashing behavior.
- **Study notes:** Presence of many Debian-style baseline groups indicates this fixture models a realistic full group file, not a minimal synthetic one.

### `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/data/gshadow`
- **Purpose:** Fixture for `/etc/gshadow` paired with `group`.
- **Important symbols/config:** Most entries locked with `*`; `crontab`/`Debian-exim` use `x`; `foo:*::` exists for the new user’s primary group.
- **Dependencies:** Must stay in 1:1 name sync with `group`.
- **Integration role:** Ensures `newusers` workflow is tested with shadow-group metadata present, as on real systems.
- **Risks:** Group-name drift between `group` and `gshadow` can break tooling/parsers and invalidate test outcomes.
- **Study notes:** This file does not encode password algorithm behavior; it is structural support for account database consistency.

### `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/data/newusers.list`
- **Purpose:** Input batch for `newusers`.
- **Important symbols/config:** `foo:fooPass:::User Foo - Gecos Field::/bin/sh` supplies login, cleartext password input, GECOS, and shell; UID/GID/home are omitted for default allocation/handling.
- **Dependencies:** Consumed by `newusers`; expected results appear in `passwd`/`shadow` (and group files).
- **Integration role:** Primary stimulus for this test case.
- **Risks:** Cleartext password in fixture is intentional for testing but sensitive if reused outside isolated test context.
- **Study notes:** Given test path naming, hashing/round behavior is expected to be enforced through PAM/config outside this line.

### `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/data/passwd`
- **Purpose:** Fixture for `/etc/passwd` including expected `foo` account record.
- **Important symbols/config:** `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh` shows password field delegated to `shadow` (`x`), UID/GID `1000`, empty home, shell `/bin/sh`.
- **Dependencies:** Must match `group`/`gshadow` (`foo` GID 1000) and `shadow` (`foo` password/aging record).
- **Integration role:** Verifies account metadata creation from `newusers.list`.
- **Risks:** Empty home field is unusual and may be environment-sensitive if test harness assumes home creation behavior.
- **Study notes:** This file validates identity mapping and profile fields, not the hash itself.

### `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/data/shadow`
- **Purpose:** Fixture for `/etc/shadow` with expected encrypted password outcome for `foo`.
- **Important symbols/config:** `foo:@PASS_SHA256 fooPass@:@TODAY@:0:99999:7:::` uses template tokens:
  - `@PASS_SHA256 fooPass@` = expected SHA-256 hash expansion of input password.
  - `@TODAY@` = dynamic day-number substitution at runtime.
- **Dependencies:** Tied to `passwd` user `foo`; token expansion depends on test harness/macros and PAM hashing policy (test case name indicates SHA256 with 3000 rounds).
- **Integration role:** Core assertion point for encryption behavior and password aging initialization.
- **Risks:** If PAM stack/config differs, hash format/rounding may diverge and fail test despite correct `newusers` execution.
- **Study notes:** This is the only file directly expressing algorithm-sensitive expectations; others are mostly structural account DB consistency.

