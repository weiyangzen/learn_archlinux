# Research: sources/base-system/shadow/tests/usertools/useradd/06_useradd_usage-b_invalid2/config/etc/gshadow

Source group: `group-007718-00c2594b2664`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/06_useradd_usage-b_invalid2/config/etc/group`
- **Purpose**: Static group database fixture for a `useradd` usage/error-path test (`usage-b_invalid2`), likely used as pre-state before invoking `useradd` with invalid `-b` usage.
- **Important symbols/configuration**: Standard `/etc/group` format `name:passwd:GID:members`; mostly empty member lists; includes core system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) and service groups (`www-data`, `Debian-exim`).
- **Dependencies**: Must stay consistent with `passwd` primary GIDs and with `gshadow` group names.
- **Integration role**: Provides deterministic group namespace/GID map so the test can detect whether invalid CLI handling incorrectly mutates group-related files.
- **Risks**: Any mismatch with paired fixtures (`gshadow`, `passwd`) can cause false failures unrelated to `-b` parsing; distro-specific group set may hide portability assumptions.
- **Study notes**: Useful as a canonical “minimal Debian-like” baseline for negative `useradd` tests where no account/group creation should occur.

### `sources/base-system/shadow/tests/usertools/useradd/06_useradd_usage-b_invalid2/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture paired with `group` for the same negative `useradd` test scenario.
- **Important symbols/configuration**: `/etc/gshadow` format `name:passwd:admins:members`; most entries locked with `*`; `crontab` and `Debian-exim` use `x` placeholder.
- **Dependencies**: One-to-one name alignment with `/etc/group` is required; parser behavior depends on field count/order remaining valid.
- **Integration role**: Ensures the test environment includes both public and shadow group DBs, letting test assertions catch unintended writes to either file.
- **Risks**: Divergence from `/etc/group` names or malformed records can fail setup/parsing before the target `useradd` behavior is exercised.
- **Study notes**: In negative-path testing, presence of valid `gshadow` helps prove failures are from argument validation, not missing auth/group infrastructure.

### `sources/base-system/shadow/tests/usertools/useradd/06_useradd_usage-b_invalid2/config/etc/passwd`
- **Purpose**: User account database fixture used as baseline identity state for the invalid `useradd -b` usage test.
- **Important symbols/configuration**: `/etc/passwd` entries include key system/service users (`root`, `daemon`, `www-data`, `nobody`, `Debian-exim`), with shells like `/bin/sh`, `/bin/false`; UID/GID mappings align to system-style values.
- **Dependencies**: Primary GIDs must exist in `/etc/group`; usernames should match `/etc/shadow` records.
- **Integration role**: Establishes deterministic pre-test account set so the test can verify no unintended user entry is added/modified on invalid invocation.
- **Risks**: Inconsistencies with `shadow` (missing username or UID/GID mismatch) can produce unrelated account DB errors and mask CLI-usage checks.
- **Study notes**: This fixture appears intentionally compact but realistic, good for checking “no side effects on failure” semantics.

### `sources/base-system/shadow/tests/usertools/useradd/06_useradd_usage-b_invalid2/config/etc/shadow`
- **Purpose**: Password aging/authentication shadow fixture corresponding to `passwd` for the same test case.
- **Important symbols/configuration**: `/etc/shadow` format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-style hash (`$1$...`), most system users are locked (`*`), `Debian-exim` uses `!`.
- **Dependencies**: Username set must match `/etc/passwd`; aging fields must remain parseable by shadow tools.
- **Integration role**: Completes account DB triad (`passwd`/`shadow` + group files), allowing the test harness to detect whether invalid `useradd` options trigger unintended shadow updates.
- **Risks**: Real hash material in fixtures can be sensitive in some contexts (even if test-only); malformed aging fields can fail parsing early.
- **Study notes**: Locked system accounts and stable day counters suggest the fixture is optimized for parser validity and deterministic diffing, not authentication realism.

