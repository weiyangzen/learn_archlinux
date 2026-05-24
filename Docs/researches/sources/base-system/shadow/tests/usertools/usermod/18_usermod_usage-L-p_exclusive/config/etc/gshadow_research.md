# Research: sources/base-system/shadow/tests/usertools/usermod/18_usermod_usage-L-p_exclusive/config/etc/gshadow

Source group: `group-008083-0e632dd75b5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/18_usermod_usage-L-p_exclusive/config/etc/group`

- **Purpose**: Group database fixture for a `usermod` test scenario (`18_usermod_usage-L-p_exclusive`), providing deterministic GID/name mappings.
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) plus `users`, `nogroup`.
  - Service-style groups like `crontab` (GID 101) and `Debian-exim` (GID 102).
  - No explicit group member lists (4th field mostly empty), so membership likely resolved via primary GID in `passwd`.
- **Dependencies**:
  - Must stay aligned with `etc/gshadow` (same group names).
  - Referenced with `passwd` primary GIDs (e.g., `foo` uses GID 100 => `users`).
- **Integration role**:
  - Acts as input state for `usermod` behavior checks; ensures parser and account/group lookup paths have realistic Debian-like data.
- **Risks**:
  - If `group` and `gshadow` diverge, test failures may be unrelated to `-L/-p` usage semantics.
  - Empty membership fields can hide supplementary-group edge cases.
- **Study notes**:
  - Good baseline for confirming ID consistency and that test focuses on option handling, not complex group membership mutations.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/18_usermod_usage-L-p_exclusive/config/etc/gshadow`

- **Purpose**: Secure group database companion fixture for the same test.
- **Important symbols/configuration**:
  - Mirrors `group` entries one-for-one.
  - Most passwords are `*` (locked/no group password); `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty across entries.
- **Dependencies**:
  - Structural parity with `etc/group` is required by shadow tools.
- **Integration role**:
  - Ensures group-security metadata exists so `usermod` test runs in a realistic shadow-enabled environment.
- **Risks**:
  - `*` vs `x` distinctions may affect behavior in some tools; accidental edits can change non-target behavior.
  - Empty admin/member fields means no coverage of gshadow membership synchronization.
- **Study notes**:
  - For this usage-focused case, the file appears mostly scaffolding; parity and parseability are the critical properties.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/18_usermod_usage-L-p_exclusive/config/etc/passwd`

- **Purpose**: User account fixture defining UID/GID/home/shell context for `usermod` test execution.
- **Important symbols/configuration**:
  - Includes system accounts plus:
    - `Debian-exim` (UID/GID 102, shell `/bin/false`).
    - `foo` (UID/GID 1000, home `/nonexistent`, shell `/bin/sh`) likely candidate test user.
  - `nobody` present with UID/GID 65534.
- **Dependencies**:
  - GID references must exist in `group`.
  - Usernames should match `shadow` entries where password-aging/lock state is needed.
- **Integration role**:
  - Primary source for identity and account metadata consumed by `usermod`.
  - Provides a non-system user (`foo`) suitable for option validation tests without touching core accounts.
- **Risks**:
  - `foo` has no corresponding `shadow` entry in provided data; behavior depends on how test harness/tool handles missing shadow records.
  - `/nonexistent` homes and mixed shells can trigger side effects in unrelated tests if reused.
- **Study notes**:
  - Validate whether the test intentionally avoids mutating `foo` password state (relevant since case name references `-L` and `-p`).

## FILE: `sources/base-system/shadow/tests/usertools/usermod/18_usermod_usage-L-p_exclusive/config/etc/shadow`

- **Purpose**: Secure password/aging fixture for users in this test environment.
- **Important symbols/configuration**:
  - `root` has a real hash (`$1$...`, MD5-crypt format).
  - Most system users use `*` (locked/unusable password).
  - `Debian-exim` uses `!` (locked).
  - Common aging fields: `lastchg` ~12977/12991, min `0`, max `99999`, warn `7`.
- **Dependencies**:
  - Should correspond to `passwd` usernames; currently includes many but not `foo`.
- **Integration role**:
  - Enables lock/password-path code in `usermod` to run against realistic shadow data.
  - Critical when testing options touching password state (as suggested by `-L`/`-p` in path name).
- **Risks**:
  - Missing `foo` shadow entry may influence expected error path (could be intentional or fragile).
  - Legacy MD5 hash format for `root` is weak by modern standards (fine for fixture realism, but worth noting).
- **Study notes**:
  - Distinguish test intent: if this case is about CLI usage exclusivity, shadow contents are likely setup-only; if any password mutation is attempted, entry coverage becomes significant.

