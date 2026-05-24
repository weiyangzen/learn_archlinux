# Research: sources/base-system/shadow/tests/newusers/17_create_user_pid-already-used/config/etc/gshadow

Source group: `group-006663-2bfc8ec135dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/17_create_user_pid-already-used/config/etc/group`
- Purpose: Baseline `/etc/group` fixture for a `newusers` test case (`17_create_user_pid-already-used`), defining pre-existing group state before test execution.
- Important symbols/configuration: Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus test-relevant custom group `bar:x:1042:`; explicit GID map is the key data.
- Dependencies: Must stay consistent with `/etc/gshadow` for group names and with `/etc/passwd` for users’ primary GIDs (notably `Debian-exim:102`, `bar:1042`).
- Integration role: Provides the authoritative group database that `newusers` and shadow tools read/lock/update during account creation flows.
- Risks: Any drift vs `gshadow`/`passwd` can cause parser or account-management failures; reusing GID `1042` unexpectedly could alter test behavior.
- Study notes: Track whether the test expects new group creation or reuse; `bar` likely acts as a collision/control entry.

### FILE: `sources/base-system/shadow/tests/newusers/17_create_user_pid-already-used/config/etc/gshadow`
- Purpose: Secure-group counterpart fixture to `/etc/group`.
- Important symbols/configuration: One line per group, mostly `*` (no usable group password), while `crontab`, `Debian-exim`, `bar` use `x`; no explicit admins/members listed.
- Dependencies: Name-level 1:1 alignment with `/etc/group` is required for valid shadow group state.
- Integration role: Ensures shadow-suite tooling sees a complete gshadow database during `newusers` operations.
- Risks: Missing/mismatched entries vs `/etc/group` can trigger maintenance warnings or write failures in group-management paths.
- Study notes: In this fixture, membership is not the focus; structural completeness and parsability are.

### FILE: `sources/base-system/shadow/tests/newusers/17_create_user_pid-already-used/config/etc/passwd`
- Purpose: Baseline `/etc/passwd` user database for the test environment.
- Important symbols/configuration: Standard service users plus `Debian-exim` and custom `bar:x:1042:1042::/:/bin/false`; UID/GID assignments are central.
- Dependencies: Must match `/etc/shadow` entries by username and `/etc/group` by primary GID.
- Integration role: Input state for `newusers` create/update logic, including collision checks on existing names/IDs.
- Risks: Inconsistent UID/GID or missing peer records in shadow/group files can invalidate test setup; shells like `/bin/false` indicate non-login service accounts and should remain intentional.
- Study notes: `bar` appears to be the explicit non-system test principal (high UID/GID), likely used to validate behavior around existing identities.

### FILE: `sources/base-system/shadow/tests/newusers/17_create_user_pid-already-used/config/etc/shadow`
- Purpose: Baseline `/etc/shadow` credentials/aging fixture paired with `/etc/passwd`.
- Important symbols/configuration: `root` has empty password field; most service users are `*`-locked; `Debian-exim` and `bar` are `!`-locked; common aging tuple `12977:0:99999:7`.
- Dependencies: Requires exact username alignment with `/etc/passwd`.
- Integration role: Provides authentication/aging state that shadow tools preserve or mutate when processing `newusers` inputs.
- Risks: Empty `root` password is insecure in real systems but acceptable in isolated tests; any missing shadow row for a passwd user can break account operations.
- Study notes: Lock markers (`*` vs `!`) may matter if the test asserts unchanged auth state after a failed/contended `newusers` run.

