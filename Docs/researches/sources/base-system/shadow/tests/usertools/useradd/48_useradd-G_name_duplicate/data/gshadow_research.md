# Research: sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/data/gshadow

Source group: `group-007888-88ed56a41221`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/data/group`

- Purpose: Seed `/etc/group` fixture for `useradd` test case `48_useradd-G_name_duplicate`; specifically provides existing supplementary-group memberships and a preexisting `foo` group to exercise duplicate `-G` name handling.
- Important symbols/configuration:
- `foo:x:1000:` defines group `foo` with GID 1000.
- Several groups include member `foo` (`bin`, `adm`, `man`, `cdrom`), creating a realistic non-empty membership baseline.
- Standard system groups (`root`, `daemon`, `users`, `nogroup`, etc.) provide normal lookup context.
- Dependencies: Must stay consistent with matching `gshadow` group names and with `passwd` user names (`foo` exists there).
- Integration role: Read by `useradd`/NSS group-resolution logic during test execution; used to validate behavior when group names passed to `-G` repeat or collide.
- Risks:
- If `group` and `gshadow` diverge, failures may be unrelated to duplicate-name logic.
- Changing `foo` group name/GID can invalidate expected assertions for this specific test.
- Study notes: This fixture is data-driven; correctness is mainly structural (format + cross-file consistency), not algorithmic.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/data/gshadow`

- Purpose: Seed `/etc/gshadow` companion fixture for the same duplicate-`-G` test, mirroring groups in `group`.
- Important symbols/configuration:
- Entries are `group:password:admins:members`.
- `foo:!::` marks `foo` group as locked password state.
- Membership mirrors selected `group` memberships (`bin`, `adm`, `man`, `cdrom` include `foo`).
- `crontab:x::` and `Debian-exim:x::` use `x` placeholder style, differing from many `*` entries.
- Dependencies: Must align 1:1 by group name with `group`; consumed by shadow-utils group update paths.
- Integration role: Ensures group-shadow metadata exists so `useradd` group operations occur in a realistic shadow-enabled environment.
- Risks:
- Missing or mismatched group keys versus `group` can cause parser/update errors unrelated to target duplicate-name behavior.
- Password-field semantics (`*`, `!`, `x`) can influence tooling edge behavior if parser assumptions are strict.
- Study notes: For this test, the key signal is consistency and presence of `foo`, not privileged admin/member lists (mostly empty).

### FILE: `sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/data/passwd`

- Purpose: Seed `/etc/passwd` fixture with baseline users, including existing user `foo`.
- Important symbols/configuration:
- `foo:x:1000:1000::/tmp/foo:/bin/foobar` defines user `foo` with UID/GID 1000 and nonstandard shell path.
- Typical system accounts (`root`, `daemon`, `www-data`, `nobody`, etc.) provide realistic namespace.
- Primary GID for `foo` matches `group` entry `foo:x:1000:`.
- Dependencies: Coupled with `shadow` for password-aging fields and with `group`/`gshadow` for UID/GID-name resolution.
- Integration role: Lets `useradd` run against an already-populated account database, important for conflict/duplicate path validation.
- Risks:
- Nonexistent shell (`/bin/foobar`) may trip unrelated validation in stricter environments if test unexpectedly executes login-shell checks.
- UID/GID collisions are intentional here; changing them may alter conflict paths.
- Study notes: Existing `foo` user likely helps verify duplicate supplementary group names independently from user-creation uniqueness mechanics.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/data/shadow`

- Purpose: Seed `/etc/shadow` fixture paired with `passwd`, including deterministic state for `foo`.
- Important symbols/configuration:
- `foo:!:@TODAY@:0:99999:7:12:13849:` includes template token `@TODAY@` for substitution at test runtime.
- `!` indicates locked password for `foo` and `Debian-exim`.
- Standard aging defaults appear across accounts (`0:99999:7`).
- Dependencies: Username keys must match `passwd`; `@TODAY@` implies test harness pre-processing before execution.
- Integration role: Enables user/account management code paths that require shadow file updates while running duplicate `-G` scenario.
- Risks:
- If `@TODAY@` substitution is skipped, parser may fail or assertions may miscompare dates.
- Drift between `passwd` and `shadow` usernames causes hard failures masking the intended duplicate-group-name test.
- Study notes: This file is less about duplicate-group logic directly, more about ensuring the account DB layer is writable/valid during the test.

