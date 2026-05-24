# Research: sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/config/etc/gshadow

Source group: `group-007886-f13ef8a97a3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `useradd -G` duplicate-name test case.
- **Important symbols/config**: Standard `name:x:GID:members` format; broad set of system groups; notable high/edge IDs like `users:100`, `nogroup:65534`, plus `crontab:101` and `Debian-exim:102`.
- **Dependencies**: Consumed with `/etc/passwd` (primary GID mapping) and `/etc/gshadow` (group security metadata).
- **Integration role**: Provides canonical group namespace the test runs against; likely used to validate behavior when duplicate supplementary group names are passed to `-G`.
- **Risks**: Any mismatch with `/etc/gshadow` or missing expected group names can turn a duplicate-name test into a fixture-integrity failure instead of target behavior validation.
- **Study notes**: No duplicate group names exist in fixture itself; duplicates are likely introduced by test inputs (CLI args), not data file content.

### `sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture.
- **Important symbols/config**: `group:passwd:admins:members`; mostly `*` (locked/no group password), with `crontab` and `Debian-exim` using `x`; admin/member lists empty.
- **Dependencies**: Must stay name-aligned with `/etc/group`; used by shadow utilities when group metadata is read/updated.
- **Integration role**: Ensures test environment includes both public and shadowed group records, so `useradd`/related tooling paths are realistic.
- **Risks**: Divergence from `/etc/group` entries can trigger unrelated consistency errors.
- **Study notes**: Empty membership fields indicate supplementary memberships are expected to be written by test actions, not pre-seeded.

### `sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/config/etc/passwd`
- **Purpose**: Baseline account database fixture for the test root.
- **Important symbols/config**: Standard `user:x:UID:GID:gecos:home:shell`; system-heavy user set; `root` interactive shell, many service users with `/bin/sh`; `Debian-exim` uses `/bin/false`; `nobody` uses UID/GID `65534`.
- **Dependencies**: GIDs must resolve in `/etc/group`; password state delegated to `/etc/shadow`.
- **Integration role**: Establishes existing users so `useradd` can run in a controlled, deterministic namespace.
- **Risks**: If UID/GID assumptions differ from test expectations, failures may be misattributed to `-G` duplicate handling.
- **Study notes**: Fixture appears minimal/system-oriented, reducing noise from preexisting human users.

### `sources/base-system/shadow/tests/usertools/useradd/48_useradd-G_name_duplicate/config/etc/shadow`
- **Purpose**: Secure password-aging fixture paired with `/etc/passwd`.
- **Important symbols/config**: `root` has hashed password; most accounts use `*` (locked/non-login); `Debian-exim` uses `!`; common aging fields (`min=0`, `max=99999`, `warn=7`).
- **Dependencies**: Entry names must match `/etc/passwd`.
- **Integration role**: Completes account state realism for shadow-aware user tools during test execution.
- **Risks**: Name mismatch or malformed aging fields could fail account validation paths unrelated to duplicate group-name logic.
- **Study notes**: Authentication semantics are mostly irrelevant to `-G` parsing, but file presence/consistency is required for full toolchain behavior.

