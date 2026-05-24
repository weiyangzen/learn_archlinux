# Research: sources/base-system/shadow/tests/usertools/useradd/42_useradd_default_default_CREATE_MAIL_SPOOL/config/etc/gshadow

Source group: `group-007862-0a871ca1bb05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/42_useradd_default_default_CREATE_MAIL_SPOOL/config/etc/group`

- **Purpose**: Group database fixture for a `useradd` test case (`CREATE_MAIL_SPOOL` default behavior context).
- **Important symbols/config**:
  - Standard 4-field `group` format: `name:passwd_placeholder:GID:members`.
  - Debian-like baseline system groups (`root`, `mail`, `sudo`, `users`, `nogroup`).
  - `mail:x:8:` is notable for mail spool ownership/group behavior in user provisioning flows.
  - High/edge IDs present (`nogroup` at `65534`), plus service groups (`Debian-exim`, `crontab`).
- **Dependencies**:
  - Must align with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by shadow tools (`useradd`, `groupadd`, membership checks) during test execution.
- **Integration role**:
  - Provides deterministic GID namespace so test outcomes are stable when creating users/mail spool metadata.
- **Risks**:
  - Hardcoded distro-specific groups can make tests less portable.
  - Any mismatch with paired fixture files (`gshadow`, `passwd`) can cause false failures.
- **Study notes**:
  - This is a static compatibility fixture, not a minimal synthetic dataset; it simulates a realistic base system.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/42_useradd_default_default_CREATE_MAIL_SPOOL/config/etc/gshadow`

- **Purpose**: Secure group-shadow fixture paired with `etc/group` for the same `useradd` scenario.
- **Important symbols/config**:
  - 4-field `gshadow` format: `name:passwd:admins:members`.
  - Most entries use `*` (no group password set/usable).
  - `crontab:x::` and `Debian-exim:x::` differ from `*`, indicating explicit placeholder value in this fixture.
- **Dependencies**:
  - Group names must map 1:1 with `etc/group`.
  - Read by shadow suite utilities when resolving privileged group operations.
- **Integration role**:
  - Ensures tests run with both public (`group`) and shadow (`gshadow`) group metadata present, matching real deployments.
- **Risks**:
  - Divergence from `group` (missing/extra entries) can break tooling assumptions.
  - Unclear semantic differences between `*` and `x` entries may hide test intent unless documented elsewhere.
- **Study notes**:
  - Presence of full `gshadow` suggests tests want realistic shadow-enabled behavior, not fallback behavior.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/42_useradd_default_default_CREATE_MAIL_SPOOL/config/etc/passwd`

- **Purpose**: User account fixture defining baseline users before `useradd` test actions.
- **Important symbols/config**:
  - Standard 7-field `passwd` layout.
  - System/service accounts with fixed UID/GID mappings (`root`, `daemon`, `www-data`, etc.).
  - `mail` account exists with home `/var/mail`, reinforcing mail subsystem context.
  - `nobody`/`65534` and `Debian-exim` service account included.
- **Dependencies**:
  - Primary GIDs must exist in `etc/group`.
  - Password status delegated to `etc/shadow` via `x` markers.
- **Integration role**:
  - Establishes pre-existing UID/GID space so `useradd` can choose next IDs and apply defaults deterministically.
- **Risks**:
  - Hardcoded IDs may conflict with assumptions if test harness injects additional accounts.
  - Service-account shells/homes may influence side effects if any test step accidentally logs in/executes as them.
- **Study notes**:
  - This fixture mirrors a Debian-era base passwd, useful for regression realism.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/42_useradd_default_default_CREATE_MAIL_SPOOL/config/etc/shadow`

- **Purpose**: Password-aging/authentication shadow fixture corresponding to `etc/passwd`.
- **Important symbols/config**:
  - 9-field `shadow` format with aging parameters.
  - `root` has a hashed password (`$1$...`, MD5-crypt style), others mostly locked/no-login via `*`.
  - `Debian-exim:!` explicitly locked.
  - Aging defaults are uniform for most accounts (`lastchg` ~`12977`, min `0`, max `99999`, warn `7`).
- **Dependencies**:
  - Account names must match `etc/passwd`.
  - Consumed by `useradd`/shadow libs when applying default password and aging behavior to new users.
- **Integration role**:
  - Provides realistic auth state so tests can focus on account creation/mail spool behavior without missing shadow metadata.
- **Risks**:
  - Legacy hash format for root may be security-irrelevant in test but could confuse audits.
  - Date counters are static and old; tests relying on “current day” logic could become brittle if not isolated.
- **Study notes**:
  - Fixture appears designed for deterministic account-state parsing, not modern security policy validation.

