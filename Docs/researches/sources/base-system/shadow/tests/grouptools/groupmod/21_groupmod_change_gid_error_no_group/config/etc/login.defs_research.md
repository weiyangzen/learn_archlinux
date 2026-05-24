# Research: sources/base-system/shadow/tests/grouptools/groupmod/21_groupmod_change_gid_error_no_group/config/etc/login.defs

Source group: `group-006241-591680e12d65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary group database fixture for `groupmod` test case `21_groupmod_change_gid_error_no_group`, likely used to validate failure when attempting GID change on a non-existent target group.
- **Important symbols/config**: Standard system groups plus `foo:x:1000:`; `nogroup` at `65534`; `GID` space includes low/system and regular ranges.
- **Dependencies**: Must stay aligned with `config/etc/gshadow`; partially related to `passwd` via users’ primary GIDs.
- **Integration role**: Supplies the mutable input file `groupmod` reads/writes in test sandbox; `foo` is the only explicitly custom group for this fixture.
- **Risks**: Any accidental rename/removal of `foo` or mismatch with `gshadow` can shift test intent (different error path than “no such group”).
- **Study notes**: `foo` exists in group DB, but no user entry for it in `passwd`; this helps isolate group-level behavior from user membership side effects.

### `config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture for `/etc/group`, used by `groupmod` consistency/update logic.
- **Important symbols/config**: Matching group names, including `foo:*::`; mostly locked (`*`) passwords; some entries (`crontab`, `Debian-exim`) use `x`.
- **Dependencies**: Name parity with `/etc/group` is critical; `groupmod` typically updates both files atomically.
- **Integration role**: Ensures test environment reflects real systems where both group files exist; validates failure handling does not corrupt companion metadata.
- **Risks**: Divergence from `/etc/group` may cause parser/update failures unrelated to the intended “missing group” error condition.
- **Study notes**: No admin/member lists are populated, minimizing confounders from membership propagation logic.

### `config/etc/login.defs`
- **Purpose**: Global shadow-tools config fixture to provide deterministic defaults during test execution.
- **Important symbols/config**: `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`; `USERGROUPS_ENAB yes`; standard PATH and auth/logging knobs.
- **Dependencies**: Read by shadow utilities (including group tools) for policy defaults and range validation.
- **Integration role**: Stabilizes behavior so test results depend on target scenario, not host `/etc/login.defs`.
- **Risks**: If test tries out-of-range GID changes, this file can alter expected error class (policy/range error vs missing-group error).
- **Study notes**: File is largely Debian-style baseline; most options are irrelevant to this specific negative case but necessary for realistic utility startup.

### `config/etc/passwd`
- **Purpose**: User account fixture for the same sandbox, mainly to satisfy cross-file integrity expectations.
- **Important symbols/config**: Standard system users; `Debian-exim` present; no `foo` user; primary GIDs map to existing system groups.
- **Dependencies**: Correlates with `/etc/group` GIDs and `/etc/shadow` usernames.
- **Integration role**: Prevents unrelated account-resolution errors when group tools initialize NSS-like lookups in test mode.
- **Risks**: Missing or inconsistent entries versus `/etc/shadow` can cause failures before the groupmod target error path is reached.
- **Study notes**: Absence of users tied to `foo` reduces risk of secondary effects when group records are inspected/modified.

### `config/etc/shadow`
- **Purpose**: Password-aging/authentication companion fixture for `/etc/passwd`.
- **Important symbols/config**: Entries for all passwd users; mostly locked (`*`), `Debian-exim` disabled (`!`), root has hashed password.
- **Dependencies**: Username parity with `/etc/passwd` required for tool sanity checks.
- **Integration role**: Completes minimal realistic `/etc` dataset expected by shadow suite harness.
- **Risks**: Username mismatch with `/etc/passwd` can trigger validation errors unrelated to `groupmod`.
- **Study notes**: Content is mostly inert for group tests, but presence avoids environmental edge cases in shared test infrastructure.

