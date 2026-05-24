# Research: sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/config/etc/gshadow

Source group: `group-007974-c81fea3ed7dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for a `useradd` test scenario (`-r` and default `GROUPS` behavior). It defines the pre-existing group namespace before the test runs.
- **Important symbols/config**
  - Format: `name:passwd:GID:members`.
  - Core/admin groups present (`root`, `sudo`, `adm`, `shadow`, `users`, `nogroup`).
  - Service/system-style groups with fixed low GIDs (`daemon`, `www-data`, `Debian-exim`, etc.).
  - `users:x:100:` likely acts as a default supplemental group candidate in many setups.
- **Dependencies**
  - Must stay aligned with `gshadow` entries (same group names).
  - Used by shadow-utils (`useradd`, `groupadd`, validation tools) through `files` NSS data.
- **Integration role**: Baseline authority for group existence/GID allocation and name lookups during test execution.
- **Risks**
  - Test behavior can become distro-assumption-sensitive (Debian-like group catalog).
  - Any mismatch with `gshadow` can fail tests for reasons unrelated to target logic.
- **Study notes**: For this test family, verify which group name in defaults is expected to resolve here (existence vs non-existence path).

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture for `/etc/group`.
- **Important symbols/config**
  - Format: `name:passwd:admins:members`.
  - Most groups use `*` (no usable group password).
  - `crontab` and `Debian-exim` use `x` in password field, which differs from most entries and may be intentional parser/compat coverage.
- **Dependencies**
  - Name parity with `/etc/group` is required.
  - Consumed by shadow-aware group utilities when present.
- **Integration role**: Ensures test environment includes both public and shadow group metadata, matching real system behavior.
- **Risks**
  - Divergence from `/etc/group` can trigger integrity/tool warnings and obscure useradd-specific assertions.
- **Study notes**: If test asserts group defaulting, confirm whether `gshadow` password marker differences are relevant or incidental.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/config/etc/passwd`

- **Purpose**: Pre-seeded `/etc/passwd` fixture with system/service accounts.
- **Important symbols/config**
  - Format: `name:passwd:UID:GID:gecos:home:shell`.
  - Includes canonical low-UID system users and `nobody`.
  - `Debian-exim` account present with UID/GID `102`, shell `/bin/false`.
- **Dependencies**
  - Should correspond with `/etc/shadow` for each listed account.
  - Primary GIDs reference groups from `/etc/group`.
- **Integration role**: Defines existing user namespace so `useradd -r` behavior (UID/GID selection and conflict handling) is deterministic.
- **Risks**
  - Hardcoded UID/GID layout may hide portability issues if test expectations assume this exact numbering.
- **Study notes**: Check whether target assertions depend on “next available system UID” boundaries implied by this fixture.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/config/etc/shadow`

- **Purpose**: Secure password-aging fixture matching `/etc/passwd`.
- **Important symbols/config**
  - Format: `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash (`$1$...`, MD5-crypt style), most service users are locked with `*`.
  - `Debian-exim` uses `!` (locked).
  - Aging defaults mostly `0:99999:7`.
- **Dependencies**
  - Entry name parity with `/etc/passwd` is required.
  - Consumed by login/auth and shadow-utils consistency checks.
- **Integration role**: Provides realistic account-lock/password-state context while keeping non-root accounts non-login.
- **Risks**
  - Legacy hash format for `root` is weak by modern standards (acceptable for test fixtures, not production guidance).
  - Inconsistencies with `/etc/passwd` can produce unrelated failures.
- **Study notes**: For useradd-focused tests, shadow state is mostly environmental; key is that accounts are valid/locked consistently, not authentication strength.

