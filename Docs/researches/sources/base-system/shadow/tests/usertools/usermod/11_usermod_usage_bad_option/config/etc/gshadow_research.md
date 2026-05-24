# Research: sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/config/etc/gshadow

Source group: `group-008054-c144accb72c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/config/etc/group`
- **Purpose:** Fixture `group` database for the `usermod` bad-option usage test; provides a realistic baseline of system groups.
- **Important symbols/config:** Standard `name:x:GID:members` format; mostly empty membership lists; includes common low GIDs plus `users:100`, `nogroup:65534`, and service groups like `crontab:101`, `Debian-exim:102`.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names/GIDs.
- **Integration role:** `usermod` reads this as one of the canonical account DB files during option parsing / validation paths in test environment.
- **Risks:** Any drift vs `passwd`/`gshadow` can cause failures unrelated to “bad option” behavior; hardcoded distro-style IDs may encode Debian assumptions.
- **Study notes:** Verify whether the test asserts only usage/error text (no mutation) or also checks file non-modification.

### `sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/config/etc/gshadow`
- **Purpose:** Shadow group companion fixture to `group`, enabling full shadow-utils behavior in test runs.
- **Important symbols/config:** `name:passwd:admins:members`; most passwords are `*` (locked/no direct group password); `crontab` and `Debian-exim` use `x` instead.
- **Dependencies:** Name alignment with `group` is required; parser behavior depends on valid 4-field structure.
- **Integration role:** Ensures `usermod` test environment includes both public and shadow group DBs, matching real `/etc` setups.
- **Risks:** `*` vs `x` semantics can affect edge parsing in some tools; mismatched entries vs `group` can mask intended CLI-option test scope.
- **Study notes:** Check whether `usermod` codepath touched by invalid options opens `gshadow` eagerly or exits before DB access.

### `sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/config/etc/passwd`
- **Purpose:** Fixture `passwd` database defining system users for the test sandbox.
- **Important symbols/config:** `name:x:UID:GID:gecos:home:shell`; includes only system/service users (`root`, `daemon`, `www-data`, `nobody`, `Debian-exim`), no normal interactive user.
- **Dependencies:** UID/GID mapping must match `group`; corresponding accounts must exist in `shadow`.
- **Integration role:** Primary identity source for `usermod`; used for account lookup and option target validation if parsing reaches that stage.
- **Risks:** Absence of a typical non-system user may limit behavioral coverage beyond usage-error paths; shell/home values are distro-specific.
- **Study notes:** For this “bad option” case, confirm whether target username is even consumed or parser exits before user resolution.

### `sources/base-system/shadow/tests/usertools/usermod/11_usermod_usage_bad_option/config/etc/shadow`
- **Purpose:** Shadow password/aging fixture paired with `passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-style hash (`$1$...`), most service users are `*`, `Debian-exim` is `!` (locked).
- **Dependencies:** Entry names must match `passwd`; aging fields must remain parseable by shadow-utils libraries.
- **Integration role:** Completes auth/account metadata so test runs against realistic account state even if command should fail on usage.
- **Risks:** Historical hash format and old day counts may trigger policy/tooling warnings in stricter environments; inconsistency with `passwd` would create unrelated failures.
- **Study notes:** If the test verifies “no side effects,” this file is a key sentinel for ensuring invalid options do not alter password aging data.

