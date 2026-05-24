# Research: sources/base-system/shadow/tests/failures/newusers/04_newusers_open_gshadow_failure/config/etc/login.defs

Source group: `group-005384-fb04f61b5530`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/newusers/04_newusers_open_gshadow_failure/config/etc/group`
- **Purpose:** Group database fixture for a `newusers` failure test; establishes a realistic baseline of system groups.
- **Important symbols/config:** Standard `/etc/group` format `name:x:GID:members`; mostly empty member lists; includes key groups like `shadow` (GID 42), `sudo` (27), `users` (100), `nogroup` (65534), plus Debian-specific service groups (`Debian-exim`, `www-data`).
- **Dependencies:** Must stay name/GID-consistent with `passwd` primary GIDs and with `gshadow` group-name entries.
- **Integration role:** Used by the test sandbox as the authoritative plain group map while `newusers` processes account/group updates.
- **Risks:** Any drift vs `gshadow` or `passwd` can cause failures unrelated to the intended “open gshadow” path, reducing test signal quality.
- **Study notes:** Member lists are intentionally sparse, keeping focus on parser/open-path behavior rather than membership merge logic.

### FILE: `sources/base-system/shadow/tests/failures/newusers/04_newusers_open_gshadow_failure/config/etc/gshadow`
- **Purpose:** Shadow-group fixture paired with `group`; required for tools that maintain secure group metadata.
- **Important symbols/config:** Format `group:passwd:admins:members`; most entries use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x` placeholders.
- **Dependencies:** Must mirror `group` names exactly; `newusers` and shadow utilities depend on successful open/read/write semantics for this file.
- **Integration role:** Central file for this specific failure scenario (`newusers_open_gshadow_failure`), likely the target of injected open/access failure in the harness.
- **Risks:** Inconsistent password-field conventions (`*` vs `x`) may affect behavior if code branches on those values; mismatches with `group` can produce confounding errors.
- **Study notes:** Presence of a fully populated `gshadow` suggests failure is probably induced externally (permissions/path/harness), not by file absence in this fixture.

### FILE: `sources/base-system/shadow/tests/failures/newusers/04_newusers_open_gshadow_failure/config/etc/login.defs`
- **Purpose:** Policy/config fixture for shadow tools, providing defaults used by account-management commands during test execution.
- **Important symbols/config:** `MAIL_DIR`, `UID_MIN/UID_MAX`, `GID_MIN/GID_MAX`, password aging (`PASS_*`), login behavior (`LOGIN_RETRIES`, `LOGIN_TIMEOUT`), `USERGROUPS_ENAB yes`, path env (`ENV_SUPATH`, `ENV_PATH`).
- **Dependencies:** Parsed by shadow utilities (`newusers`, `useradd` family). Interacts indirectly with PAM-managed behavior noted in comments.
- **Integration role:** Stabilizes command behavior in the isolated config root so failures are attributable to the targeted gshadow-open path.
- **Risks:** Large legacy/comment-heavy file can hide test-relevant defaults; distro-specific defaults may differ from upstream and affect reproducibility.
- **Study notes:** Many options are marked obsolete/PAM-handled; for this test, key relevance is deterministic ID ranges and baseline account policy, not login runtime behavior.

### FILE: `sources/base-system/shadow/tests/failures/newusers/04_newusers_open_gshadow_failure/config/etc/passwd`
- **Purpose:** User account fixture defining baseline identities before `newusers` runs.
- **Important symbols/config:** Standard `/etc/passwd` tuples; system/service accounts only; shells mostly `/bin/sh`, with `Debian-exim` using `/bin/false`; `nobody` and `sync` special cases included.
- **Dependencies:** Primary GIDs must exist in `group`; account names should match `shadow`.
- **Integration role:** Input state for account existence/collision checks and UID/GID relationship handling during `newusers`.
- **Risks:** Name/GID mismatch with `group` or missing `shadow` peer entries can create unrelated failures; service-account shells/home paths may trigger side behaviors in broader tests.
- **Study notes:** Fixture resembles Debian base accounts, useful for realistic parser coverage without user-created accounts.

### FILE: `sources/base-system/shadow/tests/failures/newusers/04_newusers_open_gshadow_failure/config/etc/shadow`
- **Purpose:** Secure password-aging fixture corresponding to `passwd`.
- **Important symbols/config:** Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; most service accounts are locked (`*`), `Debian-exim` is disabled (`!`), root has an old MD5-style hash marker (`$1$...`).
- **Dependencies:** Entry names must align 1:1 with `passwd`; interpreted alongside `login.defs` aging defaults by shadow tools.
- **Integration role:** Ensures `newusers` runs against a complete account database stack (`passwd`/`shadow` + `group`/`gshadow`) so gshadow-open failure is isolated.
- **Risks:** Outdated hash format in fixture could be flagged by stricter policy checks in newer environments; any missing user parity with `passwd` causes non-target failures.
- **Study notes:** This file mainly supports structural completeness for tests; password strength/modern hashing is not the focus in this failure case.

