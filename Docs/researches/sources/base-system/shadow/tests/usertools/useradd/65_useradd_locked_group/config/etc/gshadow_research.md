# Research: sources/base-system/shadow/tests/usertools/useradd/65_useradd_locked_group/config/etc/gshadow

Source group: `group-007954-b761da44e445`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/65_useradd_locked_group/config/etc/group`
- **Purpose:** Seed `/etc/group` fixture for a `useradd` test case (`65_useradd_locked_group`), defining baseline group namespace and GIDs.
- **Important symbols/config:** Standard `name:x:GID:members` format; mostly empty member lists, with a few explicit members (e.g., `sys`/`adm`/`lp` include `root`). Includes `crontab` (GID 101) and `Debian-exim` (GID 102).
- **Dependencies:** Paired with `/etc/gshadow` for secure group metadata; cross-referenced by `/etc/passwd` primary GIDs.
- **Integration role:** `useradd` and related shadow tools read/modify this file when assigning primary/supplementary groups and validating group existence.
- **Risks/edge signals:** Any mismatch with `/etc/gshadow` (missing or reordered entries) can break tooling expectations. Sparse memberships mean tests likely target creation/locking behavior rather than membership merging.
- **Study notes:** This looks like a Debian-like baseline fixture with deterministic IDs, useful for asserting exact file diffs after `useradd` runs.

### `sources/base-system/shadow/tests/usertools/useradd/65_useradd_locked_group/config/etc/gshadow`
- **Purpose:** Secure-group fixture aligned to `/etc/group`, controlling group passwords/admin/member metadata for the same test.
- **Important symbols/config:** `name:passwd:admins:members` format. Most groups use `*` in password field; `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must stay entry-synchronized with `/etc/group` (same group set/order expected by many tools).
- **Integration role:** `useradd`/`gpasswd` logic may consult or update this file when creating groups or managing membership in shadow-group mode.
- **Risks/edge signals:** Mixed password markers (`*` vs `x`) are a key test-relevant condition; interpretation differences across tools can expose regressions. Desync with `/etc/group` is a classic failure mode.
- **Study notes:** In this fixture, admin/member fields are empty across the board, isolating password/lock semantics from admin delegation behavior.

### `sources/base-system/shadow/tests/usertools/useradd/65_useradd_locked_group/config/etc/passwd`
- **Purpose:** Account database fixture used by the test to provide stable user/GID context before invoking `useradd`.
- **Important symbols/config:** Standard `name:x:UID:GID:gecos:home:shell`; includes system/service users (`daemon`, `www-data`, `Debian-exim`, etc.) and `nobody`.
- **Dependencies:** Primary GIDs map into `/etc/group`; password placeholders map to `/etc/shadow`.
- **Integration role:** `useradd` must avoid UID/GID collisions, apply defaults correctly, and potentially allocate new IDs relative to this baseline.
- **Risks/edge signals:** Service accounts with non-login shells (`/bin/false`) and unusual homes (`/nonexistent`) are realistic but can expose assumptions in account creation logic.
- **Study notes:** No regular human user accounts besides `root`; this keeps tests focused on system-account coexistence and deterministic ID allocation behavior.

### `sources/base-system/shadow/tests/usertools/useradd/65_useradd_locked_group/config/etc/shadow`
- **Purpose:** Secure password-aging fixture paired with `/etc/passwd` for pre-test authentication/account-state baseline.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`. Most service users use `*` (non-login); `Debian-exim` uses `!`; `root` has an actual hash.
- **Dependencies:** One-to-one account alignment with `/etc/passwd` is required for shadow-aware tools.
- **Integration role:** `useradd` writes new shadow entries and must preserve existing aging/lock semantics.
- **Risks/edge signals:** Different lock markers (`*` vs `!`) can be semantically distinct in tooling paths; regressions may appear if code treats them interchangeably.
- **Study notes:** Aging values are mostly uniform (`0:99999:7` pattern), reducing noise so tests can isolate group-lock behavior rather than password-aging policy.

