# Research: sources/base-system/shadow/tests/usertools/usermod/23_usermod-e_date/config/etc/gshadow

Source group: `group-008103-0972d92501b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/23_usermod-e_date/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `usermod -e` (account expiration date) test scenario; defines primary group IDs and supplementary memberships before mutation/checks.
- **Important symbols/config:** Standard system groups plus test principals (`foo:x:1000:` and memberships like `adm`, `lp`, `fax`, `floppy`, `users` including `foo`). GIDs align with Debian-like defaults.
- **Dependencies:** Parsed alongside `/etc/passwd` (UID↔GID mapping) and `/etc/gshadow` (group admin/member secure metadata).
- **Integration role:** Lets the test verify that changing user expiration should not unintentionally alter group database state.
- **Risks/edge cases:** Potential divergence with `gshadow` membership/admin fields can cause validation failures in strict tools; test harness may rely on this exact static layout.
- **Study notes:** Track `foo` as the focal account and compare membership consistency with `gshadow` during result analysis.

### `sources/base-system/shadow/tests/usertools/usermod/23_usermod-e_date/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture (`/etc/gshadow`) paired with `group` for the same `usermod -e` test.
- **Important symbols/config:** Most entries use locked password marker `*`; notable explicit `x` for `crontab` and `Debian-exim`; admin/member fields include `foo` in selected groups (`tty`, `fax`, `cdrom`, `floppy` patterns).
- **Dependencies:** Must correspond structurally to `/etc/group` (same group names/order) and is consumed by shadow-utils group-handling routines.
- **Integration role:** Ensures `usermod` path touching account expiry does not corrupt or unexpectedly rewrite gshadow entries.
- **Risks/edge cases:** Some admin/member assignments differ from `/etc/group` semantics (intentional or legacy-style), which can expose synchronization logic bugs.
- **Study notes:** When reviewing failures, check whether differences are expected fixture design or unintended tool side effects.

### `sources/base-system/shadow/tests/usertools/usermod/23_usermod-e_date/config/etc/passwd`
- **Purpose:** Primary account database fixture for test initialization.
- **Important symbols/config:** Test user `foo:x:1000:1000::/home/foo:/bin/false`; system/service users retained with typical low UIDs; `nobody` at `65534`.
- **Dependencies:** Cross-referenced by `/etc/group` for primary GIDs and by `/etc/shadow` for password/aging/expiry fields.
- **Integration role:** Provides identity records that `usermod` targets; specifically anchors which account receives expiration-date updates.
- **Risks/edge cases:** Non-login shells (`/bin/false`) for service/test users can mask login-related behaviors; missing comment fields are intentional but reduce human readability.
- **Study notes:** Focus on `foo` UID/GID/home/shell invariants before and after `usermod -e`; expiry changes should be reflected in `shadow`, not here.

### `sources/base-system/shadow/tests/usertools/usermod/23_usermod-e_date/config/etc/shadow`
- **Purpose:** Credential and aging fixture where `usermod -e` effects are expected to materialize.
- **Important symbols/config:** `foo:blahblah:12977:0:99999:7:::` provides mutable account-aging record; service accounts mostly locked (`*` or `!`); field layout follows `login(5)` shadow format.
- **Dependencies:** Tied to `/etc/passwd` usernames; interpreted by shadow-utils for expiration/aging updates.
- **Integration role:** Primary assertion target for the test case: expiration-date (`expire` field, 8th column) should change deterministically for `foo`.
- **Risks/edge cases:** Placeholder password/hash values and historical day counters (e.g., `12977`, `12991`) are fixture-era specific; date math assumptions can break if test logic mishandles epoch-day conversions.
- **Study notes:** Validate which shadow column `-e` mutates and confirm only intended user/field changes; watch for off-by-one day behavior in conversion logic.

