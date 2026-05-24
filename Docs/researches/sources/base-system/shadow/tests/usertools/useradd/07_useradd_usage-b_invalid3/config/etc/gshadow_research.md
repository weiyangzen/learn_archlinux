# Research: sources/base-system/shadow/tests/usertools/useradd/07_useradd_usage-b_invalid3/config/etc/gshadow

Source group: `group-007722-b7ab94cc7c80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/07_useradd_usage-b_invalid3/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for a `useradd` test case (`07_useradd_usage-b_invalid3`), likely used to run in an isolated config root.
- **Important symbols/config**:
  - Standard group file format: `name:passwd:GID:user_list`.
  - Includes many system groups with low GIDs plus `users` (100), `nogroup` (65534), and service groups like `crontab` (101), `Debian-exim` (102).
  - Most groups have empty member lists, giving a clean baseline.
- **Dependencies**:
  - Must stay GID-consistent with `/etc/passwd` primary GIDs.
  - Must stay name-aligned with `/etc/gshadow`.
- **Integration role**:
  - Provides deterministic group namespace so `useradd` argument-validation behavior is tested without host contamination.
- **Risks**:
  - Any GID/name drift from `passwd` or `gshadow` can cause failures unrelated to `-b` validation.
  - Real distro differences (extra/missing groups) are intentionally not represented; this is a controlled fixture.
- **Study notes**:
  - Verify cross-file group coverage first when debugging test breakage.
  - Keep fixture minimal/stable; avoid adding environment-specific groups unless required by test semantics.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/07_useradd_usage-b_invalid3/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture for the same test environment.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Mostly `*`-locked entries; `crontab` and `Debian-exim` use `x`, indicating password placeholder conventions under test fixture policy.
  - Empty admin/member fields across entries.
- **Dependencies**:
  - Group names must mirror `/etc/group` exactly.
  - Parser behavior depends on valid 4-field structure for every line.
- **Integration role**:
  - Ensures `useradd` and helper library calls that touch gshadow can run consistently even when test focus is CLI usage error handling.
- **Risks**:
  - Inconsistency with `/etc/group` can trigger maintenance/parsing errors and mask intended failure mode.
  - Mixed `*`/`x` password markers may confuse reviewers if not recognized as fixture choice.
- **Study notes**:
  - Treat this as structural support data; test intent is likely argument validation, not auth policy.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/07_useradd_usage-b_invalid3/config/etc/passwd`

- **Purpose**: Baseline account database for the test sandbox.
- **Important symbols/config**:
  - Format: `user:passwd:UID:GID:gecos:home:shell`.
  - Includes root/system/service accounts (`root`, `daemon`, `www-data`, `Debian-exim`, etc.).
  - `nobody` uses UID/GID 65534; many service users use `/bin/sh`, `Debian-exim` uses `/bin/false`.
- **Dependencies**:
  - Each GID should exist in `/etc/group`.
  - Each username should exist in `/etc/shadow`.
- **Integration role**:
  - Supplies existing-user/UID state so `useradd` can perform checks in a reproducible environment.
- **Risks**:
  - Missing user-shadow pairing or bad shells/homes could fail setup paths before the `-b` invalid-usage path is exercised.
- **Study notes**:
  - When triaging failures, validate tuple consistency (`user`, `UID`, `GID`) across passwd/shadow/group first.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/07_useradd_usage-b_invalid3/config/etc/shadow`

- **Purpose**: Secure password-aging fixture matching the passwd entries.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - `root` has an MD5-style hash entry (`$1$...`), most others are locked with `*`, `Debian-exim` with `!`.
  - Aging fields are populated (`12977/12991`, `0`, `99999`, `7`) for deterministic parsing.
- **Dependencies**:
  - Username set must align with `/etc/passwd`.
  - Consumed alongside passwd by shadow library functions invoked by `useradd`.
- **Integration role**:
  - Prevents host shadow state from affecting test results; guarantees known account/password metadata.
- **Risks**:
  - Account name mismatches or malformed aging fields can cause early parse/user lookup failures, hiding intended CLI usage test outcome.
- **Study notes**:
  - Different lock markers (`*` vs `!`) may influence account-lock semantics; here they mainly provide realistic fixture variance while remaining non-login.

