# Research: sources/base-system/shadow/tests/usertools/02/config/etc/gshadow

Source group: `group-007309-af314e283222`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/02/config/etc/group`

**Purpose**
- Static `/etc/group` fixture for `shadow` usertools test scenario `02`.
- Defines deterministic group namespace and GID mapping used by tests.

**Important symbols / configuration**
- Canonical system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with expected low/system GIDs.
- Explicit test-facing principals:
  - `myuser:x:424242:` (high, non-system GID)
  - `Debian-exim:x:102:`
  - `crontab:x:101:`
- Empty member lists everywhere, so tests likely focus on existence/ID mapping rather than membership expansion.

**Dependencies**
- Must stay consistent with:
  - `/etc/passwd` primary GIDs (e.g., `myuser` -> `424242`, `Debian-exim` -> `102`)
  - `/etc/gshadow` group-name parity.

**Integration role**
- Input dataset for group lookup/edit operations (`getgr*`, `groupadd/groupmod/groupdel`, user-group linkage checks).

**Risks**
- Drift between this file and `passwd/gshadow` can cause false negatives unrelated to code under test.
- Nonexistent primary group for any passwd entry would break some libc/tool behavior.

**Study notes**
- Presence of both legacy Debian-style system groups and custom high-ID test user suggests coverage of system vs regular account boundaries.

---

### `sources/base-system/shadow/tests/usertools/02/config/etc/gshadow`

**Purpose**
- Shadow-group companion fixture to `/etc/group` for privileged group metadata tests.

**Important symbols / configuration**
- Format `group:passwd:admins:members`.
- Most entries use `*` (locked/no usable group password).
- `crontab`, `Debian-exim`, `myuser` use `x`, indicating password indirection/placeholder semantics.
- Admin/member fields are empty for all groups.

**Dependencies**
- 1:1 group-name alignment with `/etc/group` is required.
- Tools that update groups often require synchronized writes to both `group` and `gshadow`.

**Integration role**
- Validates behavior of shadow-aware group tools and consistency checks between public and shadow group DBs.

**Risks**
- Mismatch in entry count/order/names vs `/etc/group` can trigger parser or lock-step update failures.
- Mixed `*` vs `x` may be intentional edge coverage; changing it may alter test intent.

**Study notes**
- This fixture appears geared toward structural consistency testing, not admin/member authorization paths.

---

### `sources/base-system/shadow/tests/usertools/02/config/etc/passwd`

**Purpose**
- `/etc/passwd` fixture defining account identities, UIDs/GIDs, homes, and shells for test case `02`.

**Important symbols / configuration**
- Includes standard system accounts plus test accounts:
  - `myuser:x:424242:424242::/home:/bin/bash`
  - `testsuite::424243:424243::/home:/bin/bash` (empty password field in passwd)
- Service account constraints:
  - `Debian-exim` shell `/bin/false`.
- `nobody` at UID/GID `65534` for unprivileged edge behavior.

**Dependencies**
- Username overlap with `/etc/shadow` expected for password-managed accounts.
- Primary GIDs must exist in `/etc/group` (notably `myuser` does; `testsuite` group does not appear in provided `group` fixture).
- Shell paths and home dirs may be referenced by user management tools during validation.

**Integration role**
- Core identity source for usertool operations (lookup, creation/modification constraints, UID/GID boundary handling).

**Risks**
- `testsuite` missing from `/etc/shadow` and missing group `424243` in `/etc/group` can be either deliberate negative coverage or a fragile inconsistency.
- Empty passwd password field for `testsuite` may exercise non-shadow fallback paths unexpectedly.

**Study notes**
- High UIDs (`424242/424243`) suggest explicit non-system-user test coverage and collision avoidance.

---

### `sources/base-system/shadow/tests/usertools/02/config/etc/shadow`

**Purpose**
- `/etc/shadow` credential-aging fixture paired with passwd data for authentication/account-policy tests.

**Important symbols / configuration**
- Real hash examples for:
  - `root` and `myuser` (`$1$...` MD5-crypt style).
- Locked or non-login markers:
  - `*` for many system users.
  - `!` for `Debian-exim` (explicitly locked).
- Aging fields mostly uniform: `lastchg`, `min=0`, `max=99999`, `warn=7`.

**Dependencies**
- Username alignment with `/etc/passwd` for shadow-managed users.
- Hash/lock markers interpreted by PAM/login/usertools; tests depend on exact token semantics (`*` vs `!` vs hash).

**Integration role**
- Drives password-state and account-aging code paths in shadow utilities.

**Risks**
- Legacy MD5 hash format may behave differently if build/test environment enforces newer hash policies.
- Absent `testsuite` entry (present in passwd) can trigger edge behavior; likely intentional but should be confirmed when interpreting failures.

**Study notes**
- Fixture intentionally mixes active-hash, locked, and system-disabled accounts to cover multiple auth state transitions in one dataset.

