# Research: sources/base-system/shadow/tests/subids/67_invalid_subuid_file1/config/etc/gshadow

Source group: `group-007243-5544fd6006e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/67_invalid_subuid_file1/config/etc/group`

- **Purpose**: Fixture group database for a shadow test case (`67_invalid_subuid_file1`), providing a realistic baseline of system groups.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:password_placeholder:GID:members`.
  - Includes common low GIDs (`root:0`, `daemon:1`, etc.) and higher service groups (`www-data:33`, `nogroup:65534`).
  - `crontab` and `Debian-exim` present to match distro-like environment.
- **Dependencies**:
  - Must align with `gshadow` entries by group name.
  - GIDs are referenced by `passwd` users’ primary group IDs.
- **Integration role**: Supplies NSS-like context so subid parsing tests run with plausible account/group state instead of minimal synthetic data.
- **Risks**:
  - Drift vs `gshadow`/`passwd` can cause unrelated test failures (masking subuid-specific behavior).
  - Unused but present groups can obscure what is actually relevant to the failing path.
- **Study notes**: No obvious malformed group lines; likely not the direct failure trigger.

## `sources/base-system/shadow/tests/subids/67_invalid_subuid_file1/config/etc/gshadow`

- **Purpose**: Shadow-group companion file for `group` fixture.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most entries locked (`*`), with `crontab` and `Debian-exim` using `x`.
- **Dependencies**:
  - Name parity with `/etc/group` is expected.
  - Used by tools that validate or load group security metadata.
- **Integration role**: Keeps account DB internally coherent during test execution.
- **Risks**:
  - Any mismatch with `/etc/group` can trigger parser/consistency failures unrelated to subuid logic.
- **Study notes**: Appears structurally valid; supportive fixture only.

## `sources/base-system/shadow/tests/subids/67_invalid_subuid_file1/config/etc/passwd`

- **Purpose**: User account baseline for the test environment.
- **Important symbols/config**:
  - Standard fields: `user:x:UID:GID:gecos:home:shell`.
  - Includes system users plus `root` and service identities (`Debian-exim` with `/bin/false`).
  - `nobody` uses `65534`.
- **Dependencies**:
  - GIDs should exist in `/etc/group`.
  - Password placeholders resolved via `/etc/shadow`.
- **Integration role**: Enables subid handling to run in a full identity context (user exists for `root` owner mapping in `subuid`/`subgid`).
- **Risks**:
  - If `root` missing, subid ownership checks could fail for wrong reason.
  - UID/GID mismatch can create noisy failures.
- **Study notes**: `root` is present and consistent; supports focusing failure on `subuid` content.

## `sources/base-system/shadow/tests/subids/67_invalid_subuid_file1/config/etc/shadow`

- **Purpose**: Password aging/auth metadata paired with `passwd`.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most non-login/system accounts locked (`*`), `Debian-exim` explicitly disabled (`!`), `root` has empty hash in fixture.
- **Dependencies**:
  - Username parity with `/etc/passwd`.
- **Integration role**: Completes standard shadow suite fixture; not directly about subid ranges but stabilizes environment for shadow utilities/tests.
- **Risks**:
  - Missing users vs `passwd` can cause precondition failures.
- **Study notes**: Structurally normal test data; unlikely direct invalid-case source.

## `sources/base-system/shadow/tests/subids/67_invalid_subuid_file1/config/etc/subgid`

- **Purpose**: Valid subordinate GID mapping fixture, likely control/reference next to invalid `subuid`.
- **Important symbols/config**:
  - Line: `root:100000:599990001` (`name:start:count`).
  - Very large count value tests parser handling of large numeric ranges.
- **Dependencies**:
  - `root` must exist in `passwd`.
  - Parsed by subid/subgid management code in shadow tests.
- **Integration role**: Demonstrates that only `subuid` is malformed while `subgid` remains parseable.
- **Risks**:
  - Large range may approach integer-limit edge cases depending on implementation type width.
- **Study notes**: Useful for differential diagnosis: if subgid loads and subuid fails, parser discriminates by file content.

## `sources/base-system/shadow/tests/subids/67_invalid_subuid_file1/config/etc/subuid`

- **Purpose**: Primary negative-test input for this case (`invalid_subuid_file1`).
- **Important symbols/config**:
  - First line is malformed: `root::5000` (missing `start` field between colons).
  - Second line is valid: `root:200000:10000`.
- **Dependencies**:
  - `root` identity from `passwd`.
  - Consumed by subuid parser/validator under test.
- **Integration role**: Forces invalid-file behavior while retaining at least one valid entry, likely testing strict parse/reject semantics vs partial acceptance.
- **Risks**:
  - Behavior ambiguity in implementations (fail-fast whole file vs skip bad line) can create portability/test-fragility issues.
  - Duplicate owner entries plus one malformed line may expose ordering-dependent bugs.
- **Study notes**:
  - This is the key fault injector in the group.
  - Expected research focus: exact parser policy on empty numeric field and mixed-validity files.

