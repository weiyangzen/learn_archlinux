# Research: sources/base-system/shadow/tests/grouptools/gpasswd/61_gpasswd_usage/config/etc/gshadow

Source group: `group-005978-a2d7997a0c33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/61_gpasswd_usage/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for `gpasswd` usage testing; defines baseline group database content and IDs.
- **Important symbols/config**:
  - Standard group line format: `name:passwd-placeholder:gid:members`.
  - Mostly `x` in password field (shadowed group passwords in `/etc/gshadow`).
  - Broad set of system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, `crontab`, `Debian-exim`) with fixed GIDs.
  - Member lists are empty for all entries in this fixture.
- **Dependencies**:
  - Must align with `/etc/gshadow` group names and ordering expectations used by tests.
  - GIDs should remain coherent with `/etc/passwd` primary group IDs where applicable.
- **Integration role**: Input state for grouptools tests that exercise `gpasswd` argument/usage behavior without requiring complex membership state.
- **Risks**:
  - Editing/removing groups can break assumptions in test scripts that expect Debian-like defaults.
  - Divergence from `gshadow` (missing group or mismatch) can cause parser or update-path failures unrelated to the target behavior.
- **Study notes**:
  - Good fixture for testing parser/tool behavior on “normal” system group catalogs.
  - Empty member fields keep focus on command usage, not membership mutation edge-cases.

## `sources/base-system/shadow/tests/grouptools/gpasswd/61_gpasswd_usage/config/etc/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for secure group metadata used by `gpasswd`.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most groups use `*` (no valid group password / locked).
  - `crontab` and `Debian-exim` use `x` in password field (not `*`), intentionally differing from others.
  - Admin/member fields are empty throughout.
- **Dependencies**:
  - One-to-one group-name correspondence with `/etc/group` is required.
  - `gpasswd` reads/writes both group databases; consistency is critical for test determinism.
- **Integration role**: Validates behavior when group passwords/admins are mostly unset, with a couple non-default markers present.
- **Risks**:
  - Inconsistent lock markers (`*` vs `x`) may affect test expectations if scripts assume uniform values.
  - Any group name mismatch vs `/etc/group` can trigger integrity errors before usage logic is reached.
- **Study notes**:
  - This file is key for testing shadow-group handling paths, not just plain group parsing.
  - The mixed password markers are likely deliberate coverage for parsing/printing differences.

## `sources/base-system/shadow/tests/grouptools/gpasswd/61_gpasswd_usage/config/etc/passwd`

- **Purpose**: Minimal `/etc/passwd` fixture providing user accounts and primary group mappings.
- **Important symbols/config**:
  - Format: `user:x:uid:gid:gecos:home:shell`.
  - Contains core system users plus `nobody` and `Debian-exim`.
  - Password field is `x` (actual auth data in `/etc/shadow`).
  - Non-login shells used for service users (`/bin/false` for `Debian-exim`).
- **Dependencies**:
  - UID/GID coherence with `/etc/group` is expected (e.g., `www-data` gid 33, `games` gid 60).
  - Username set must align with `/etc/shadow`.
- **Integration role**: Supplies identity context so account/group tools run against realistic NSS-style local files.
- **Risks**:
  - UID/GID drift across fixtures can produce failures unrelated to `gpasswd` usage behavior.
  - Missing shadow counterpart lines can cause auth/account validation failures in some code paths.
- **Study notes**:
  - This is intentionally compact but representative of Debian-like system accounts.
  - Useful baseline for tests that should avoid user-creation side effects.

## `sources/base-system/shadow/tests/grouptools/gpasswd/61_gpasswd_usage/config/etc/shadow`

- **Purpose**: `/etc/shadow` fixture containing password-aging/auth status for users in the passwd fixture.
- **Important symbols/config**:
  - Format: `user:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a fixed MD5-crypt hash (`$1$...`) and aging values.
  - Most service accounts use `*` (locked/no login).
  - `Debian-exim` uses `!` (explicitly locked).
- **Dependencies**:
  - Username one-to-one alignment with `/etc/passwd`.
  - Tooling under test may parse lock states (`*`, `!`) and aging fields even if auth is not central to the test.
- **Integration role**: Ensures account database is complete enough for shadow-utils behavior in a controlled test root.
- **Risks**:
  - Real-looking hash in fixtures can be mistaken for sensitive data if copied outside test context.
  - Lock-marker semantics differ (`*` vs `!`), which can alter behavior if tests assume one convention.
- **Study notes**:
  - Fixed timestamps/aging values support deterministic behavior.
  - Presence of multiple lock styles is useful for broader parser/state coverage.

