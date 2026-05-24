# Research: sources/base-system/shadow/tests/newusers/11_update_gecos/config/etc/gshadow

Source group: `group-006639-c2fdef812f52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/11_update_gecos/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for `shadow` test `newusers/11_update_gecos`, defining group namespace before the test mutates account metadata.
- **Important symbols/configuration:** Standard system groups plus custom `foo:x:65535:foo`; `foo` user is explicitly listed as a member. Includes `nogroup` at `65534`, making `65535` a deliberate edge ID.
- **Dependencies:** Must stay UID/GID-consistent with companion `passwd` and `gshadow` fixtures; parsed by libc NSS `files` backend and shadow tools (`newusers`, group validation paths).
- **Integration role:** Provides authoritative primary-group mapping for `foo` (`gid=65535`) used to verify that GECOS updates do not break group relations.
- **Risks:** High numeric IDs (`65535`) can expose boundary/overflow assumptions in parsers; mismatch with `gshadow` (no `foo` entry) may be intentional but can trigger strict consistency checks.
- **Study notes:** Focus on whether test asserts only GECOS-field mutation while group records remain unchanged.

### `sources/base-system/shadow/tests/newusers/11_update_gecos/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `group` for the same test scenario.
- **Important symbols/configuration:** Most entries use `*` (locked/disabled group password); `crontab` and `Debian-exim` use `x`; no `foo` group entry present.
- **Dependencies:** Coupled to `/etc/group` for group-name parity in normal systems; consumed by shadow-group management codepaths.
- **Integration role:** Acts as control data to detect unintended writes outside passwd/GECOS update scope.
- **Risks:** Absence of `foo` while present in `/etc/group` introduces an intentional inconsistency candidate; test behavior depends on whether tooling tolerates or repairs missing gshadow entries.
- **Study notes:** Check if this case is meant to exercise non-fatal inconsistency handling during `newusers` execution.

### `sources/base-system/shadow/tests/newusers/11_update_gecos/config/etc/passwd`
- **Purpose:** Primary account fixture containing the GECOS field under test.
- **Important symbols/configuration:** `foo:x:65535:65535:User Foo - Gecos Field::/bin/sh` is the key record; GECOS is populated, home is empty, shell is `/bin/sh`. System accounts mirror Debian-like defaults.
- **Dependencies:** Must align with `/etc/shadow` (same usernames) and `/etc/group` (matching GID for primary group).
- **Integration role:** Likely the file expected to change in this test (`11_update_gecos`), especially `foo`’s GECOS text, while preserving UID/GID/shell.
- **Risks:** Empty home field for `foo` may affect strict validators; boundary UID/GID `65535` may reveal edge handling bugs.
- **Study notes:** Track exact expected delta on field 5 (GECOS) and ensure no collateral edits to account ordering or other fields.

### `sources/base-system/shadow/tests/newusers/11_update_gecos/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture corresponding to `passwd` accounts.
- **Important symbols/configuration:** `foo` has hashed password `eKzSSVkXDoVUM`; `Debian-exim` is locked (`!`); most service accounts use `*`; aging fields are populated (`lastchg`, min/max/warn).
- **Dependencies:** Username parity with `/etc/passwd` is required; interpreted by shadow auth/account-management code.
- **Integration role:** Baseline to verify GECOS updates do not alter password hashes or aging metadata.
- **Risks:** `root` has empty password field (`root::...`), which is intentionally permissive in fixtures but security-significant if reused outside tests.
- **Study notes:** Confirm test assertions include “shadow unchanged” semantics, especially for `foo` hash and aging counters.

