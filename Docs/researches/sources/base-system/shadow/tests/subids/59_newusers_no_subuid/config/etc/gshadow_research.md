# Research: sources/base-system/shadow/tests/subids/59_newusers_no_subuid/config/etc/gshadow

Source group: `group-007211-843f58349400`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a Shadow test case where `newusers` runs without pre-existing subordinate ID mappings.
- **Important symbols/config**:
  - Standard Debian-like system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`).
  - Includes service/test-relevant groups like `shadow` (42), `sudo` (27), `crontab` (101), `Debian-exim` (102).
  - No explicit member lists (4th field empty across entries).
- **Dependencies**:
  - Must align with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by account/group tools in Shadow test harness.
- **Integration role**: Provides deterministic group namespace for user/group creation behavior checks.
- **Risks**:
  - Any mismatch with `passwd`/`gshadow` can cause test failures unrelated to subuid logic.
  - Hardcoded distro-specific IDs may reduce portability if reused outside this fixture context.
- **Study notes**: Verify whether the test asserts exact IDs or only presence/absence of groups.

### `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/config/etc/gshadow`
- **Purpose**: Secure group database companion to `group` for the same fixture.
- **Important symbols/config**:
  - Mostly `*` in password field (locked/no group password).
  - `crontab` and `Debian-exim` use `x` instead of `*`, mirroring specific group-password marker behavior.
  - Admin/member fields are empty for all entries.
- **Dependencies**:
  - Name parity with `/etc/group` is required.
  - Read/updated by Shadow group-management utilities.
- **Integration role**: Ensures group security metadata exists so tests run in a realistic passwd/group/gshadow/shadow set.
- **Risks**:
  - Divergence from `group` can trigger consistency errors.
  - Subtle semantics of `*` vs `x` could affect edge-case behavior in parsers/tools.
- **Study notes**: Check if test logic touches group password markers or just needs syntactic validity.

### `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/config/etc/passwd`
- **Purpose**: Baseline user database fixture for system accounts only.
- **Important symbols/config**:
  - Contains typical system users (`root`, `daemon`, `www-data`, `nobody`, `Debian-exim`).
  - UID/GID mappings are fixed; shells mostly `/bin/sh`, with service-specific shells (`/bin/false` for `Debian-exim`).
  - No regular interactive non-root users pre-created.
- **Dependencies**:
  - Must align with `group` GIDs and `shadow` entries by username.
  - Used by `newusers` and related NSS/account tools during test execution.
- **Integration role**: Starting state from which test operations create/modify users and validate subid behavior.
- **Risks**:
  - Username/GID mismatches vs other files can mask intended test signal.
  - Fixture omits modern distro variations; behavior may differ if test assumes broader account set.
- **Study notes**: Focus on what new account(s) `newusers` adds and whether subuid/subgid should remain absent.

### `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/config/etc/shadow`
- **Purpose**: Password-aging/security companion for `passwd` fixture.
- **Important symbols/config**:
  - `root` has empty password field; most system accounts are `*` (locked), `Debian-exim` is `!`.
  - Common aging values (`lastchg` around 12977/12991, `min=0`, `max=99999`, `warn=7`).
- **Dependencies**:
  - Username parity with `passwd` required.
  - Interpreted by Shadow authentication/account utilities.
- **Integration role**: Completes realistic account database state so `newusers` test runs against valid shadow-enabled environment.
- **Risks**:
  - Security marker differences (`*`, `!`, empty) can influence tool behavior if test indirectly triggers auth checks.
  - Inconsistency with `passwd` breaks fixture integrity.
- **Study notes**: Confirm whether the test exercises password fields at all, or only account creation/subid side effects.

### `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/config/etc/subgid`
- **Purpose**: Explicitly empty subordinate GID mapping file for the “no subuid/subgid” scenario.
- **Important symbols/config**: File exists but contains no mappings.
- **Dependencies**:
  - Read by Shadow subid allocation logic when creating users/groups.
  - Paired with empty `subuid`.
- **Integration role**: Key negative-condition input to validate behavior when no subordinate ID ranges are configured.
- **Risks**:
  - Distinguishing “empty file” vs “missing file” may matter; this fixture tests only the empty-present case.
- **Study notes**: Check expected outcome: no allocation, warning, or hard failure, depending on test assertions.

### `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/config/etc/subuid`
- **Purpose**: Explicitly empty subordinate UID mapping file for the same negative test path.
- **Important symbols/config**: No `<user>:<start>:<count>` entries.
- **Dependencies**:
  - Consumed by `newusers`/subid code paths, together with `subgid`.
- **Integration role**: Central fixture element validating `newusers` behavior without subordinate UID configuration.
- **Risks**:
  - If environment auto-populates subids outside fixture isolation, test intent can be undermined.
- **Study notes**: Inspect harness isolation guarantees (chroot/tmpdir/env overrides) to ensure these empty files are authoritative during test run.

