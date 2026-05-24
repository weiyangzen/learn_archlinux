# Research: sources/base-system/shadow/tests/grouptools/gpasswd/52_gpasswd_change_admin_list/config/etc/gshadow

Source group: `group-005943-405624c5d403`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/52_gpasswd_change_admin_list/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for test `52_gpasswd_change_admin_list`; defines the visible group database before `gpasswd` mutates admin/member data.
- **Important symbols/configuration**:
  - `users:x:100:root` is the key target group (member list currently only `root`).
  - `foo:x:1000:` exists as a normal group likely tied to test user `foo`.
  - Wide set of system groups (Debian-like baseline) ensures realistic parsing/lookup behavior.
- **Dependencies**: Consumed together with `gshadow`, `passwd`, and `shadow`; group/member resolution depends on usernames existing in `/etc/passwd`.
- **Integration role**: Public group membership source that should stay in sync with the member field in `gshadow` after `gpasswd` operations.
- **Risks**:
  - Divergence risk if `gpasswd` updates only `gshadow` admins but unexpectedly rewrites members in `group`.
  - Some groups reference users not present in this fixture’s `passwd` subset (normal for system fixtures, but can affect strict validation paths).
- **Study notes**: For this case, track before/after state of `users` line in both `group` and `gshadow` to verify admin-list-only changes.

### `sources/base-system/shadow/tests/grouptools/gpasswd/52_gpasswd_change_admin_list/config/etc/gshadow`

- **Purpose**: Authoritative secure group metadata fixture; primary file `gpasswd` edits when changing admin lists.
- **Important symbols/configuration**:
  - `users:*:foo,bin:root` is the focal line:
    - password field `*` (no group password login),
    - **admins** = `foo,bin`,
    - **members** = `root`.
  - Most other groups are `*::` (no admins/members), acting as noise-realistic context.
- **Dependencies**:
  - Admin/member names should resolve in `/etc/passwd` (`foo`, `bin`, `root` are present).
  - Must correspond to `group` entry for members (`users` has member `root` there too).
- **Integration role**: Direct mutation target for `gpasswd -A ...`; test likely verifies admin list replacement behavior and preservation of other fields.
- **Risks**:
  - Parser edge behavior around mixed password markers (`*` and some `x` entries like `crontab`, `Debian-exim`).
  - Accidental overwrite of member field while editing admins.
- **Study notes**: Validate that only field 3 (admins) changes for `users`; fields 2 and 4 should remain stable unless explicitly intended.

### `sources/base-system/shadow/tests/grouptools/gpasswd/52_gpasswd_change_admin_list/config/etc/passwd`

- **Purpose**: User identity fixture backing name validation for group/gshadow operations.
- **Important symbols/configuration**:
  - Includes `root`, `bin`, and `foo` required by the key `gshadow` admin/member tuple.
  - `foo:x:1000:1000:::/bin/false` gives a non-login test user tied to group id `1000`.
  - Mostly service/system accounts reflect realistic distro layout.
- **Dependencies**:
  - Used with `shadow` for authentication state, though this test is group-admin focused.
  - Name existence checks from `gpasswd` and NSS-style resolution paths rely on this file.
- **Integration role**: Prevents false negatives in admin assignment by ensuring referenced principals exist.
- **Risks**:
  - If test mutates admins to nonexistent users, behavior may differ by strictness settings/build options.
- **Study notes**: Confirm all admins/members used in expected outputs remain resolvable in this fixture.

### `sources/base-system/shadow/tests/grouptools/gpasswd/52_gpasswd_change_admin_list/config/etc/shadow`

- **Purpose**: Password aging/lock fixture accompanying `passwd`; mostly inert for group-admin tests but needed for complete account database.
- **Important symbols/configuration**:
  - `root` has a real hash; most accounts are locked (`*` or `!`), including `foo:!`.
  - Consistent aging fields (`12977/12991`, `0:99999:7`) indicate static deterministic test data.
- **Dependencies**:
  - Paired with `/etc/passwd`; account lock state may affect auth-required paths if test invokes privileged operations under simulated login checks.
- **Integration role**: Ensures account files are internally coherent so group-tool tests run in a realistic mini-root without unrelated account parsing failures.
- **Risks**:
  - Minimal for this specific case; primary risk is incidental failure if tooling unexpectedly enforces shadow consistency beyond group admin updates.
- **Study notes**: Treat as supporting fixture; likely unchanged by `gpasswd` in this test scenario.

