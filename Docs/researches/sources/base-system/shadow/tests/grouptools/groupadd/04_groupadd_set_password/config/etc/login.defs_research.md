# Research: sources/base-system/shadow/tests/grouptools/groupadd/04_groupadd_set_password/config/etc/login.defs

Source group: `group-006024-9f70fa6d2c3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupadd/04_groupadd_set_password/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `groupadd` “set password” test case.
- **Important symbols/configuration:** Standard Debian-like system groups; `GID` coverage includes low system IDs and regular IDs (`users:100`, `nogroup:65534`, `crontab:101`, `Debian-exim:102`).
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group-name list.
- **Integration role:** Input state consumed by shadow test harness before executing `groupadd` logic; used to verify group database mutation behavior.
- **Risks:** Any mismatch with `gshadow` or `passwd` can cause test failures unrelated to `groupadd` password-setting logic.
- **Study notes:** `x` in password field indicates shadowed group passwords (actual group secret should live in `gshadow`).

### `sources/base-system/shadow/tests/grouptools/groupadd/04_groupadd_set_password/config/etc/gshadow`
- **Purpose:** Baseline `/etc/gshadow` companion fixture for secure group password/admin/member metadata.
- **Important symbols/configuration:** Most groups use `*` (typically locked/no group password); `crontab` and `Debian-exim` use `x`, indicating a distinct state worth testing.
- **Dependencies:** Name alignment with `/etc/group` is critical; parser behavior depends on canonical `group:passwd:admins:members` format.
- **Integration role:** Verifies how `groupadd`/group tools write or preserve gshadow password field semantics during password-related operations.
- **Risks:** Non-uniform password markers (`*` vs `x`) may intentionally probe edge behavior; accidental normalization could mask regressions.
- **Study notes:** Empty admin/member fields keep fixture focused on password-field handling.

### `sources/base-system/shadow/tests/grouptools/groupadd/04_groupadd_set_password/config/etc/login.defs`
- **Purpose:** Shadow suite config fixture controlling defaults used by account/group management tools.
- **Important symbols/configuration:** `GID_MIN 100`, `GID_MAX 60000` are directly relevant for `groupadd`; also includes auth/logging defaults and password-aging defaults.
- **Dependencies:** Read by shadow utilities at runtime; interacts with PAM-era behavior notes (many options marked obsolete/handled elsewhere).
- **Integration role:** Defines deterministic allocation/validation policy during test runs, especially automatic GID selection boundaries.
- **Risks:** If `GID_*` values drift, tests can fail due to different assigned IDs rather than password logic.
- **Study notes:** File is intentionally verbose/comment-heavy; only a subset is operational for modern PAM-backed flows.

### `sources/base-system/shadow/tests/grouptools/groupadd/04_groupadd_set_password/config/etc/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture providing user-to-primary-group mappings.
- **Important symbols/configuration:** System accounts map to expected GIDs; includes `root`, service users, `nobody`, and `Debian-exim`.
- **Dependencies:** Primary GIDs must exist in `/etc/group`; companion credential policy in `/etc/shadow`.
- **Integration role:** Ensures group-tool tests run against realistic account graph and detect unintended side effects on user/group relationships.
- **Risks:** Inconsistent UID/GID mapping vs `/etc/group` can produce false negatives in group tests.
- **Study notes:** Password field is `x` (shadowed), so auth secrets are delegated to `/etc/shadow`.

### `sources/base-system/shadow/tests/grouptools/groupadd/04_groupadd_set_password/config/etc/shadow`
- **Purpose:** Baseline `/etc/shadow` fixture with account password hashes/locks and aging metadata.
- **Important symbols/configuration:** `root` has a hash (`$1$...`, MD5-crypt style); most service users use `*` (locked/no login); `Debian-exim` uses `!` (locked).
- **Dependencies:** Username parity with `/etc/passwd`; aging fields align with defaults in `login.defs` (`max 99999`, `warn 7` pattern).
- **Integration role:** Stabilizes auth/account context while group password behavior is tested, preventing unrelated auth state noise.
- **Risks:** Legacy hash format in fixture may be intentional for portability; changing it can alter parser/compat behavior in tests.
- **Study notes:** Day-count fields are epoch-day integers; useful when checking whether tooling rewrites only targeted fields.

