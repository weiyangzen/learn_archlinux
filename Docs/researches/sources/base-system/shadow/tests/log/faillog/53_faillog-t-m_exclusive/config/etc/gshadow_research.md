# Research: sources/base-system/shadow/tests/log/faillog/53_faillog-t-m_exclusive/config/etc/gshadow

Source group: `group-006499-031c04d111c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a Shadow test case under `faillog/53_faillog-t-m_exclusive`; defines baseline GID/name mapping and group existence.
- **Important symbols/config**:
  - Standard `name:x:GID:members` layout.
  - Mostly empty member lists; this keeps group membership effects minimal.
  - Includes common system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus distro-specific entries (`crontab`, `Debian-exim`).
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by NSS/libc user/group lookups during test execution.
- **Integration role**:
  - Provides deterministic group namespace so faillog-related behavior is tested without host-machine group variance.
- **Risks**:
  - Any name/GID mismatch with `passwd` or missing counterpart in `gshadow` can cause lookup/parsing failures and invalidate test intent.
- **Study notes**:
  - Check one-to-one name alignment with `gshadow`.
  - Verify expected GIDs referenced by service accounts in `passwd`.

### `config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture to `/etc/group`, controlling secure group password/admin/member metadata.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (group password disabled); `crontab` and `Debian-exim` use `x` placeholder.
  - Admin/member fields are empty across entries.
- **Dependencies**:
  - Group names must match `/etc/group` exactly.
  - Parsed by shadow utilities when group security metadata is queried.
- **Integration role**:
  - Ensures test runs with explicit, non-interactive group security state and no accidental privileged group admin/member paths.
- **Risks**:
  - Inconsistent `*` vs `x` semantics across environments/tools may affect edge-case behavior.
  - Missing groups relative to `/etc/group` can break strict checks.
- **Study notes**:
  - Validate every `/etc/group` entry has a corresponding `gshadow` line.
  - Confirm the test does not depend on populated admins/members (none are provided).

### `config/etc/passwd`
- **Purpose**: Fixture `/etc/passwd` account database for the same faillog test scenario.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:gecos:home:shell`.
  - Contains system/service users plus `root`; no regular human user entries.
  - `Debian-exim` uses `/bin/false`; many service users use `/bin/sh`.
- **Dependencies**:
  - UIDs/GIDs must correspond with `/etc/group` and `/etc/shadow` usernames.
  - Used by login/account tooling and faillog target resolution.
- **Integration role**:
  - Defines the account universe against which faillog operations are evaluated, isolating behavior to predictable service/root identities.
- **Risks**:
  - Any UID/GID/name divergence from `shadow` or `group` can cause account resolution errors.
  - Service-user-heavy fixture may not cover interactive-user edge cases unless other tests do.
- **Study notes**:
  - Confirm one-to-one username mapping with `shadow`.
  - Note absence of non-system users when interpreting faillog outcomes.

### `config/etc/shadow`
- **Purpose**: Secure password-aging fixture for accounts in `passwd`, used by the faillog test environment.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash (`$1$...`, MD5-crypt style); most accounts are `*` (login disabled), `Debian-exim` is `!` (locked).
  - Aging fields are broadly uniform (`0:99999:7`) for deterministic policy behavior.
- **Dependencies**:
  - Usernames must match `/etc/passwd`.
  - Interacts with shadow-aware auth/account tooling that faillog tests may invoke indirectly.
- **Integration role**:
  - Freezes authentication state so faillog option-interaction tests run with stable account lock/password-aging context.
- **Risks**:
  - Presence of a real hash, even in test fixtures, can trigger security-policy concerns if reused outside test scope.
  - `*` vs `!` lock semantics differ slightly; tests relying on one form should assert explicitly.
- **Study notes**:
  - Verify every `passwd` user has a corresponding `shadow` entry.
  - Treat hash/aging values as fixture controls, not production policy guidance.

