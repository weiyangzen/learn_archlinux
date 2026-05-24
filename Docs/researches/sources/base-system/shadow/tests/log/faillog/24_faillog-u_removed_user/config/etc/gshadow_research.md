# Research: sources/base-system/shadow/tests/log/faillog/24_faillog-u_removed_user/config/etc/gshadow

Source group: `group-006386-3e6e14295bec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/24_faillog-u_removed_user/config/etc/group`
- **Purpose**: Test fixture for group database state used by `shadow` `faillog` test case `24_faillog-u_removed_user`.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `adm`, `sudo`, etc.) plus local group `foo:x:1000:`.
  - Supplemental memberships for `foo` appear in multiple groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - GIDs include system range and high IDs (`65534` for `nogroup`, `1000` for `foo`).
- **Dependencies**: Parsed by libc/NSS-compatible group readers and `shadow` utilities that resolve group memberships.
- **Integration role**: Provides baseline `/etc/group` state paired with `gshadow`, `passwd`, and `shadow` fixtures for deterministic account/group lookup behavior during the test.
- **Risks/edge cases in fixture**:
  - Intentional mismatch potential with `gshadow` (membership/admin divergence) can expose parser/sync assumptions.
  - Some users in passwd (`bar`, `baz`) lack corresponding private group entries, which may exercise fallback handling.
- **Study notes**: Compare group-member lists against `gshadow` for cases where tools trust one source over the other.

### `sources/base-system/shadow/tests/log/faillog/24_faillog-u_removed_user/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture to `/etc/group` for secure/admin membership metadata.
- **Important symbols/config**:
  - Most entries use locked password marker `*`.
  - `crontab` and `Debian-exim` use `x` in password field (distinct from `*` pattern elsewhere).
  - Explicit admin/member assignments for `foo` in some groups (`fax`, `cdrom`, `tty`) differ from `/etc/group`.
- **Dependencies**: Consumed by shadow-aware group-management tools; semantics depend on synchronized name/GID mapping from `/etc/group`.
- **Integration role**: Enables tests to cover behavior when `group` and `gshadow` are not perfectly aligned.
- **Risks/edge cases in fixture**:
  - Divergent membership vs `/etc/group` can trigger ambiguous effective membership results.
  - Non-uniform password markers (`*` vs `x`) may expose assumptions in validation code.
- **Study notes**: This file is useful for verifying whether tested code prefers `/etc/group`, `/etc/gshadow`, or merge logic.

### `sources/base-system/shadow/tests/log/faillog/24_faillog-u_removed_user/config/etc/passwd`
- **Purpose**: User account fixture for UID/name resolution in the `faillog -u` removed-user scenario test.
- **Important symbols/config**:
  - Includes system users plus local users `foo` (UID 1000), `bar` (1001), `baz` (1002).
  - `foo` has matching primary GID 1000 (and matching `foo` group exists).
  - `bar`/`baz` primary GIDs exist numerically but no explicit named groups in `/etc/group`.
  - Login shells vary (`/bin/sh`, `/bin/bash`, `/bin/false`, `/bin/sync`) to reflect mixed account types.
- **Dependencies**: Primary identity source for tools mapping username ↔ UID, including `faillog` user targeting.
- **Integration role**: Defines which users are considered present in the test environment when checking behavior for user-specific faillog operations.
- **Risks/edge cases in fixture**:
  - Missing explicit groups for some primary GIDs may exercise implicit/absent-group handling paths.
  - Debian-specific service user (`Debian-exim`) makes fixture distro-flavored.
- **Study notes**: For `faillog -u`, UID continuity matters more than shell/home fields; focus on UID set and username presence/absence.

### `sources/base-system/shadow/tests/log/faillog/24_faillog-u_removed_user/config/etc/shadow`
- **Purpose**: Password-aging/authentication shadow fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - Mix of password states:
    - `*` for non-login/system accounts,
    - `!` for locked accounts (`bar`, `Debian-exim`),
    - hashed root password (`$1$...`, MD5-crypt style),
    - simple placeholder secrets for local users (`foo:a`, `baz:b`) for deterministic tests.
  - Aging fields are mostly uniform (`12977:0:99999:7`), root has a different last-change day.
- **Dependencies**: Read by shadow-aware auth/account tools; keyed by exact username match with `/etc/passwd`.
- **Integration role**: Ensures account status distinctions (locked vs usable) are available during test execution, even if `faillog` does not authenticate directly.
- **Risks/edge cases in fixture**:
  - Deliberately weak/plain placeholders (`a`, `b`) are insecure in real systems but valid for isolated tests.
  - Username mismatch with `/etc/passwd` would break lookup; current fixture appears aligned.
- **Study notes**: When analyzing failures, separate login/password semantics from faillog record lookup semantics; this file primarily supports consistent account state context.

