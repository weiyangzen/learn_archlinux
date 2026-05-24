# Research: sources/base-system/shadow/tests/newusers/46_create_user_encrypt_MD5_ignore_rounds_3000/data/newusers.list

Source group: `group-006781-e3a1d1002b73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/46_create_user_encrypt_MD5_ignore_rounds_3000/data/group`

- **Purpose**: Group database fixture for this `newusers` test case; defines available groups and GIDs, including `foo:x:1000:`.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:passwd_placeholder:gid:members`.
  - `foo` group with GID `1000` aligns with user `foo` in `passwd`.
- **Dependencies**:
  - Must stay consistent with `passwd` (`foo` primary GID 1000).
  - Should align with `gshadow` entries for same group names.
- **Integration role**:
  - Used by test harness as baseline and/or expected post-run group state when creating/updating `foo`.
- **Risks**:
  - Fixture is distro-shaped (Debian-like system groups); portability assumptions can break on different baseline account sets.
  - Any UID/GID mismatch with `passwd` can cause false test failures.
- **Study notes**:
  - Presence of `foo` here indicates test validates account creation/update without needing supplementary group creation logic beyond matching GID.

---

### `sources/base-system/shadow/tests/newusers/46_create_user_encrypt_MD5_ignore_rounds_3000/data/gshadow`

- **Purpose**: Secure group database companion fixture for `group`.
- **Important symbols/config**:
  - `/etc/gshadow` format: `group:password:admins:members`.
  - Most entries locked (`*`), while some use `x` (`crontab`, `Debian-exim`), and `foo:*::`.
- **Dependencies**:
  - Must have one-to-one name alignment with `group`.
- **Integration role**:
  - Ensures `newusers` behavior is validated with both standard and secure group files present.
- **Risks**:
  - Inconsistent `group`/`gshadow` rows can trigger parser/update errors unrelated to MD5 behavior under test.
- **Study notes**:
  - `foo` exists here, reinforcing that test focuses on password-hash behavior, not group provisioning edge cases.

---

### `sources/base-system/shadow/tests/newusers/46_create_user_encrypt_MD5_ignore_rounds_3000/data/newusers.list`

- **Purpose**: Input record consumed by `newusers`.
- **Important symbols/config**:
  - Single line: `foo:fooPass:::User Foo - Gecos Field::/bin/sh`
  - Uses `newusers` colon-field schema (username, plaintext password, optional UID/GID/comment/home/shell fields).
- **Dependencies**:
  - Coupled with expected `shadow` hash token (`@PASS_MD5 fooPass@`).
  - Coupled with `passwd`/`group` entry for `foo`.
- **Integration role**:
  - Drives the test scenario for MD5 encryption handling (specifically “ignore rounds=3000” per case name).
- **Risks**:
  - Plaintext password in fixture is intentional for test input but sensitive if reused outside test context.
- **Study notes**:
  - Blank UID/GID/home fields imply defaults/resolution from existing state or tool defaults.

---

### `sources/base-system/shadow/tests/newusers/46_create_user_encrypt_MD5_ignore_rounds_3000/data/passwd`

- **Purpose**: User account database fixture including resulting `foo` account metadata.
- **Important symbols/config**:
  - `/etc/passwd` format: `name:x:uid:gid:gecos:home:shell`.
  - `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh` mirrors `newusers.list` comment/shell.
- **Dependencies**:
  - `foo` UID/GID must match `group` (`foo` GID 1000).
  - Password field `x` indicates actual hash stored in `shadow`.
- **Integration role**:
  - Verifies non-password fields are written/resolved correctly while password hash logic is tested in `shadow`.
- **Risks**:
  - Empty home field for `foo` may be intentional; changes in default-home behavior could alter expectations.
- **Study notes**:
  - This file isolates identity/profile correctness from crypt format correctness.

---

### `sources/base-system/shadow/tests/newusers/46_create_user_encrypt_MD5_ignore_rounds_3000/data/shadow`

- **Purpose**: Password-aging and hash fixture; primary assertion target for encryption behavior.
- **Important symbols/config**:
  - `/etc/shadow` format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `foo:@PASS_MD5 fooPass@:@TODAY@:0:99999:7:::` uses harness placeholders:
    - `@PASS_MD5 fooPass@` = expected MD5 hash of `fooPass`.
    - `@TODAY@` = runtime day value.
- **Dependencies**:
  - Tied to `newusers.list` plaintext password and selected crypt method.
  - Requires test harness token expansion/substitution.
- **Integration role**:
  - Encodes the core expectation: MD5 hash output is checked, and test name indicates `rounds=3000` is ignored for MD5.
- **Risks**:
  - If crypt backend behavior changes, hash expectations may drift.
  - Placeholder expansion failures can look like auth logic failures.
- **Study notes**:
  - This is the key artifact for validating algorithm-specific option handling in `newusers` encryption paths.

