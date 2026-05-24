# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/12_chpasswd_usage-s_invalid/config/etc/gshadow

Source group: `group-007595-b72f6e36ae7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Static group database fixture for the `chpasswd-PAM/12_chpasswd_usage-s_invalid` test case; provides baseline GID/name mappings in a Debian-like layout.
- **Important symbols/config**:
  - Canonical system groups (`root`, `daemon`, `sudo`, `shadow`, `nogroup`) with expected low/system GIDs.
  - `crontab` (GID 101) and `Debian-exim` (GID 102) align with service accounts in `passwd`.
  - No group with GID `1000` (while `foo` in `passwd` uses primary GID `1000`).
- **Dependencies**: Must stay coherent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role**: Consumed by libc/NSS file backend and shadow tools when resolving user/group metadata during password updates.
- **Risks**:
  - `foo`’s missing primary group is an inconsistency that may trigger lookup/validation failures if code path reaches account checks.
  - Any accidental reorder/edit can change deterministic test behavior.
- **Study notes**: For shadow-suite tests, check whether this inconsistency is intentional for negative-path coverage vs incidental fixture drift.

### `config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group`, used by tools expecting shadow-group entries.
- **Important symbols/config**:
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` in password field, which differs from neighboring `*` pattern.
  - No admin/member lists populated (`::` endings).
- **Dependencies**: Must mirror group names from `group`; parsing handled by shadow/group management code.
- **Integration role**: Supports group shadow lookups so test environment resembles real `/etc` state for PAM/shadow utilities.
- **Risks**:
  - `x` vs `*` semantics can affect behavior in code that distinguishes placeholder types.
  - Name mismatch with `group` would break parsing assumptions.
- **Study notes**: Compare this file’s exact tokens with other fixture variants to see what behavior `12_*_invalid` is trying to isolate.

### `config/etc/passwd`
- **Purpose**: User account fixture for the test, defining login names, UID/GID, homes, and shells.
- **Important symbols/config**:
  - System accounts plus `Debian-exim` service user.
  - Test-looking user: `foo:x:1000:1000::/nonexistent:/bin/sh`.
  - `nobody` and service shells (`/bin/false` for `Debian-exim`) are typical hardening defaults.
- **Dependencies**:
  - Expects matching password entries in `shadow` for shadow-based auth flows.
  - Expects matching primary GIDs in `group`.
- **Integration role**: Primary identity source used before password-change operations; `chpasswd` input targets users defined here.
- **Risks**:
  - `foo` has no matching `shadow` entry and no group GID `1000` in `group`; can force failure paths unrelated to CLI option parsing.
  - `/nonexistent` homes are fine for service/test users but may affect scripts that assume writable homes.
- **Study notes**: If this test is strictly about invalid `-s` usage, these inconsistencies may be deliberate background noise; verify the harness asserts usage error before account mutation logic.

### `config/etc/shadow`
- **Purpose**: Secure password hash/aging fixture for accounts in `passwd`.
- **Important symbols/config**:
  - `root` has an MD5-crypt style hash (`$1$...`), others mostly locked (`*`) or disabled (`!` for `Debian-exim`).
  - Standard aging fields (`min=0`, `max=99999`, `warn=7`) repeated across entries.
  - No `foo` entry despite `foo` existing in `passwd`.
- **Dependencies**:
  - Username alignment with `passwd` is required for normal password update flows.
  - Parsed by shadow library and potentially PAM stack modules.
- **Integration role**: Source-of-truth for password state that `chpasswd` would update in non-PAM or PAM-backed flows depending on config.
- **Risks**:
  - Missing `foo` can cause “user not found in shadow” style failures.
  - Legacy MD5 hash for `root` may behave differently if hash-policy checks are strict in newer builds.
- **Study notes**: The missing `foo` shadow record is the strongest indicator this fixture may intentionally exercise failure handling; correlate with expected test assertions to confirm.

