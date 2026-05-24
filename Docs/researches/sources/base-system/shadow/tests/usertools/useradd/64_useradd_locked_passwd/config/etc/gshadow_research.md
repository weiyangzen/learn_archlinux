# Research: sources/base-system/shadow/tests/usertools/useradd/64_useradd_locked_passwd/config/etc/gshadow

Source group: `group-007950-6ea60958af38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/64_useradd_locked_passwd/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the `useradd` test case (`64_useradd_locked_passwd`), defining system groups and GIDs before test actions.
- **Important symbols/configuration**:
  - Standard group entries: `name:x:GID:members`.
  - Mix of low system GIDs (`0..102`) and `nogroup` (`65534`).
  - Explicit supplemental memberships (for example `sys:x:3:root`, `adm:x:4:root`).
- **Dependencies**:
  - Must align with `/etc/gshadow` group names/GIDs for consistency.
  - Must align with `/etc/passwd` primary GIDs used by accounts.
- **Integration role**:
  - Provides deterministic group database input so `useradd` behavior can be validated independent of host system state.
- **Risks**:
  - Any mismatch with `gshadow` or missing referenced GID can cause test failures unrelated to locked-password logic.
  - Debian-flavored defaults (`Debian-exim`) may reduce portability assumptions if reused elsewhere.
- **Study notes**:
  - `x` here indicates group password field placeholder; real secure group data is in `gshadow`.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/64_useradd_locked_passwd/config/etc/gshadow`

- **Purpose**: Secure-group companion fixture to `/etc/group`, used by shadow tools in the same test environment.
- **Important symbols/configuration**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/no group password).
  - `crontab` and `Debian-exim` use `x`, indicating password data is not present here in locked style.
- **Dependencies**:
  - Entry set must mirror `/etc/group` names exactly.
  - Parsed by shadow/group-management utilities during `useradd` operations.
- **Integration role**:
  - Ensures group security metadata is present so tests exercise realistic shadow-enabled behavior.
- **Risks**:
  - Inconsistencies with `/etc/group` can trigger account/group DB validation errors.
  - Mixed `*` vs `x` semantics may be intentional fixture detail; changing it could alter test expectations.
- **Study notes**:
  - For this test theme (“locked passwd”), `*` values reinforce non-login/non-usable group-password defaults.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/64_useradd_locked_passwd/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture defining existing users before running `useradd` locked-password scenario.
- **Important symbols/configuration**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - System/service accounts with expected non-interactive shells (`/bin/sh`, `/bin/false` for `Debian-exim`).
  - Includes `nobody` (`65534`) and mapping to GIDs from `/etc/group`.
- **Dependencies**:
  - GIDs must exist in `/etc/group`.
  - Password placeholder `x` requires actual password state in `/etc/shadow`.
- **Integration role**:
  - Establishes preexisting UID/GID namespace and account set, so user creation behavior is tested deterministically.
- **Risks**:
  - UID/GID drift versus expected test assertions can mask or misattribute failures.
  - Shell/home defaults may affect side effects if test invokes login-shell-related checks.
- **Study notes**:
  - No target test user is present here; likely added during test and then verified against `shadow` lock markers.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/64_useradd_locked_passwd/config/etc/shadow`

- **Purpose**: Password-aging and lock-state fixture backing `/etc/passwd` accounts for locked-password useradd testing.
- **Important symbols/configuration**:
  - Format: `user:passwd:lastchg:min:max:warn:inactive:expire:flag`.
  - Most service accounts use `*` (non-usable password).
  - `Debian-exim:!` explicitly locked.
  - `root` has a real hash (`$1$...`, MD5-crypt style) and aging values.
- **Dependencies**:
  - Must match usernames in `/etc/passwd`.
  - Consumed by shadow utilities when evaluating password lock/unlock semantics.
- **Integration role**:
  - Encodes baseline lock/aging policy against which new-user locked-password outcomes are compared.
- **Risks**:
  - Sentinel differences (`*` vs `!`) are semantically meaningful; altering may change lock-state assertions.
  - Aging fields (`12977`, `99999`, `7`) can influence behavior in tests that check expiration/warning logic.
- **Study notes**:
  - This file is the primary source for “locked password” behavior; verify expected marker for newly added user (`!`/`!!`/`*`) in corresponding test logic.

