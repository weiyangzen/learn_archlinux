# Research: sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/config/etc/login.defs

Source group: `group-007027-09a87b683cec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the test environment.
- **Important symbols/config**: Standard system groups (`root`, `daemon`, `users`, `nogroup`, etc.) with stable GIDs.
- **Dependencies**: Must stay consistent with `/etc/gshadow` and with primary/secondary GIDs referenced by `/etc/passwd`.
- **Integration role**: Lets `useradd` run in a realistic NSS-like local-files setup while the test focuses on subordinate ID handling.
- **Risks**: Any mismatch with `/etc/gshadow` or changed GIDs can create unrelated failures that mask the subuid-config validation being tested.
- **Study notes**: This file is mostly control data; it is not the invalid condition target.

## `sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/config/etc/gshadow`
- **Purpose**: Companion secure group database for the same fixture.
- **Important symbols/config**: Group entries mirror `/etc/group`; passwords mostly locked (`*`), with some `x` placeholders.
- **Dependencies**: Entry names/order should align with `/etc/group`.
- **Integration role**: Ensures group DB completeness so test behavior is driven by `login.defs` subuid parameters, not group parsing issues.
- **Risks**: Divergence from `/etc/group` can trigger group-database errors unrelated to subuid/subgid allocation.
- **Study notes**: Treated as structural support for account-management command execution in the test harness.

## `sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/config/etc/login.defs`
- **Purpose**: Primary configuration driver for `useradd` behavior in this case.
- **Important symbols/config**:
  - `UID_MIN 1000`, `UID_MAX 60000` for regular account UID allocation.
  - `SUB_UID_MIN 100000`
  - `SUB_UID_MAX 600100000`
  - `SUB_UID_COUNT 600100000`
  - `SUB_GID_*` values are commented out.
- **Dependencies**: Consumed by shadow tools (`useradd`, etc.) during account/subordinate-ID setup; interacts with empty `/etc/subuid` and `/etc/subgid`.
- **Integration role**: Encodes the intentionally bad subordinate UID policy for the test `13_useradd_invalid_subuid_configuration2`.
- **Risks**:
  - `SUB_UID_COUNT` appears too large for the configured range (`SUB_UID_MAX - SUB_UID_MIN + 1`), which should trigger validation failure/error paths.
  - Extremely large values also stress integer/range-check logic.
- **Study notes**: This is the key file to inspect when understanding expected failure semantics for the test.

## `sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/config/etc/passwd`
- **Purpose**: Baseline account database fixture.
- **Important symbols/config**: Only system/service accounts present; no normal users in `UID_MIN..UID_MAX` range.
- **Dependencies**: Must align with `/etc/shadow` usernames and `/etc/group` primary GIDs.
- **Integration role**: Provides clean starting state for adding a new user and observing subuid allocation/config validation.
- **Risks**: Any account inconsistency can cause `useradd` failure before subordinate-ID logic is reached.
- **Study notes**: Absence of regular users helps isolate subuid configuration behavior.

## `sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/config/etc/shadow`
- **Purpose**: Secure password/aging database matching the passwd fixture.
- **Important symbols/config**: Locked service accounts (`*`/`!`), root with empty password field, standard aging fields.
- **Dependencies**: Username parity with `/etc/passwd`.
- **Integration role**: Completes required auth/account files so test execution path reaches subid handling.
- **Risks**: Mismatch with `/etc/passwd` would introduce unrelated account-db errors.
- **Study notes**: Not central to subuid invalidity; mostly environment realism and parser satisfaction.

## `sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/config/etc/subgid`
- **Purpose**: Subordinate GID mapping file fixture.
- **Important symbols/config**: Empty file.
- **Dependencies**: Would normally be used with `SUB_GID_*` settings, but those are commented out in `login.defs`.
- **Integration role**: Confirms test is not pre-seeded with subordinate group ranges.
- **Risks**: If test unexpectedly depends on subgid allocation defaults, emptiness can alter behavior; here it appears intentional and secondary.
- **Study notes**: Supports isolation of subuid configuration failure from subgid state.

## `sources/base-system/shadow/tests/subids/13_useradd_invalid_subuid_configuration2/config/etc/subuid`
- **Purpose**: Subordinate UID mapping file fixture.
- **Important symbols/config**: Empty file.
- **Dependencies**: Directly tied to `SUB_UID_*` policy in `login.defs` and `useradd` subordinate UID assignment.
- **Integration role**: Forces allocator/config validator to operate from an empty mapping state, making config-invalid behavior easier to attribute.
- **Risks**: None by itself; main risk is misinterpreting failures as “no existing ranges” rather than invalid configured range/count.
- **Study notes**: Combined with the oversized `SUB_UID_COUNT`, this file helps expose pure configuration-validation logic.

