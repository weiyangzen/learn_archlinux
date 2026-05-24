# Research: sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/config/etc/gshadow

Source group: `group-007914-0511189de577`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/config/etc/group)
- **Purpose**: Baseline `/etc/group` fixture for a `useradd` test scenario; defines canonical system groups and GIDs before mutation.
- **Important symbols/config**:
  - Format: `group_name:passwd_placeholder:GID:member_list`.
  - Uses mostly `x` in password field (expect group secrets in `gshadow`).
  - Includes key low/system GIDs (`0` root, `42` shadow, `100` users, `65534` nogroup).
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by shadow-utils test harness and `useradd`/`group*` tooling.
- **Integration role**: Acts as identity/group authority for resolving default primary groups when adding users.
- **Risks**:
  - Any name/GID drift vs `passwd` or `gshadow` can cause false failures.
  - Distro-specific legacy groups may make fixture assumptions brittle across environments.
- **Study notes**:
  - Verify bidirectional consistency: every relevant `passwd` GID should map to expected group entry.
  - Check whether test intentionally deletes/ignores `gshadow` at runtime despite fixture presence.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/config/etc/gshadow)
- **Purpose**: Shadow-group companion fixture (`/etc/gshadow`) mirroring `group` entries.
- **Important symbols/config**:
  - Format: `group_name:encrypted_or_lock:admins:members`.
  - Most groups use `*` (locked/no direct group password), while `crontab` and `Debian-exim` show `x`.
- **Dependencies**:
  - Should align 1:1 with group names in `/etc/group`.
  - Used by tools managing secure group metadata (`gpasswd`, `groupmod`, `useradd` logic paths).
- **Integration role**: Provides secure group-password/admin metadata when group file has `x`.
- **Risks**:
  - This test directory name suggests “no gshadow file”; presence here implies runtime setup may remove it. If not, scenario intent could be unclear.
  - Mismatch with `/etc/group` can trigger behavior differences in `useradd`.
- **Study notes**:
  - Confirm test harness step that simulates missing `gshadow`.
  - Verify whether `x` vs `*` values are semantically required by this test or incidental fixture data.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/config/etc/passwd)
- **Purpose**: Baseline `/etc/passwd` accounts used by `useradd` tests.
- **Important symbols/config**:
  - Format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
  - Contains system/service accounts plus `nobody` and `Debian-exim`.
  - Shells include `/bin/sh`, `/bin/bash`, `/bin/false`; homes include service-specific paths.
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Password placeholders rely on actual hashes/status in `/etc/shadow`.
- **Integration role**: Starting identity database against which `useradd` checks UID/GID collisions and default allocations.
- **Risks**:
  - Any UID/GID collision introduced by test user creation can invalidate expected outcomes.
  - Service account defaults are distro-flavored; assumptions may not generalize.
- **Study notes**:
  - Map each account’s GID back to `group` fixture to catch inconsistency early.
  - Track whether test expects creation of regular users beyond existing max system UID range.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/55_useradd_no_gshadow_file/config/etc/shadow)
- **Purpose**: Secure password-aging fixture corresponding to `/etc/passwd`.
- **Important symbols/config**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`), many system users have `*`, `Debian-exim` has `!` (locked).
  - Aging defaults mostly `0:99999:7`.
- **Dependencies**:
  - Usernames must match `/etc/passwd` exactly.
  - `useradd` may clone/default aging values from policy plus existing file semantics.
- **Integration role**: Defines authentication/lock state and aging behavior baseline for user creation tests.
- **Risks**:
  - Real-looking hash in test data may trigger security hygiene concerns if reused outside fixtures.
  - Aging field assumptions can cause portability issues if tool defaults differ by build config.
- **Study notes**:
  - Confirm whether expected new-user shadow entry is validated in this test case.
  - Check lock marker semantics (`*` vs `!`) in assertions, since tools may treat them differently.

