# Research: sources/base-system/shadow/tests/cktools/pwck/17_pwck_duplicate_entry_passwd_delete_second/config/etc/gshadow

Source group: `group-004983-b11fad34b86e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/cktools/pwck/17_pwck_duplicate_entry_passwd_delete_second/config/etc/group`

- **Purpose**: Group database fixture for a `pwck` test case focused on duplicate `passwd` entries (`foo`) where the second duplicate is expected to be deleted/fixed.
- **Important symbols/config**:
  - Standard system groups with stable GIDs (`root:0`, `users:100`, `nogroup:65534`, etc.).
  - `foo:x:1000:` provides a primary group for the test user(s).
- **Dependencies**:
  - Must align with `passwd` GID references (`foo` users use GID `1000`).
  - Should remain consistent with `gshadow` entries by group name.
- **Integration role**:
  - Supplies baseline group resolution context so `pwck` can validate account/group consistency while handling duplicate passwd rows.
- **Risks**:
  - If `foo` group missing or mismatched GID/name, failures may look like duplicate-user logic bugs but are actually group-link issues.
- **Study notes**:
  - This file appears intentionally “normal”; the fault injection is in `passwd`, not `group`.

## `sources/base-system/shadow/tests/cktools/pwck/17_pwck_duplicate_entry_passwd_delete_second/config/etc/gshadow`

- **Purpose**: Shadow-group companion fixture matching `/etc/group` for group-password/admin/member metadata.
- **Important symbols/config**:
  - One line per group; mostly `*` locked group passwords.
  - `crontab` and `Debian-exim` use `x` markers, mirroring common distro-style mixed conventions.
  - Includes `foo:*::`.
- **Dependencies**:
  - Name-level parity with `/etc/group` is required for clean cross-file validation.
- **Integration role**:
  - Ensures test environment includes complete group shadow data, preventing unrelated warnings during `pwck` duplicate-passwd handling.
- **Risks**:
  - Name drift between `group`/`gshadow` could introduce extra diagnostics and obscure the intended duplicate-entry behavior.
- **Study notes**:
  - No deliberate anomaly here; it stabilizes the fixture around the passwd-specific defect scenario.

## `sources/base-system/shadow/tests/cktools/pwck/17_pwck_duplicate_entry_passwd_delete_second/config/etc/passwd`

- **Purpose**: Primary fault-injection file for the test.
- **Important symbols/config**:
  - Two `foo` entries with identical UID/GID/home but different shells:
    - `foo ... /bin/sh`
    - `foo ... /bin/bash`
  - This is a duplicate username condition in `/etc/passwd`.
- **Dependencies**:
  - `foo` maps to `foo` group (`gid 1000`) in `/etc/group`.
  - Corresponding single `foo` entry exists in `/etc/shadow`.
- **Integration role**:
  - Drives `pwck` behavior under test: detect duplicate passwd entry and apply action implied by case name (“delete second”).
- **Risks**:
  - Ambiguity in which duplicate is canonical can affect deterministic outcomes if tool behavior changes.
  - UID/GID duplication could trigger additional checks, but username duplication is the key signal here.
- **Study notes**:
  - Difference only in shell is a minimal delta to isolate duplicate-line resolution logic rather than account-identity variance.

## `sources/base-system/shadow/tests/cktools/pwck/17_pwck_duplicate_entry_passwd_delete_second/config/etc/shadow`

- **Purpose**: Password-aging/authentication companion for passwd fixture.
- **Important symbols/config**:
  - Single `foo:!:...` entry (account locked), despite duplicate `foo` in `/etc/passwd`.
  - Standard aging fields (`lastchg:min:max:warn`) present and consistent format.
- **Dependencies**:
  - Username set should correspond to effective passwd user set after duplicate cleanup.
- **Integration role**:
  - Lets `pwck` validate passwd↔shadow coherence while resolving duplicate passwd lines.
- **Risks**:
  - Pre-fix mismatch cardinality (2 passwd `foo` vs 1 shadow `foo`) may emit extra warnings depending on checker pass order.
- **Study notes**:
  - Fixture suggests expected end state is one `foo` passwd entry matching this single shadow record, reinforcing “delete second passwd duplicate” intent.

