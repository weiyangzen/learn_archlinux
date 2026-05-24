# Research: sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/config/etc/gshadow

Source group: `group-006771-8e792f06bad9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `shadow` `newusers` PAM test scenario; defines pre-existing groups before user creation/encryption behavior is exercised.
- **Important symbols/config**:
  - Format: `group_name:passwd_placeholder:GID:member_list`.
  - Mostly system groups (`0-101` range) plus `nogroup:65534`.
  - `crontab` and `Debian-exim` are explicitly present, suggesting Debian-like fixture assumptions.
- **Dependencies**:
  - Must stay consistent with `/etc/gshadow` entries (same group names).
  - GIDs are referenced indirectly by `/etc/passwd` primary group IDs.
- **Integration role**:
  - Supplies deterministic group namespace for `newusers` operations (group lookup/assignment during account creation).
- **Risks**:
  - Any drift vs `gshadow` or `passwd` can cause test failures unrelated to hashing logic.
  - Distribution-specific group set may reduce portability if reused outside this test harness.
- **Study notes**:
  - Verify name/GID parity with `gshadow`.
  - Check whether test adds new groups or only users; baseline here implies mostly user-only behavior.

### `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `/etc/group` for the same test environment.
- **Important symbols/config**:
  - Format: `group_name:encrypted_group_passwd:admins:members`.
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x`, indicating group password data delegated/placeholder semantics.
- **Dependencies**:
  - One-to-one group-name dependency with `/etc/group`.
  - Parsed by shadow tools during group/account management.
- **Integration role**:
  - Ensures group-security metadata exists so `newusers` runs in a realistic PAM/shadow environment.
- **Risks**:
  - `*` vs `x` semantics are subtle; accidental normalization may change behavior.
  - Missing counterpart group entry in `/etc/group` would be invalid state.
- **Study notes**:
  - Keep this file synchronized line-for-line (names) with `/etc/group`.
  - For debugging group issues, inspect both files together, not in isolation.

### `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/config/etc/passwd`
- **Purpose**: Baseline account database fixture listing existing users before `newusers` test actions.
- **Important symbols/config**:
  - Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
  - Password field is `x`, so actual hashes/locks are expected in `/etc/shadow`.
  - Includes standard system accounts plus `Debian-exim` (`/bin/false`) and `nobody` (`65534`).
- **Dependencies**:
  - UID/GID mappings must align with `/etc/group`.
  - Shadow entries for each user should exist in `/etc/shadow`.
  - Interacts with NSS/glibc account resolution used by tools under test.
- **Integration role**:
  - Establishes deterministic pre-existing UID/GID namespace and shell/home defaults for test execution.
- **Risks**:
  - Inconsistent UID/GID or missing shadow line can break account tooling before hash-policy assertions run.
  - Debian-flavored service accounts may not match other distro defaults.
- **Study notes**:
  - Validate one shadow entry per passwd user.
  - When analyzing failures, first confirm account DB consistency before PAM hash-round checks.

### `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/config/etc/shadow`
- **Purpose**: Secure password-aging fixture; likely the main state file that `newusers` will mutate when creating users with SHA-256 + rounds policy.
- **Important symbols/config**:
  - Format: `user:password_hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most system accounts are locked with `*`; `Debian-exim` is locked with `!`.
  - `root` has an empty password field (`root::...`), and aging values are set (`0:99999:7` pattern).
- **Dependencies**:
  - User-name parity with `/etc/passwd` is required.
  - PAM/shadow library behavior depends on lock markers (`*`, `!`, empty).
- **Integration role**:
  - Acts as pre-test credential state; test likely validates newly written hash format/rounds against this baseline.
- **Risks**:
  - Empty root password field is intentionally test-like but security-sensitive if reused outside isolated fixtures.
  - Lock-marker semantics differ (`*` vs `!`), so blanket rewriting can alter expected behavior.
- **Study notes**:
  - For this test family, inspect post-run shadow lines for expected SHA-256 signature (commonly `$5$...`) and rounds setting.
  - Keep aging columns unchanged unless the test explicitly targets aging behavior.

