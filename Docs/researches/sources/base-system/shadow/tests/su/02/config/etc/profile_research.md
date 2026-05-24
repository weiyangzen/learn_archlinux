# Research: sources/base-system/shadow/tests/su/02/config/etc/profile

Source group: `group-006943-ec037f128219`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/su/02/config/etc/group`
- **Purpose:** Static group database fixture for `su` test case `02`; defines canonical system groups plus test-specific principals.
- **Important symbols/config:** Format is `name:x:GID:members`. Includes high-ID test group `myuser:x:424242:` and standard low-ID groups (`root`, `daemon`, etc.).
- **Dependencies:** Must stay consistent with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/su/02/config/etc/passwd ) primary GIDs and with [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/su/02/config/etc/gshadow ) group-name coverage.
- **Integration role:** Supplies GID/name resolution and supplementary-group lookups when `su`/libc parse local NSS files in the test environment.
- **Risks:** `testsuite` user in `passwd` uses GID `424243`, but no matching group entry exists here; behavior may depend on how strictly callers require resolvable primary groups.
- **Study notes:** This file is mostly Debian-like baseline data, likely to keep account/group behavior realistic while isolating a few test identities.

## `sources/base-system/shadow/tests/su/02/config/etc/gshadow`
- **Purpose:** Shadowed group metadata fixture paired with `group`.
- **Important symbols/config:** Format is `group:passwd:admins:members`. Most entries use `*` (no group password auth); a few (`crontab`, `Debian-exim`, `myuser`) use `x` meaning password stored/expected in gshadow semantics.
- **Dependencies:** Name set should mirror [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/su/02/config/etc/group ); consumers include shadow-utils group parsing paths.
- **Integration role:** Enables tests to exercise code paths that read `gshadow` without requiring real host `/etc` data.
- **Risks:** Mixed `*` vs `x` markers can change group-password interpretation; if test assertions assume one model, edits here can silently invalidate intent.
- **Study notes:** No explicit admins/members are configured, so this fixture focuses on password-field handling, not delegated group administration.

## `sources/base-system/shadow/tests/su/02/config/etc/passwd`
- **Purpose:** User account fixture for `su` tests, including system users and two test identities.
- **Important symbols/config:** 
  - `myuser:x:424242:424242::/home/:/bin/sh`
  - `testsuite::424243:424243::/home:/bin/bash` (empty passwd field in `passwd`)
  - `root` uses `/bin/bash`; many service users use `/bin/sh`; `Debian-exim` uses `/bin/false`.
- **Dependencies:** Password verification for accounts with `x` depends on [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/su/02/config/etc/shadow ); primary GIDs depend on [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/su/02/config/etc/group ).
- **Integration role:** Drives account lookup, shell selection, home-directory resolution, and target-user selection in `su` behavior tests.
- **Risks:** `testsuite` has no shadow entry in provided fixture; auth behavior for that account may differ by code path/config. Missing group for GID `424243` is another potential edge-case trigger.
- **Study notes:** Presence of both interactive shells and `/bin/false` service account suggests fixture is meant to cover permissive and non-login account patterns.

## `sources/base-system/shadow/tests/su/02/config/etc/profile`
- **Purpose:** Stub profile file in test `/etc` tree.
- **Important symbols/config:** File is empty.
- **Dependencies:** Only relevant if shell startup scripts are sourced during `su` session setup.
- **Integration role:** Prevents host profile leakage while keeping expected path present.
- **Risks:** If a test expects environment initialization from `/etc/profile`, this fixture intentionally provides none.
- **Study notes:** Empty-by-design fixtures are useful for deterministic env behavior; check test scripts for explicit env setup.

## `sources/base-system/shadow/tests/su/02/config/etc/shadow`
- **Purpose:** Password/aging fixture for accounts referenced in `passwd`.
- **Important symbols/config:** 
  - `root` and `myuser` have `$1$...` hashes (MD5-crypt format).
  - Many system users use `*` (disabled login).
  - `Debian-exim` uses `!` (locked).
  - Aging fields mostly `:12977/12991:0:99999:7:::`.
- **Dependencies:** Must align with `passwd` usernames that use `x` in passwd field.
- **Integration role:** Core authentication source for `su` password checks under file-based account backend.
- **Risks:** Legacy `$1$` hashes are weak cryptographically (fine for tests, not production). `testsuite` user from `passwd` has no corresponding shadow entry in this fixture.
- **Study notes:** The mix of valid hash, locked, and disabled entries is useful for exercising divergent auth outcomes in a single scenario.

