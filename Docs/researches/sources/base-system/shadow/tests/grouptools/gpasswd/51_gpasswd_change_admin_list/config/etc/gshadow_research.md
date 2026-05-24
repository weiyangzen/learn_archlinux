# Research: sources/base-system/shadow/tests/grouptools/gpasswd/51_gpasswd_change_admin_list/config/etc/gshadow

Source group: `group-005939-6869a9845460`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/51_gpasswd_change_admin_list/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for test case `51_gpasswd_change_admin_list`; provides public group membership state before/after `gpasswd` admin-list operations.
- **Important symbols/config:** Standard 4-field format `group:passwd:GID:members`. Notable entries: `users:x:100:root` and `foo:x:1000:` (target-like non-system group with empty member list).
- **Dependencies:** Must stay consistent with same group names/GIDs in `gshadow`; user names referenced in member lists must exist in `passwd`.
- **Integration role:** `gpasswd` updates often affect both `group` and `gshadow`; this file captures whether visible membership/admin-related side effects are reflected in `group`.
- **Risks:** Drift versus `gshadow` can create false failures or hide real bugs. Empty member/admin states (`foo`) are sensitive to formatting edge cases (trailing colon, empty field).
- **Study notes:** Compare `users` and `foo` before/after test execution to see whether admin-list changes leak into member list handling.

### `sources/base-system/shadow/tests/grouptools/gpasswd/51_gpasswd_change_admin_list/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture (`/etc/gshadow`) for validating admin-list mutation behavior in `gpasswd`.
- **Important symbols/config:** 4-field format `group:passwd:admins:members`. Key line: `users:*:bin:root` (explicit admin `bin`, member `root`); `foo:*::` starts with no admins/members.
- **Dependencies:** Group names must match `group`; referenced principals (`bin`, `root`) must exist in `passwd`. `gpasswd` admin-list operations primarily target this file.
- **Integration role:** Primary verification surface for “change admin list” semantics; expected updates are likely in field 3 (`admins`), possibly preserving field 4 (`members`).
- **Risks:** Mis-parsing empty admin/member fields or delimiter handling can corrupt adjacent fields. Tests may fail if tooling normalizes `*`/`x` password markers unexpectedly.
- **Study notes:** Track exact admin-field transitions (especially empty ↔ non-empty) and ordering behavior if multiple admins are introduced.

### `sources/base-system/shadow/tests/grouptools/gpasswd/51_gpasswd_change_admin_list/config/etc/passwd`
- **Purpose:** User database fixture ensuring identities used by group/gshadow fixtures are resolvable during `gpasswd` tests.
- **Important symbols/config:** `root`, `bin`, and `foo` users exist; `foo` has UID/GID `1000` and `/bin/false`, indicating non-login test account.
- **Dependencies:** Names referenced in group/gshadow (`root`, `bin`, potentially `foo`) must be present here for admin/member validation.
- **Integration role:** Provides NSS-like lookup context for `gpasswd` authorization and target-user existence checks.
- **Risks:** If referenced users are missing/renamed, test behavior changes from admin-list mutation to user-not-found errors.
- **Study notes:** Confirm which identities the test command uses as executor vs target admins; presence of `bin` is especially intentional given `users:*:bin:root`.

### `sources/base-system/shadow/tests/grouptools/gpasswd/51_gpasswd_change_admin_list/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture for users in the test environment; complements `passwd`.
- **Important symbols/config:** `root` has hash, many system accounts are locked (`*`), `Debian-exim` and `foo` use `!` lock marker.
- **Dependencies:** Entry names must align with `passwd`; authentication/permission paths in `gpasswd` may depend on account lock state when not running as privileged test harness.
- **Integration role:** Stabilizes account state so group-admin tests focus on file mutation semantics, not interactive auth variance.
- **Risks:** Unexpected auth-path coupling could make tests flaky if account lock semantics differ across environments.
- **Study notes:** For this specific case, likely mostly background fixture; primary assertions should still center on `gshadow` admin field and `group` consistency.

