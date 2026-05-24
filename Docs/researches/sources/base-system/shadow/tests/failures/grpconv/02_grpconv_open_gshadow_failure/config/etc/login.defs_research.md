# Research: sources/base-system/shadow/tests/failures/grpconv/02_grpconv_open_gshadow_failure/config/etc/login.defs

Source group: `group-005351-3939323dfa15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for `grpconv` failure test case `02_grpconv_open_gshadow_failure`.
- **Important symbols/config:** Standard Debian-style system groups (`root`..`nogroup`) plus test account group `foo:x:1000:`; all entries use `x` in password field (expecting password data in `gshadow`).
- **Dependencies:** Must stay consistent with:
  - `passwd` primary GIDs (notably `foo` gid `1000`, `Debian-exim` gid `102`, `nobody` gid `65534` via `nogroup`)
  - `gshadow` group-name parity.
- **Integration role:** Input data that `grpconv` reads and rewrites/validates when synchronizing group and gshadow databases.
- **Risks:** Any missing/misaligned group entry vs `gshadow` can change failure mode (consistency error vs open failure), reducing test specificity.
- **Study notes:** Verify test harness assertions target open/write failure on `gshadow`, not schema mismatch; this file currently appears internally consistent.

### `config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for the same `grpconv` failure scenario.
- **Important symbols/config:** Format `group:passwd:admins:members`; most passwd fields are `*` (disabled), with `crontab`/`Debian-exim` using `x`; includes `foo:*::`.
- **Dependencies:** Name set should match `/etc/group`; `grpconv` expects readable/processable gshadow semantics.
- **Integration role:** Primary target file in this scenario (`open_gshadow_failure`), likely intended to trigger a failing open/update path during conversion.
- **Risks:** If this file is accidentally writable/readable in unexpected ways, test may not hit intended branch. Special passwd tokens (`*`, `x`) can also affect edge-path behavior if parser logic changes.
- **Study notes:** Confirm how test injects failure (permissions, path substitution, FD errors) because content alone does not force open failure.

### `config/etc/login.defs`
- **Purpose:** Global shadow/login utility defaults used by test environment for deterministic behavior.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, `UID_MAX 60000`, password aging defaults, logging flags, `USERGROUPS_ENAB yes`, Debian/PAM-heavy defaults.
- **Dependencies:** Influences shadow tool behavior broadly; aligns with fixture IDs (`foo` at UID/GID `1000`).
- **Integration role:** Environmental config loaded by shadow utilities; stabilizes assumptions during test execution even if `grpconv` mostly focuses on group/gshadow files.
- **Risks:** Drift from expected distro defaults can subtly alter utility behavior or warnings, making failure tests brittle across versions.
- **Study notes:** Check whether this specific test actually reads `login.defs` settings or just requires its presence for full chroot-like fixture realism.

### `config/etc/passwd`
- **Purpose:** User account database fixture paired with group/shadow data.
- **Important symbols/config:** Standard system users plus `foo:x:1000:1000::/nonexistent:/bin/sh`; `Debian-exim` shell `/bin/false`; `nobody` uses gid `65534`.
- **Dependencies:** Must match `shadow` usernames and `group` GIDs for coherent NSS-style account state.
- **Integration role:** Ancillary context for shadow tool execution; supports realistic system dataset while testing `grpconv`.
- **Risks:** Username/GID mismatches with `shadow` or `group` can create unrelated failures and mask intended gshadow-open error path.
- **Study notes:** Parity with `shadow` is intact for listed users; no obvious fixture inconsistency.

### `config/etc/shadow`
- **Purpose:** Secure password aging/auth database fixture.
- **Important symbols/config:** Root has an MD5-crypt hash (`$1$...`), most system accounts locked with `*`, `Debian-exim` and `foo` locked with `!`; standard aging fields (`:0:99999:7`).
- **Dependencies:** Usernames must mirror `/etc/passwd`; shadow tooling may validate this on startup even when testing group conversion.
- **Integration role:** Completes realistic account state for test sandbox; reduces unrelated initialization errors from shadow utilities.
- **Risks:** Weak/legacy hash format (MD5-crypt) is fine for test data but could trigger policy warnings in stricter builds; mismatched entries would redirect failures away from target scenario.
- **Study notes:** Root hash appears static test fixture data, not production-safe credentials; acceptable in isolated test corpus.

