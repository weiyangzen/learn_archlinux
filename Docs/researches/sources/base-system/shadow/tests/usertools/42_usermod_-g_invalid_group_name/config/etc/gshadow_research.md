# Research: sources/base-system/shadow/tests/usertools/42_usermod_-g_invalid_group_name/config/etc/gshadow

Source group: `group-007475-643b769bbfa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/42_usermod_-g_invalid_group_name/config/etc/group`

- **Purpose**: Group database fixture for a `usermod -g` negative test case (invalid group name handling).
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) plus test users/groups `foo` (GID 1000) and `foo2` (GID 1001).
  - `users` group at GID 100 includes `foo` as a supplementary member.
  - Membership variety (`adm`, `lp`, `fax`, `floppy`) gives non-trivial secondary-group state.
- **Dependencies**:
  - Must align with `gshadow` group names and membership semantics.
  - GIDs referenced by `passwd` primary group field should exist here.
- **Integration role**:
  - Baseline before running `usermod`; test likely verifies rejection path does not mutate this file.
- **Risks**:
  - Any mismatch vs `gshadow` or `passwd` can cause failures unrelated to invalid-group-name validation.
  - Sparse but real-world-like data may hide assumptions if parser order/duplicates are mishandled.
- **Study notes**:
  - Focus on `foo`/`foo2` identity and existing GID mapping; that is the likely mutation target in `usermod -g` tests.

---

### FILE: `sources/base-system/shadow/tests/usertools/42_usermod_-g_invalid_group_name/config/etc/gshadow`

- **Purpose**: Secure group database companion fixture to `group`.
- **Important symbols/configuration**:
  - Mirrors most group names from `group`.
  - Mix of locked password markers (`*`) and explicit entries (`x` for `crontab`, `Debian-exim`).
  - Includes admin/member lists (e.g., `sys`, `adm`, `fax`, `cdrom`).
- **Dependencies**:
  - Should stay synchronized with `group` names and membership structure.
- **Integration role**:
  - Ensures `usermod` behavior is validated in environments where both `group` and `gshadow` are present.
- **Risks**:
  - Inconsistencies with `group` can produce side effects or error paths not specific to invalid `-g` input.
  - Mixed password markers can trigger different code paths in tools reading gshadow.
- **Study notes**:
  - Compare this file against `group` when diagnosing test failures; drift is a common fixture issue.

---

### FILE: `sources/base-system/shadow/tests/usertools/42_usermod_-g_invalid_group_name/config/etc/passwd`

- **Purpose**: User account fixture defining UID/GID baseline for the `usermod -g` invalid-name test.
- **Important symbols/configuration**:
  - Test principals: `foo` (`UID 1000`, primary `GID 1000`) and `foo2` (`UID 1001`, primary `GID 1001`).
  - System accounts are included to resemble a realistic `/etc/passwd`.
  - Test users use `/bin/false`, reducing login-related side behavior.
- **Dependencies**:
  - Primary GIDs must resolve in `group`.
  - Usernames must align with entries in `shadow`.
- **Integration role**:
  - Main target for `usermod -g` operations; invalid group-name path should leave primary GID unchanged.
- **Risks**:
  - If `foo`/`foo2` records are edited by other tests without reset, this case may become nondeterministic.
- **Study notes**:
  - Watch expected pre/post state of `foo`’s GID specifically; that is typically the assertion anchor.

---

### FILE: `sources/base-system/shadow/tests/usertools/42_usermod_-g_invalid_group_name/config/etc/shadow`

- **Purpose**: Password-aging/auth fixture paired with `passwd`.
- **Important symbols/configuration**:
  - Most system accounts locked (`*`), some explicitly disabled (`!`), root has a hash.
  - Consistent aging fields (`12977/12991`, `0:99999:7`) across entries.
- **Dependencies**:
  - Usernames must match `passwd` exactly.
- **Integration role**:
  - Provides complete account database context so `usermod` runs in realistic shadow-enabled mode.
- **Risks**:
  - Root hash and aging data are static fixtures; accidental normalization/rewrite by tools can create noisy diffs.
  - Username drift vs `passwd` would break account resolution before `-g` validation is exercised.
- **Study notes**:
  - This file is usually not the mutation target for `usermod -g`, so changes here during the test are suspicious.

