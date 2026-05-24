# Research: sources/base-system/shadow/tests/failures/gpasswd/02_gpasswd_gshadow_open_failure/config/etc/login.defs

Source group: `group-005227-43578ee39e0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `config/etc/group`
- **Purpose**: Fixture `/etc/group` for the `gpasswd` failure test case; defines group namespace and GIDs.
- **Important symbols/config**: Standard `name:passwd:GID:members` format; `x` in password field means group secrets are expected in `/etc/gshadow`; includes many system groups plus test-relevant `foo:x:1000:`.
- **Dependencies**: Must stay name-synchronized with `/etc/gshadow`; indirectly tied to `/etc/passwd` via user/group IDs and membership semantics.
- **Integration role**: Provides the group record that `gpasswd` will read/update while exercising error handling around gshadow access.
- **Risks**: Mostly empty member lists reduce coverage of membership-update paths; any name/GID drift vs companion files can create unrelated failures.
- **Study notes**: Validate one-to-one group name mapping with `gshadow` before analyzing test failure mechanics.

### FILE: `config/etc/gshadow`
- **Purpose**: Fixture `/etc/gshadow` (secure group data) paired with `group` for `gpasswd` operations.
- **Important symbols/config**: `group:passwd:admins:members` format; most groups use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`; includes `foo:*::`.
- **Dependencies**: Must align exactly with `/etc/group` group names for parser/update logic.
- **Integration role**: Primary file `gpasswd` needs to open/write; central to this “gshadow open failure” scenario.
- **Risks**: Heterogeneous password markers (`*` vs `x`) may affect edge parsing behavior; any missing/extra group line can mask the intended failure mode.
- **Study notes**: The failure condition is not encoded in content alone; likely induced by harness-level file/path/permission setup.

### FILE: `config/etc/login.defs`
- **Purpose**: Baseline Shadow suite policy/config file included in fixture root.
- **Important symbols/config**: Standard Debian-like defaults (`MAIL_DIR`, `ENV_PATH`, `ENV_SUPATH`, `UID_MIN/MAX`, `GID_MIN/MAX`, `USERGROUPS_ENAB`, `PASS_*`).
- **Dependencies**: Parsed by various shadow utilities; may influence defaults/behavior even when not directly testing login policy.
- **Integration role**: Stabilizes environment so test behavior is deterministic and not host-dependent.
- **Risks**: Large legacy file includes many PAM-obsoleted comments/options; accidental edits could introduce unrelated behavior drift.
- **Study notes**: For this specific gshadow-open failure, this file is likely contextual support, not the direct trigger.

### FILE: `config/etc/passwd`
- **Purpose**: Fixture `/etc/passwd` user database for the test environment.
- **Important symbols/config**: Standard `name:x:UID:GID:gecos:home:shell`; mostly system users; no `foo` user entry.
- **Dependencies**: Must match `/etc/shadow` usernames; GID references should map to `/etc/group`.
- **Integration role**: Provides account context needed by shadow tools during test execution.
- **Risks**: Absence of non-system test users may limit coverage of user-owned group/admin scenarios; mismatch with `shadow` would cause setup noise.
- **Study notes**: Presence of `Debian-exim` user aligns with both group/gshadow fixtures for consistency checks.

### FILE: `config/etc/shadow`
- **Purpose**: Fixture `/etc/shadow` password-aging/auth metadata paired with `passwd`.
- **Important symbols/config**: Root has an MD5-hash-style entry; most system accounts are locked with `*`; `Debian-exim` uses `!`; standard aging fields populated.
- **Dependencies**: Username one-to-one with `/etc/passwd`; interpreted by shadow library/tooling during account lookups.
- **Integration role**: Completes account database realism so test runs in a coherent NSS/shadow context.
- **Risks**: Crypt format/aging values are legacy-like; if parser expectations change, failures could appear outside target scenario.
- **Study notes**: Not directly about group password updates, but essential for stable fixture completeness and avoiding unrelated auth parsing errors.

