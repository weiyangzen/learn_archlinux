# Research: sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/config/etc/gshadow

Source group: `group-006063-9fedfd418538`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `groupadd` test case targeting invalid `-K` handling; provides deterministic pre-state before command execution.
- **Important symbols/config**:
  - Standard group record format: `name:x:GID:members`.
  - Includes low/system GIDs (`0..102`) plus `users` (`100`) and `nogroup` (`65534`).
  - No populated member lists (all trailing fields empty), reducing side effects from membership parsing.
- **Dependencies**:
  - Must stay consistent with matching entries in fixture [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/config/etc/gshadow ).
  - Consumed by `groupadd`/libshadow account database logic in test harness.
- **Integration role**: Serves as authoritative group namespace and occupied GIDs so the test can isolate `-K` validation behavior from unrelated allocation/membership behavior.
- **Risks**:
  - Any mismatch with `gshadow` can cause failures unrelated to `-K` option parsing.
  - Presence/absence of specific GIDs may affect fallback group-ID selection paths in nearby tests if reused.
- **Study notes**: Fixture resembles Debian-style defaults; useful for testing real-world compatibility rather than minimal synthetic data.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture corresponding to `/etc/group` for the same invalid `-K` test scenario.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (no direct password login); `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty throughout.
- **Dependencies**:
  - One-to-one name alignment with fixture [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/config/etc/group ) is required.
  - Parsed by shadow utilities when validating/updating group metadata.
- **Integration role**: Ensures test environment includes both public and secure group databases, matching real shadow-enabled systems.
- **Risks**:
  - Drift from `/etc/group` may trigger integrity-check or update-path errors, masking intended invalid-`-K` assertion.
  - The meaning of `x` vs `*` can influence code paths if password-related checks are exercised.
- **Study notes**: Empty admin/member lists simplify behavior and keep focus on option validation, not privilege delegation.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/config/etc/passwd`
- **Purpose**: Baseline `/etc/passwd` fixture supplying user-to-primary-group mappings for the test sandbox.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:gecos:home:shell`.
  - Includes system/service accounts (`daemon`, `www-data`, `Debian-exim`) and `nobody` (`65534`).
  - Primary GIDs line up with groups in fixture `/etc/group`.
- **Dependencies**:
  - Should be coherent with fixture [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/config/etc/shadow ) for account existence.
  - Group IDs should exist in fixture `/etc/group` to avoid unrelated NSS/account validation noise.
- **Integration role**: Provides realistic account database context so group-management tools run under expected system invariants.
- **Risks**:
  - UID/GID inconsistencies against `/etc/group` can create false negatives/positives in tests.
  - Service-account shell/home values are distro-specific; portability assumptions should be explicit.
- **Study notes**: Fixture intentionally includes non-login accounts and mixed shells (`/bin/sh`, `/bin/false`) to mirror production-like system files.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/14_groupadd_invalid_-K_option/config/etc/shadow`
- **Purpose**: Secure password-aging fixture paired with `/etc/passwd` for complete shadow-account test state.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most entries are locked (`*`), `Debian-exim` uses `!`, root has an explicit hash.
  - Aging defaults mostly `0:99999:7`, with `lastchg` values around `12977`/`12991`.
- **Dependencies**:
  - Username set must match fixture `/etc/passwd`.
  - Read by shadow tools that may sanity-check account DBs during group operations.
- **Integration role**: Prevents missing-shadow edge cases from interfering with the `groupadd -K` invalid-option test objective.
- **Risks**:
  - If username alignment with `/etc/passwd` breaks, tool behavior may fail before reaching option-validation logic.
  - Historical/weak-looking hash formats are acceptable in fixtures but should never be reused outside tests.
- **Study notes**: Locked/service account patterns help keep authentication paths inert; this keeps group-tool tests focused on configuration parsing and DB updates.

