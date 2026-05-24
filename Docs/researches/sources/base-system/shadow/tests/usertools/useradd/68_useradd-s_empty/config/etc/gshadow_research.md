# Research: sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/config/etc/gshadow

Source group: `group-007966-a8c978615760`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/config/etc/group`

**Purpose**
Baseline `/etc/group` fixture for the `useradd` test case `68_useradd-s_empty`, providing a pre-existing group database before the test mutates state.

**Important symbols/config**
- Format: `group_name:password_placeholder:GID:members`.
- Most entries use `x` in password field (shadowed group passwords).
- Includes standard system/admin groups (`root`, `daemon`, `sudo`, `users`, `nogroup`).
- Key IDs: `root` GID `0`, `users` GID `100`, `nogroup` GID `65534`.
- Empty member lists across all groups (final field empty), useful for deterministic diffs after `useradd`.

**Dependencies**
- Must align with `/etc/gshadow` group names.
- Primary-group references in `/etc/passwd` should resolve to GIDs present here.

**Integration role**
Acts as authoritative group ID/name map used by `useradd` when deciding default primary/supplementary group behavior in the test environment.

**Risks**
- Distro-specific group set (Debian-like) may couple test behavior to this fixture.
- Hard-coded GIDs can cause fragile assertions if test logic assumes different defaults.

**Study notes**
- Track cross-file invariant: every group here should exist in `gshadow`.
- Watch especially `users`, `nogroup`, and service groups like `Debian-exim` for policy-sensitive behavior.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/config/etc/gshadow`

**Purpose**
Companion secure group database fixture for the same test, mirroring `/etc/group` structure with shadowed group credentials/admin/member fields.

**Important symbols/config**
- Format: `group_name:password:admins:members`.
- Most groups use `*` (group password disabled/locked).
- `crontab` and `Debian-exim` use `x` instead of `*`, indicating password data expected elsewhere or placeholder policy variance.
- Admin/member fields are empty for all groups.

**Dependencies**
- Must remain name-synchronized with `/etc/group`.
- Used by shadow utilities when group password/admin semantics are evaluated.

**Integration role**
Ensures `useradd` test runs with both public and shadow group files present, matching realistic NSS/shadow tool expectations.

**Risks**
- Mismatch between `group` and `gshadow` entries can trigger failures unrelated to `-s` behavior.
- Mixed `*`/`x` policy may be intentional; changing it can alter parser or validation paths.

**Study notes**
- Validate one-to-one group name parity with `/etc/group`.
- Treat `*` vs `x` differences as test-significant unless proven otherwise.

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/config/etc/passwd`

**Purpose**
Baseline `/etc/passwd` fixture with existing system/service accounts prior to `useradd` operations in this test.

**Important symbols/config**
- Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
- Uses `x` for shadowed passwords.
- Includes typical system accounts (`root`, `daemon`, `www-data`, `nobody`, `Debian-exim`).
- Notable values:
  - `root` UID/GID `0`.
  - `nobody` UID/GID `65534`.
  - Service shells mostly `/bin/sh`; `Debian-exim` uses `/bin/false`.
- Provides current shell defaults that test logic may compare against when `useradd -s ''` (empty shell) is exercised.

**Dependencies**
- `GID` values must exist in `/etc/group`.
- Usernames must have corresponding entries in `/etc/shadow`.

**Integration role**
Primary account catalog used by `useradd` for collision checks, UID/GID allocation boundaries, and default-field handling.

**Risks**
- If test assertions assume exact UID/GID next-allocation behavior, fixture changes can break determinism.
- Presence of specific service users may influence “next free UID” logic depending on test config.

**Study notes**
- Verify user-to-shadow parity and UID/GID consistency before diagnosing `useradd` failures.
- For `-s_empty`, compare resulting new-user shell against this fixture plus `login.defs`/defaults from test harness (not provided here).

---

## FILE: `sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/config/etc/shadow`

**Purpose**
Secure password-aging fixture corresponding to `/etc/passwd`, establishing authentication and aging state for pre-existing users.

**Important symbols/config**
- Format: `user:password_hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has a real hash (`$1$...`, MD5-crypt style).
- Most system accounts use `*` (non-login/locked password).
- `Debian-exim` uses `!` (locked account marker).
- Aging fields mostly `min=0`, `max=99999`, `warn=7`; `lastchg` fixed historical day counts.

**Dependencies**
- Username set should match `/etc/passwd`.
- Password placeholders in `/etc/passwd` rely on this file for actual auth state.

**Integration role**
Completes the account database quartet so `useradd` tests run in realistic shadow-enabled mode rather than passwd-only mode.

**Risks**
- Legacy hash algorithm for `root` may trip strict policy checks in some environments.
- Date/aging constants are static; any logic sensitive to current day can behave differently over time if not mocked.

**Study notes**
- Confirm passwd/shadow one-to-one user mapping first when debugging.
- `*` vs `!` semantics matter: both disable logins but may take different code paths in tooling.

