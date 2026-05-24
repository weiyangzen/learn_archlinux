# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/22_chgpasswd_password_SHA512/config/etc/gshadow

Source group: `group-005717-f62d59453a45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for the `chgpasswd` SHA512 test case, defining system and service groups before test execution.
- **Important symbols/config:** Standard `/etc/group` format `name:passwd:GID:members`; most entries use `x` (shadowed group password model). Includes expected low GIDs (`root:0`, `users:100`, `nogroup:65534`) plus service groups like `crontab:101`, `Debian-exim:102`.
- **Dependencies:** Must stay aligned with `/etc/passwd` primary GIDs and `/etc/gshadow` group names; mismatches would cause account/group resolution failures in tools under test.
- **Integration role:** Provides deterministic group identity map for `tests/grouptools/chgpasswd/22_chgpasswd_password_SHA512`.
- **Risks:** Empty member lists everywhere means this fixture does not exercise supplementary-group membership updates; may miss bugs tied to member parsing/writes.
- **Study notes:** Good reference for validating parser behavior on many system groups and high-ID edge (`65534`).

### `config/etc/gshadow`
- **Purpose:** Secure group-shadow companion fixture for `/etc/group`, used when group password data is separated.
- **Important symbols/config:** Format `group:passwd:admins:members`; mostly `*` in password field (non-usable/locked group password), with `crontab:x::` and `Debian-exim:x::` as notable variants.
- **Dependencies:** Names must match `/etc/group` exactly; `x` markers in `/etc/group` imply this file is authoritative for group password/admin/member metadata.
- **Integration role:** Ensures `chgpasswd` test runs in an environment where shadow-group semantics are present, not flat `/etc/group`-only mode.
- **Risks:** Lack of admins/members in all entries limits coverage for admin/member list preservation during writes.
- **Study notes:** Compare behavior differences between `*` and `x` group password fields when tracing test expectations.

### `config/etc/passwd`
- **Purpose:** User account fixture defining login names, UIDs, primary GIDs, home dirs, and shells for the test sandbox.
- **Important symbols/config:** Format `user:x:UID:GID:GECOS:home:shell`; system-heavy account set with `root`, daemon/service users, `nobody`, and `Debian-exim` (`/bin/false` shell).
- **Dependencies:** Primary GIDs must exist in `/etc/group`; usernames must match `/etc/shadow` entries for password-aging/auth behavior.
- **Integration role:** Provides identity layer that `chgpasswd`/related account tools rely on when applying password changes and validating account existence.
- **Risks:** No regular human user account in fixture, so coverage is mostly system-account semantics.
- **Study notes:** UID/GID coherence is strong; useful for testing service-account handling and non-login shell preservation.

### `config/etc/shadow`
- **Purpose:** Password-hash and aging-policy fixture for users, likely the main pre-state for validating `chgpasswd` hash algorithm handling.
- **Important symbols/config:** Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` starts with `$1$...` (MD5-crypt marker), many accounts use `*` (disabled), `Debian-exim` uses `!` (locked).
- **Dependencies:** Usernames must match `/etc/passwd`; aging fields are consumed by shadow-utils logic during password updates.
- **Integration role:** Critical input to a test named `chgpasswd_password_SHA512`; likely used to verify that updates write SHA512 hashes regardless of differing initial hash formats.
- **Risks:** Static day counters (`12977`/`12991`) can hide time-related behavior; sparse variation in aging policy limits boundary coverage.
- **Study notes:** The preexisting MD5-style root hash is the key signal in this fixture and likely intentional to test algorithm transition behavior.

