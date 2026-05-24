# Research: sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/data/newusers.list

Source group: `group-006754-d6bd21c168ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/data/group`
- **Purpose:** Group database fixture for the SHA256 `newusers` test case, including preexisting system groups and target user group `foo`.
- **Important symbols/config:** Standard `/etc/group` format `name:passwd:GID:members`; `foo:x:1000:` indicates a primary group expected for user `foo`.
- **Dependencies:** Must stay consistent with `passwd` (`foo` has primary GID `1000`) and `gshadow` (same group names).
- **Integration role:** Acts as expected/seed state for group entries when the test validates account creation.
- **Risks:** Any UID/GID policy differences or reordered/extra distro groups could cause brittle comparisons.
- **Study notes:** Focus on cross-file identity mapping (`foo` user/group pair at `1000`).

### `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/data/gshadow`
- **Purpose:** Shadow-group fixture paired with `group`, defining secure group-password/admin/member fields.
- **Important symbols/config:** `/etc/gshadow` format `name:passwd:admins:members`; most entries are `*` (locked), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must mirror all relevant group names from `group`; parser behavior in shadow tools for `*` vs `x`.
- **Integration role:** Ensures group-shadow consistency in the post-run filesystem image used by the test harness.
- **Risks:** Mismatch with `group` entries can fail validation; semantics of `x`/`*` can vary in tooling expectations.
- **Study notes:** Track whether the test asserts exact contents or only presence/consistency.

### `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/data/newusers.list`
- **Purpose:** Input payload to `newusers` for creating/updating account `foo`.
- **Important symbols/config:** Single record `login:password:uid:gid:gecos:home:shell`; here UID/GID/home are empty, shell is `/bin/sh`, gecos is set.
- **Dependencies:** Consumed by `newusers`; default UID/GID/home assignment logic and encryption settings determine outputs.
- **Integration role:** Primary stimulus for test `41_create_user_encrypt_SHA256`.
- **Risks:** Empty fields make outcome dependent on defaults; environment/config drift can alter expected passwd/group fields.
- **Study notes:** This file is the minimal delta driver; all other fixtures represent expected resolved state.

### `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/data/passwd`
- **Purpose:** Expected `/etc/passwd` state after processing `newusers.list`.
- **Important symbols/config:** `/etc/passwd` format `name:x:UID:GID:GECOS:home:shell`; target line is `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`.
- **Dependencies:** Must align with `group` (`foo` group exists) and `shadow` (`foo` secret stored there, `x` placeholder here).
- **Integration role:** Verification target confirming account metadata creation (identity, gecos, shell) under test defaults.
- **Risks:** Home field is empty for `foo`; if runtime policy auto-populates home, strict fixture comparison may fail.
- **Study notes:** Compare only expected invariants if framework supports tolerant assertions.

### `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256/data/shadow`
- **Purpose:** Expected `/etc/shadow` state emphasizing SHA256 password encryption for `foo`.
- **Important symbols/config:** `/etc/shadow` format `name:passwd:lastchg:min:max:warn:inactive:expire:flag`; `foo:@PASS_SHA256 fooPass@:@TODAY@:0:99999:7:::` uses harness placeholders for deterministic checks.
- **Dependencies:** Test harness must substitute/validate `@PASS_SHA256 ...@` and `@TODAY@`; depends on SHA256 hashing support in shadow/libcrypt path.
- **Integration role:** Core assertion artifact for this case: password must be SHA256-hashed and timestamped at current test day.
- **Risks:** Hash format/cost prefix differences across crypt implementations; date-rollover/timezone handling can affect `@TODAY@`.
- **Study notes:** This file encodes the main behavior under test; other files mostly validate side effects of user creation.

