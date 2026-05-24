# Research: sources/base-system/shadow/tests/usertools/01/config/etc/gshadow

Source group: `group-007306-9df54fd60830`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/01/config/etc/group`
- **Purpose**: Fixture `group` database for `shadow` usertools tests (`tests/usertools/01`), modeling a Debian-like baseline of system groups.
- **Important symbols/config**: `name:x:GID:members` format; mostly empty membership lists; fixed low-numbered system GIDs plus `nogroup:65534`, and service groups like `www-data`, `Debian-exim`.
- **Dependencies**: Must align with `passwd` primary GIDs and `gshadow` group names for tools that read/update both files.
- **Integration role**: Input state for group-management test cases (lookup, add/modify behavior, ID handling, service account group presence).
- **Risks**: Stale distro-specific IDs can make tests brittle across environments; apparent cross-file asymmetries may be intentional but can mask real regressions if not validated explicitly.
- **Study notes**: Check name/GID parity against `gshadow`; compare primary GIDs referenced from `passwd`; note extra groups not tied to local users (common in system fixtures).

### `sources/base-system/shadow/tests/usertools/01/config/etc/gshadow`
- **Purpose**: Secure-group fixture paired with `group`, used by tools that manage group passwords/admin/member metadata.
- **Important symbols/config**: `name:passwd:admins:members`; most entries use `*` (non-usable/disabled group password), while `crontab` and `Debian-exim` use `x`, giving parser/behavior variation.
- **Dependencies**: Strongly coupled to `group` by group name; consumed by shadow utilities that must keep `group`/`gshadow` synchronized.
- **Integration role**: Exercises code paths for reading/writing gshadow fields and handling different password markers.
- **Risks**: Name drift from `group` would break sync logic; unusual marker mix (`*` vs `x`) can produce subtle behavior differences if code assumes one convention.
- **Study notes**: Verify every `group` entry exists here (it does in this fixture); inspect tests for expected handling of `x` entries specifically.

### `sources/base-system/shadow/tests/usertools/01/config/etc/passwd`
- **Purpose**: Fixture `passwd` account database for system/user account operations in usertools tests.
- **Important symbols/config**: `name:x:UID:GID:GECOS:home:shell`; includes root, classic system accounts, `nobody` (`65534:65534`), and service account `Debian-exim` with `/bin/false`.
- **Dependencies**: Primary GIDs must exist in `group`; account names should map to `shadow` entries for authentication/aging semantics.
- **Integration role**: Baseline user set for account lookup/modification tests and UID/GID policy behavior.
- **Risks**: Debian-flavored account set may hide portability issues; missing interactive users means limited coverage of non-system account flows.
- **Study notes**: Cross-check UID/GID coherence with `group`; ensure every passwd user has a corresponding `shadow` line (true in this fixture).

### `sources/base-system/shadow/tests/usertools/01/config/etc/shadow`
- **Purpose**: Fixture `shadow` password/aging database paired with `passwd` for authentication-related test behavior.
- **Important symbols/config**: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-style hash (`$1$...`), most system users are `*` (locked), `Debian-exim` is `!` (explicitly disabled).
- **Dependencies**: Requires one-to-one username alignment with `passwd`; interpreted by shadow utilities for lock state and aging fields.
- **Integration role**: Enables tests for password marker handling, lock semantics (`*` vs `!`), and aging-field parsing.
- **Risks**: Embedded real hash (even test-only) and legacy MD5 format are insecure outside fixture context; hardcoded aging numbers can make assumptions opaque.
- **Study notes**: Confirm tool behavior differences for `*` and `!`; verify whether tests assert aging fields or only parse/load them.

