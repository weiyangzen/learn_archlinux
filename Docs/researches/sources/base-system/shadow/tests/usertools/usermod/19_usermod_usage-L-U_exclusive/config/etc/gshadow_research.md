# Research: sources/base-system/shadow/tests/usertools/usermod/19_usermod_usage-L-U_exclusive/config/etc/gshadow

Source group: `group-008087-a9840fe2b036`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
- Static group database fixture for `usermod` test `19_usermod_usage-L-U_exclusive`, likely used to provide a realistic `/etc/group` during CLI/usage validation.

**Important symbols/config**
- Standard `group` format: `name:passwd:GID:members`.
- Broad Debian-like baseline system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.).
- Includes `crontab` (GID 101) and `Debian-exim` (GID 102), matching service-style accounts in companion files.
- No explicit user member lists (all member fields empty).

**Dependencies**
- Parsed with `/etc/gshadow` for group-security metadata consistency.
- Coupled to `/etc/passwd` via primary GIDs.

**Integration role**
- Provides deterministic group namespace so `usermod` option-parsing/validation paths are tested without host contamination.

**Risks**
- If any test expects supplementary memberships, this fixture won’t cover that path.
- Group/GID drift against other fixture files can cause false negatives.

**Study notes**
- Verify one-to-one group-name/GID alignment with `passwd` primary groups used by service users and `foo`.

---

## `config/etc/gshadow`
**Purpose**
- Companion secure group database fixture for the same `usermod` test scenario.

**Important symbols/config**
- `gshadow` format: `name:passwd:admins:members`.
- Most entries use `*` (locked/no direct group password).
- `crontab` and `Debian-exim` use `x`, indicating a distinct placeholder state vs `*`.
- Admin/member fields are empty for all groups.

**Dependencies**
- Must stay aligned with `/etc/group` entry names and ordering expectations in shadow tools.

**Integration role**
- Ensures `usermod` runs in an environment with both group databases present, matching typical shadow-enabled systems.

**Risks**
- Mixed `*` vs `x` password markers may trigger edge behavior if tests assume one convention.
- Missing/extra group names relative to `group` can break parser consistency checks.

**Study notes**
- Compare any harness assertions around gshadow password token handling (`*` vs `x`).

---

## `config/etc/passwd`
**Purpose**
- User account fixture for testing `usermod` behavior in a controlled account set.

**Important symbols/config**
- Standard `passwd` format: `name:passwd:UID:GID:GECOS:home:shell`.
- Contains system/service users plus `foo:x:1000:1000::/nonexistent:/bin/sh` as a regular test user.
- `nobody`/`nogroup` and `Debian-exim` service account present.
- Login shells mostly `/bin/sh`; `Debian-exim` uses `/bin/false`.

**Dependencies**
- Primary GIDs should resolve in `/etc/group`.
- Password state for users is expected in `/etc/shadow`.

**Integration role**
- Defines target identities for `usermod` argument handling and user lookup under test.

**Risks**
- `foo` exists in `passwd` but has no visible entry in provided `shadow`; operations requiring shadow update/check may fail differently than expected.
- `/nonexistent` homes can affect tests if any path checks are triggered unintentionally.

**Study notes**
- For this specific test name (`-L`/`-U` exclusivity), focus on whether account existence is prerequisite or usage error is validated before account mutation logic.

---

## `config/etc/shadow`
**Purpose**
- Secure password-aging fixture paired with `passwd` for `usermod` test execution.

**Important symbols/config**
- Standard `shadow` format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- System accounts mostly `*` (disabled), `Debian-exim` uses `!` (locked), root has an MD5-style hash (`$1$...`).
- Aging values are populated and uniform for most service users.

**Dependencies**
- Must correspond to usernames in `/etc/passwd`.
- Consumed by `usermod -L/-U` lock/unlock code paths if reached.

**Integration role**
- Enables lock/unlock semantics and password-state transitions in a shadow-enabled test environment.

**Risks**
- No `foo` shadow entry despite `foo` in `passwd`; can alter expected path if test crosses from usage validation into account update logic.
- Legacy MD5 hash for root is weak cryptographically (acceptable in test data, unsafe in real systems).

**Study notes**
- Check whether this test intentionally avoids user-state mutation (usage-only), which would explain incomplete passwd/shadow parity.

