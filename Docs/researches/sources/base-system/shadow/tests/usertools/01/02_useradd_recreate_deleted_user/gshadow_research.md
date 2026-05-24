# Research: sources/base-system/shadow/tests/usertools/01/02_useradd_recreate_deleted_user/gshadow

Source group: `group-007274-19314cd50b61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `group` (sources/base-system/shadow/tests/usertools/01/02_useradd_recreate_deleted_user/group)

- **Purpose**: Fixture for `/etc/group` state used by a `useradd` regression test (`recreate_deleted_user`).
- **Important symbols/config**:
  - `test2:x:1000:` defines primary group `test2` with GID `1000`.
  - Standard system groups are present (`root`, `daemon`, `users`, `nogroup`, etc.) to simulate a realistic baseline.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and `gshadow` group names.
  - Parsed by shadow utilities (`useradd`, `group*` tooling) during test setup/verification.
- **Integration role**:
  - Provides group namespace collision/availability context when recreating user `test2`.
- **Risks**:
  - Any mismatch with `gshadow` or `passwd` (missing group, wrong GID) can cause false failures unrelated to target behavior.
- **Study notes**:
  - `x` indicates password entry delegated to `gshadow`.
  - No supplementary members listed for `test2`, implying clean baseline.

---

### `gshadow` (sources/base-system/shadow/tests/usertools/01/02_useradd_recreate_deleted_user/gshadow)

- **Purpose**: Companion fixture for `/etc/gshadow`, mirroring the `group` file for secure group password/admin metadata.
- **Important symbols/config**:
  - `test2:!::` indicates locked/no valid group password for `test2`.
  - Most system groups use `*` (no group password login path).
- **Dependencies**:
  - Group names must match `group` exactly.
  - Shadow tools may validate consistency between `group` and `gshadow`.
- **Integration role**:
  - Ensures test environment reflects full group database state, not just `group`.
- **Risks**:
  - Desync from `group` can trigger integrity errors and obscure user recreation logic.
- **Study notes**:
  - Presence of entries like `crontab:x::` and `Debian-exim:x::` reflects mixed fixture styles (`*`, `x`, `!`) that test parser robustness.

---

### `passwd` (sources/base-system/shadow/tests/usertools/01/02_useradd_recreate_deleted_user/passwd)

- **Purpose**: Fixture for `/etc/passwd` before/after deletion-recreation flow.
- **Important symbols/config**:
  - `test2:x:1000:1000::/home/test2:/bin/sh` is the focal account.
  - UID/GID `1000` ties to `group`/`gshadow` `test2`.
  - Uses realistic system accounts and shells (`/bin/sh`, `/bin/false` for service user).
- **Dependencies**:
  - Must stay consistent with `group` GIDs and `shadow` usernames.
  - Consumed by `useradd` and related NSS/file-backend logic in test harness.
- **Integration role**:
  - Defines visible account identity and home/shell defaults against which recreation behavior is checked.
- **Risks**:
  - UID/GID collisions or stale `test2` entry can invalidate the “deleted then recreated” scenario.
- **Study notes**:
  - Empty GECOS for `test2` suggests test focuses on identity continuity, not profile metadata.

---

### `shadow` (sources/base-system/shadow/tests/usertools/01/02_useradd_recreate_deleted_user/shadow)

- **Purpose**: Secure password-aging fixture (`/etc/shadow`) paired with `passwd`.
- **Important symbols/config**:
  - `test2:!:@TODAY@:0:99999:7:::`:
    - `!` = locked password field.
    - `@TODAY@` = templated date placeholder substituted by test harness/runtime.
    - Standard aging policy (`min=0`, `max=99999`, `warn=7`).
- **Dependencies**:
  - Username set must match `passwd`.
  - Placeholder expansion mechanism must run before tool comparison/assertion.
- **Integration role**:
  - Captures expected password lock/aging semantics when recreating a deleted user.
- **Risks**:
  - If `@TODAY@` is not replaced, test may fail nondeterministically or with parser/compare errors.
  - Inconsistent lock markers (`*` vs `!`) across accounts may affect strict assertions.
- **Study notes**:
  - Root has an actual hash; most service accounts are locked (`*`/`!`), modeling realistic hardened defaults.

