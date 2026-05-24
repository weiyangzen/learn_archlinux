# Research: sources/base-system/shadow/tests/crypt/login.defs_DES/10_chgpasswd--crypt-method-NONE/gshadow

Source group: `group-005138-81a4a279fcd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/10_chgpasswd--crypt-method-NONE/group`
- **Purpose**: Baseline `/etc/group` fixture for a `shadow` crypt-related test case.
- **Important symbols/config**: Standard `name:x:GID:members` entries; broad system group set (`root`, `daemon`, `shadow`, `users`, `nogroup`, `Debian-exim`).
- **Dependencies**: Must align with `passwd` (primary GIDs) and `gshadow` (same group names).
- **Integration role**: Input state consumed by test harness before running `chgpasswd` scenario.
- **Risks**: Group list drift vs `gshadow` can cause parser/update failures; unexpected members field changes could alter test expectations.
- **Study notes**: Verify entry order and exact GIDs are preserved; many tests compare files textually, not just semantically.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/10_chgpasswd--crypt-method-NONE/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture for group security metadata.
- **Important symbols/config**: Mostly `*` (locked/no usable group password). Notable exceptions: `nogroup:test::`, `crontab:x::`, `Debian-exim:x::`.
- **Dependencies**: Must mirror names from `group`; interpreted by shadow tools handling group auth/admin/member fields.
- **Integration role**: Validates that `chgpasswd`-related operations do not corrupt unrelated group-shadow data.
- **Risks**: Non-`*` entries (`test`, `x`) are edge-case values and may trigger behavior differences across parsers/strictness modes.
- **Study notes**: Track whether test expects these values to remain byte-for-byte unchanged after command execution.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/10_chgpasswd--crypt-method-NONE/passwd`
- **Purpose**: `/etc/passwd` account map fixture used with the same test scenario.
- **Important symbols/config**: Uses `x` in password field (shadowed passwords); includes service/system users plus `Debian-exim` with `/bin/false`.
- **Dependencies**: Primary GIDs must exist in `group`; usernames must match `shadow` for shadow-enabled accounts.
- **Integration role**: Provides identity and shell/home metadata while password material lives in `shadow`.
- **Risks**: Username/GID mismatches with `shadow` or `group` can break test setup before crypt behavior is exercised.
- **Study notes**: Focus on consistency checks (`user -> uid/gid -> group`), not password hashes here.

### `sources/base-system/shadow/tests/crypt/login.defs_DES/10_chgpasswd--crypt-method-NONE/shadow`
- **Purpose**: `/etc/shadow` fixture containing actual password hash states and aging fields.
- **Important symbols/config**: `root` has `$1$...` hash (MD5-crypt format); most others `*` (locked), `Debian-exim:!` (disabled); aging fields like `12977/12991`, `0:99999:7`.
- **Dependencies**: Coupled to `passwd` usernames; processed by `chgpasswd` and libcrypt behavior under test.
- **Integration role**: Core artifact for validating how password updates behave under `--crypt-method NONE` in the `login.defs_DES` test context.
- **Risks**: Hash prefix/aging-field mutation can indicate unintended re-hashing or policy side effects; small format changes may fail golden-file assertions.
- **Study notes**: When debugging, compare before/after per-field, especially hash prefix and lock markers (`*`/`!`), not just whether login works.

