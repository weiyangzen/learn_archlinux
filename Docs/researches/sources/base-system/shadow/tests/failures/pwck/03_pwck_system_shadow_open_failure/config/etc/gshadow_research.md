# Research: sources/base-system/shadow/tests/failures/pwck/03_pwck_system_shadow_open_failure/config/etc/gshadow

Source group: `group-005415-6a8af43c55d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/pwck/03_pwck_system_shadow_open_failure/config/etc/group`

- **Purpose**: Group database fixture for a `pwck` failure-path test (`system_shadow_open_failure`), representing system `/etc/group` content.
- **Important symbols/config**: Standard `name:passwd:GID:members` format; mostly `x` placeholders; includes core system groups (`root`, `daemon`, `shadow`, `nogroup`) plus service/user groups (`www-data`, `Debian-exim`, `foo`).
- **Dependencies**: Cross-validated against `passwd` (primary GIDs), `gshadow` (group security metadata), and `pwck`/NSS parsing behavior.
- **Integration role**: Provides group-side truth when `pwck` checks account consistency under a scenario where shadow handling is expected to fail.
- **Risks/edge signals**: Contains groups without matching passwd users (`foo`, many system groups), which is normal in many distros but can produce warnings depending on checker strictness/options.
- **Study notes**: `foo:x:1000:` appears only in group/gshadow, not passwd/shadow; useful to observe whether test expects this to be ignored vs reported.

### FILE: `sources/base-system/shadow/tests/failures/pwck/03_pwck_system_shadow_open_failure/config/etc/gshadow`

- **Purpose**: Secure group database fixture paired with `/etc/group` for the same failure test.
- **Important symbols/config**: `group:password:admins:members`; mostly locked with `*`; notable `crontab:x::` and `Debian-exim:x::`; `foo:*::` present.
- **Dependencies**: Must stay name-aligned with `/etc/group`; parsed by shadow utilities when group shadow data is consulted.
- **Integration role**: Ensures group-shadow layer exists and is internally coherent while the test focuses on **user shadow open failure** behavior.
- **Risks/edge signals**: Mixed password markers (`*` and `x`) may intentionally emulate real-world variability; inconsistent semantics across tools could alter warning text.
- **Study notes**: Entry coverage appears 1:1 with `group` names in this fixture, so failures should likely come from user shadow path, not group-shadow mismatch.

### FILE: `sources/base-system/shadow/tests/failures/pwck/03_pwck_system_shadow_open_failure/config/etc/passwd`

- **Purpose**: Primary account database fixture for `pwck` in system mode.
- **Important symbols/config**: `user:x:UID:GID:GECOS:home:shell`; system accounts plus `Debian-exim`; no regular human user except service identities; `nobody` uses UID/GID 65534.
- **Dependencies**: Must correlate with `/etc/shadow` on username set; GIDs should map into `/etc/group`.
- **Integration role**: Defines baseline users that `pwck` validates when shadow access fails/changes behavior.
- **Risks/edge signals**: Several GIDs map to groups present, but not every group has a user; expected in system images. Absence of `foo` user despite `foo` group can influence diagnostics.
- **Study notes**: Shells vary (`/bin/sh`, `/bin/false`, `/bin/sync`) to emulate realistic service/system account patterns rather than login-capable users.

### FILE: `sources/base-system/shadow/tests/failures/pwck/03_pwck_system_shadow_open_failure/config/etc/shadow`

- **Purpose**: Shadow password fixture containing password hashes/aging metadata for passwd users.
- **Important symbols/config**: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has MD5-style hash (`$1$...`), most system users `*` (locked), `Debian-exim:!` (disabled).
- **Dependencies**: Username alignment with `/etc/passwd` is critical for `pwck`; shadow file accessibility is central to this test case’s failure mode.
- **Integration role**: Supplies the file that the test scenario likely makes unreadable/unopenable to trigger `pwck` error handling.
- **Risks/edge signals**: Aging fields are uniform (`0:99999:7`) for most users; if the test manipulates file permissions/open path, diagnostics may depend on parser reaching here at all.
- **Study notes**: User set appears aligned with passwd entries shown (`root` through `Debian-exim`), so semantic failure likely targets **I/O/open failure path**, not content mismatch.

