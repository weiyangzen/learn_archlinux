# Research: sources/base-system/shadow/tests/usertools/01/07_useradd_numerical_primary_group/gshadow

Source group: `group-007283-ace80ee90b38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `group` ( `.../07_useradd_numerical_primary_group/group` )
- **Purpose**: Group database fixture for a `useradd` test case focused on numerical primary group handling.
- **Important symbols/configuration**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - Includes many system groups with fixed GIDs (`root:0`, `daemon:1`, `users:100`, `nogroup:65534`, `Debian-exim:102`).
  - `crontab` and `Debian-exim` use `x` in password field, while most are `x` or empty member lists.
- **Dependencies**:
  - Must align with `gshadow` group names.
  - GIDs referenced by `passwd` users must exist here (e.g., `test1` in `passwd` has primary GID `1` => `daemon`).
- **Integration role**: Baseline identity/group namespace used by the test harness before/after running `useradd`.
- **Risks**:
  - If GID mappings drift from `passwd`, test assertions on primary-group assignment can fail for fixture reasons, not code behavior.
  - Reusing low system GIDs (like `1`) for test users can obscure intent if not documented.
- **Study notes**: This fixture appears designed to verify behavior when a user’s primary group is set numerically and resolves to an existing system group.

### `gshadow` ( `.../07_useradd_numerical_primary_group/gshadow` )
- **Purpose**: Secure group database counterpart to `group` for consistent NSS/shadow tooling behavior in tests.
- **Important symbols/configuration**:
  - `/etc/gshadow` format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/unset); `crontab` and `Debian-exim` use `x`.
  - Group name set mirrors `group` file.
- **Dependencies**:
  - Must stay synchronized with `group` names.
  - Consumed by shadow-utils group management paths during user/group operations.
- **Integration role**: Ensures test environment is complete for utilities that consult both `group` and `gshadow`.
- **Risks**:
  - Name mismatch with `group` may trigger tool errors or misleading failures unrelated to `useradd` logic.
- **Study notes**: No explicit admin/member assignments; this fixture is about existence/consistency, not delegated group administration.

### `passwd` ( `.../07_useradd_numerical_primary_group/passwd` )
- **Purpose**: User account fixture defining UID/GID state before test operations.
- **Important symbols/configuration**:
  - `/etc/passwd` format: `name:passwd:UID:GID:GECOS:home:shell`.
  - Includes standard system users plus:
    - `test1:x:1000:1::/home/test1:/bin/sh` (key line: primary GID is numeric `1`).
- **Dependencies**:
  - GID `1` must exist in `group` (`daemon`).
  - Username entries should match `shadow` entries (`test1` present in both).
- **Integration role**: Provides the primary observable mapping for assertions around numerical primary-group assignment/resolution.
- **Risks**:
  - Using `daemon` group as primary for `test1` is unusual and may hide policy assumptions (some environments may treat low GIDs specially).
- **Study notes**: `test1` is likely the focal test subject validating numeric group behavior rather than named group lookup.

### `shadow` ( `.../07_useradd_numerical_primary_group/shadow` )
- **Purpose**: Password-aging/authentication fixture paired with `passwd`.
- **Important symbols/configuration**:
  - `/etc/shadow` format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `test1:!:@TODAY@:0:99999:7:::`:
    - `!` indicates locked password.
    - `@TODAY@` is a template token, likely replaced at runtime by test framework.
- **Dependencies**:
  - Usernames must match `passwd`.
  - `@TODAY@` requires harness substitution logic.
- **Integration role**: Stabilizes account aging fields while letting tests remain date-robust via placeholder substitution.
- **Risks**:
  - If `@TODAY@` is not substituted, parser or assertion failures may occur.
  - Mixed hash markers (`*`, `!`, real hash for root) may affect tests that unexpectedly validate login state.
- **Study notes**: Temporal tokenization suggests this suite is engineered to avoid hardcoded date brittleness across test runs.

