# Research: sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/config/etc/login.defs

Source group: `group-006696-1ff7b97f02d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/config/etc/group`
- **Purpose:** Baseline group database for this `newusers` failure test fixture.
- **Important symbols/config:** Traditional system groups plus `users:100`, `crontab:101`, `Debian-exim:102`, and `nogroup:65534`.
- **Dependencies:** Must stay aligned with [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/config/etc/gshadow ) and with GID allocation policy in [`login.defs`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/config/etc/login.defs ).
- **Integration role:** Input state consumed by shadow tools (`newusers`/group management) in an isolated test root.
- **Risks:** Any mismatch with `gshadow` or accidental addition/removal of GIDs can change allocator behavior and invalidate expected “no remaining GID” failure semantics.
- **Study notes:** No high GIDs in the configured alloc range are pre-listed here; exhaustion is likely driven by test actions plus tight `GID_MIN/GID_MAX` limits.

### `sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/config/etc/gshadow`
- **Purpose:** Secure group shadow file paired with `group`.
- **Important symbols/config:** Most entries locked with `*`; `crontab` and `Debian-exim` use `x`; empty admin/member lists.
- **Dependencies:** One-to-one line/name correspondence with [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/config/etc/group ).
- **Integration role:** Enables shadow utilities to parse a realistic secure group backend during test execution.
- **Risks:** Divergence from `group` can cause parser or update failures unrelated to the intended GID-exhaustion path.
- **Study notes:** File is intentionally minimal; focus is structural consistency, not group-password behavior.

### `sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/config/etc/login.defs`
- **Purpose:** Core allocator/policy configuration that drives the test condition.
- **Important symbols/config:**
  - `UID_MIN 1000`, `UID_MAX 1002`
  - `GID_MIN 1000`, `GID_MAX 1001` (critical: only two allocatable group IDs)
  - Standard aging/logging defaults (`PASS_MAX_DAYS`, `FAILLOG_ENAB`, etc.)
- **Dependencies:** Read by shadow account/group creation tools during ID selection.
- **Integration role:** Constrains automatic GID assignment so `newusers` can be forced into an out-of-GID error path under this case.
- **Risks:** Any widening of `GID_MAX` or shifting of range semantics will likely make the test stop reproducing the targeted error.
- **Study notes:** This file is the key lever for the test name; it defines scarcity explicitly.

### `sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/config/etc/passwd`
- **Purpose:** Baseline passwd database for users present before test actions.
- **Important symbols/config:** System/service accounts only; includes `nobody` and `Debian-exim`; no normal user entries in 1000+ UID band.
- **Dependencies:** Must correspond with [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/config/etc/shadow ) and indirectly with group ownership expectations.
- **Integration role:** Starting account state used by `newusers` when applying batch updates.
- **Risks:** Inconsistent UID/GID references or malformed shells/homes can trigger unrelated failures.
- **Study notes:** Sparse/non-interactive baseline keeps focus on allocation/error behavior rather than login/user lifecycle edge cases.

### `sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/config/etc/shadow`
- **Purpose:** Password-aging/auth backend corresponding to `passwd`.
- **Important symbols/config:** Mostly locked (`*`), `Debian-exim` disabled (`!`), root has empty hash; standard aging fields present.
- **Dependencies:** Name/order parity with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/config/etc/passwd ).
- **Integration role:** Provides valid shadow context so test failures come from GID allocation logic, not missing auth metadata.
- **Risks:** Desync with `passwd` can produce account parsing/update errors that mask the intended test outcome.
- **Study notes:** This is fixture realism and consistency scaffolding; not the primary source of the targeted error condition.

