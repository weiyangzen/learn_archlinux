# Research: sources/base-system/shadow/tests/usertools/01/01_useradd_add_user/gshadow

Source group: `group-007273-108fbfeb8c53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/01/01_useradd_add_user/group`
- **Purpose**: `/etc/group` fixture for the `useradd` test case; defines group database state including newly present `test1`.
- **Important symbols/configuration**:
  - Format: `group_name:password_placeholder:GID:members`.
  - `test1:x:1000:` indicates a primary group for the created user.
  - Includes many Debian-style system groups (`sudo`, `www-data`, `nogroup`, etc.).
- **Dependencies**:
  - Must align with `passwd` (`test1` has GID `1000`) and `gshadow` (`test1` group entry exists).
- **Integration role**:
  - Acts as baseline/expected group state after `useradd` flow in this test vector.
- **Risks**:
  - Distro-specific assumptions (Debian group set/names/GIDs).
  - Static numeric IDs can break portability if test environment differs.
- **Study notes**:
  - Validate invariants: every primary GID referenced in `passwd` should exist here; here `test1` is consistent.

### `sources/base-system/shadow/tests/usertools/01/01_useradd_add_user/gshadow`
- **Purpose**: `/etc/gshadow` fixture paired with `group`.
- **Important symbols/configuration**:
  - Format: `group:encrypted_pw:admins:members`.
  - Most entries use `*` (no direct group password usage), while some use `x`.
  - `test1:!::` marks the group password as locked.
- **Dependencies**:
  - Group names must match `group` file one-to-one.
- **Integration role**:
  - Ensures shadow-group metadata is present and synchronized for group-management behavior.
- **Risks**:
  - Mixed `*` vs `x` semantics may rely on implementation-specific interpretation.
  - Drift risk if `group` is edited without matching `gshadow` update.
- **Study notes**:
  - In tests, differences between `*`, `x`, and `!` can affect lock/access semantics; keep intentional.

### `sources/base-system/shadow/tests/usertools/01/01_useradd_add_user/passwd`
- **Purpose**: `/etc/passwd` fixture showing account database after adding `test1`.
- **Important symbols/configuration**:
  - Format: `user:pw_placeholder:UID:GID:GECOS:home:shell`.
  - `test1:x:1000:1000::/home/test1:/bin/sh` indicates created user with matching UID/GID and home.
  - System/service accounts included with distro-typical homes/shells.
- **Dependencies**:
  - `test1` UID/GID must align with `group` and `shadow`.
  - Account names should have corresponding `shadow` entries.
- **Integration role**:
  - Primary source for asserting user creation outcome (`UID`, `GID`, home, shell).
- **Risks**:
  - Hardcoded shell/home defaults may fail under altered `useradd` defaults.
  - Debian-specific service accounts reduce cross-distro reuse.
- **Study notes**:
  - `x` in password field indicates shadow password indirection; real auth state is in `shadow`.

### `sources/base-system/shadow/tests/usertools/01/01_useradd_add_user/shadow`
- **Purpose**: `/etc/shadow` fixture for password-aging and lock state after user creation.
- **Important symbols/configuration**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `test1:!:@TODAY@:0:99999:7:::`: locked password plus dynamic creation date token.
  - Root uses `$1$...` (MD5-crypt style hash), most system users use `*`, some use `!`.
- **Dependencies**:
  - Usernames must match `passwd`.
  - `@TODAY@` requires substitution by test harness/runtime preprocessor.
- **Integration role**:
  - Verifies `useradd` wrote expected lock/aging metadata, especially date-of-change behavior.
- **Risks**:
  - If `@TODAY@` is not substituted, parser/compare failures occur.
  - Date-sensitive tests can be flaky around timezone/date-boundary handling.
  - Legacy hash format for root may be irrelevant but signals old fixture provenance.
- **Study notes**:
  - `!` vs `*` distinction matters: both non-login states, but often interpreted differently by tooling; test intent likely checks exact emitted token.

