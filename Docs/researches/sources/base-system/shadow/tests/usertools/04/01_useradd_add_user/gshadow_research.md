# Research: sources/base-system/shadow/tests/usertools/04/01_useradd_add_user/gshadow

Source group: `group-007323-4396c4b92df2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `group` (`.../01_useradd_add_user/group`)

**Purpose**
- Baseline `/etc/group` fixture for a `useradd` test case, including pre-existing system groups and one existing regular user group (`test1:x:1000:`).

**Important symbols/configuration**
- Format: `group_name:password_placeholder:GID:members`.
- `test1` group at GID `1000` aligns with `test1` user primary group behavior.
- `nogroup` uses GID `65534` (typical nobody/nogroup convention).

**Dependencies**
- Must stay consistent with `gshadow` entries by group name.
- GID references should match primary GIDs used in `passwd`.

**Integration role**
- Serves as input state for `useradd` add-user test assertions (e.g., whether group creation/reuse occurred as expected).

**Risks**
- Any mismatch with `gshadow` or `passwd` can produce false test failures unrelated to `useradd` logic.
- Hardcoded distro-like group set may be brittle if test assumptions change.

**Study notes**
- Presence of many Debian-style system groups suggests fixture models a Debian-like baseline rather than minimal synthetic data.

---

### `gshadow` (`.../01_useradd_add_user/gshadow`)

**Purpose**
- Secure group database fixture corresponding to `group`, used to validate `useradd` interactions with shadowed group metadata.

**Important symbols/configuration**
- Format: `group_name:encrypted_password:admins:members`.
- Most entries use `*` (locked/no usable group password).
- `test1:!::` indicates locked group password for `test1`.
- `crontab` and `Debian-exim` use `x` placeholder, mirroring mixed real-world conventions.

**Dependencies**
- One-to-one name alignment with `group` is required.
- Group membership/admin fields should reflect any group membership mutations done by tools under test.

**Integration role**
- Complements `group` fixture so toolchain handling of both files can be tested atomically.

**Risks**
- Divergence from `group` (missing/extra groups) can break parser/update paths.
- Mixed `*`/`x` semantics may hide assumptions in parsing logic.

**Study notes**
- Good fixture for testing that `useradd` doesn’t inadvertently alter unrelated secure group fields.

---

### `passwd` (`.../01_useradd_add_user/passwd`)

**Purpose**
- `/etc/passwd` fixture defining existing accounts before/after add-user operations, including target-like user `test1`.

**Important symbols/configuration**
- Format: `name:passwd_placeholder:UID:GID:GECOS:home:shell`.
- `test1:x:1000:1000::/tmp/test1:/bin/foobar`:
  - Nonstandard shell (`/bin/foobar`) is likely intentional to test preservation/setting behavior.
  - Home under `/tmp/test1`.
- Includes typical system accounts plus `Debian-exim` with `/bin/false`.

**Dependencies**
- `test1` UID/GID must align with `group` and `shadow` (`test1` entries).
- Name set should align with `shadow`.

**Integration role**
- Primary identity database for asserting account creation attributes (UID/GID/home/shell defaults or overrides).

**Risks**
- If shell/home expectations in test logic differ, this fixture can cause confusing failures.
- Inconsistent UID/GID cross-file mapping can invalidate test conclusions.

**Study notes**
- Fixture appears to represent resulting state where `test1` already exists; likely used as expected-output snapshot or post-step input in scripted test phases.

---

### `shadow` (`.../01_useradd_add_user/shadow`)

**Purpose**
- `/etc/shadow` fixture for password aging/lock state verification during `useradd` add-user testing.

**Important symbols/configuration**
- Format: `name:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
- Most system users have `*` (no login password), `Debian-exim` and `test1` use `!` (locked).
- `test1:!:@TODAY@:0:99999:7:12:13849:`:
  - `@TODAY@` token indicates templated substitution at test runtime for deterministic date checks.
  - Non-empty inactive/expire fields (`12`, `13849`) are explicitly test-relevant.

**Dependencies**
- Account names must match `passwd`.
- Date token substitution mechanism depends on test harness preprocessing.

**Integration role**
- Validates `useradd` shadow entry creation semantics: lock status, aging defaults, and date handling.

**Risks**
- If `@TODAY@` is not replaced, parser/comparison failures are likely.
- Date-sensitive assertions can be fragile across timezone/day-boundary behavior in CI.

**Study notes**
- This is the strongest signal that the test checks temporal correctness, not just user presence.

