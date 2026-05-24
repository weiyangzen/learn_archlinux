# Research: sources/base-system/shadow/tests/grouptools/groupmod/36_groupmod_set_password_group_with_shadow_pwd_no_gshadow_group/config/etc/login.defs

Source group: `group-006294-e82180e20dd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Primary group database fixture for `groupmod` test case `36_groupmod_set_password_group_with_shadow_pwd_no_gshadow_group`.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:`. The `x` in field 2 indicates shadowed group password (expected in `/etc/gshadow`), but `foo` is intentionally missing there.
- **Dependencies:** Must be interpreted together with `/etc/gshadow`; GID/name consistency also relates to `/etc/passwd` primary group IDs.
- **Integration role:** Provides the inconsistent state under test: group exists in `/etc/group` with shadow marker but no matching gshadow entry.
- **Risks:** Real tools may treat this as database corruption/inconsistency; behavior can vary (fallback, error, or repair path).
- **Study notes:** Focus on how `groupmod -p` updates `foo` when password storage is ambiguous (shadow marker present, shadow record absent).

### `config/etc/gshadow`
- **Purpose:** Shadow group database fixture for the same test.
- **Important symbols/config:** Contains many system groups with `*` or `x` password fields, but **no `foo` entry**.
- **Dependencies:** Paired with `/etc/group`; each shadowed group in `/etc/group` normally needs a matching `/etc/gshadow` row.
- **Integration role:** Drives the negative/inconsistent condition explicitly required by this test scenario.
- **Risks:** Missing entry can trigger error paths or fallback to `/etc/group` password field depending on implementation.
- **Study notes:** Compare pre/post test outputs to see whether the tool creates `foo` in gshadow, edits `/etc/group`, or refuses operation.

### `config/etc/login.defs`
- **Purpose:** Global shadow-suite defaults included in fixture environment.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000`, `SYSLOG_SG_ENAB yes`, password-aging defaults, and standard Debian-style login settings.
- **Dependencies:** Read by shadow utilities for policy/default behavior; not all keys are used by `groupmod -p`, but file stabilizes test environment.
- **Integration role:** Prevents host-environment leakage by supplying deterministic policy/config during test execution.
- **Risks:** If parser behavior changes, unrelated defaults could influence logging/warnings and make assertions brittle.
- **Study notes:** For this case, group password update logic matters more than account-aging settings; still verify no unexpected dependency on `login.defs`.

### `config/etc/passwd`
- **Purpose:** User account database fixture to provide a realistic base system context.
- **Important symbols/config:** System users only; no regular user matching group `foo`. `Debian-exim` user/group present.
- **Dependencies:** Cross-checks with `/etc/group` for primary/supplementary group semantics.
- **Integration role:** Supports tool initialization and consistency checks while keeping focus on group database behavior.
- **Risks:** Minor mismatch risk if tools enforce strict user/group referential assumptions in certain code paths.
- **Study notes:** Not central to password-setting test, but useful to confirm no side effects on user records.

### `config/etc/shadow`
- **Purpose:** Shadow password database fixture for user accounts.
- **Important symbols/config:** Typical locked/system entries (`*`, `!`) and one hashed root password; standard aging fields.
- **Dependencies:** Paired with `/etc/passwd`; largely orthogonal to group password storage (`/etc/group` + `/etc/gshadow`).
- **Integration role:** Completes a full `/etc` snapshot so shadow tools run in a normal-like environment.
- **Risks:** Contains real-looking hash material; should remain test-only and never reused in live systems.
- **Study notes:** Relevant mainly as environmental completeness; this case’s core logic is group password handling, not user shadow state.

