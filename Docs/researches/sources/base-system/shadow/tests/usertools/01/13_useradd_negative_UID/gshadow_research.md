# Research: sources/base-system/shadow/tests/usertools/01/13_useradd_negative_UID/gshadow

Source group: `group-007294-18d99c61f3c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/01/13_useradd_negative_UID/group`

- **Purpose**: Baseline `/etc/group` fixture for the `useradd` negative-UID test case; establishes pre-existing group namespace and GID map.
- **Important symbols/config**: Canonical system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with fixed numeric GIDs; no member lists populated.
- **Dependencies**: Must stay consistent with `gshadow` entries and with primary GIDs referenced by `passwd`.
- **Integration role**: Input state consumed by test harness before invoking `useradd`; used to verify whether account/group mutations occur correctly under invalid UID input.
- **Risks**: Any mismatch with `gshadow` or drift in expected GIDs can cause false failures unrelated to negative-UID behavior.
- **Study notes**: Includes Debian-like defaults plus `Debian-exim`; broad coverage helps ensure parsing logic handles realistic system group catalogs.

## `sources/base-system/shadow/tests/usertools/01/13_useradd_negative_UID/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for group security metadata in the same negative-UID test setup.
- **Important symbols/config**: Mostly locked group passwords (`*`), with `crontab` and `Debian-exim` using `x`; empty admin/member fields throughout.
- **Dependencies**: One-to-one group-name alignment with `group` file is required for consistent NSS/shadow-tools behavior.
- **Integration role**: Validates that user/group management tools operate with synchronized group databases during failure-path testing.
- **Risks**: Name/order divergence from `group` can trigger parser or consistency errors that mask the intended `useradd` UID-validation assertions.
- **Study notes**: Minimal metadata content isolates UID-negativity behavior from group-admin/member edge cases.

## `sources/base-system/shadow/tests/usertools/01/13_useradd_negative_UID/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture defining existing users before running the negative-UID `useradd` scenario.
- **Important symbols/config**: Standard system/service accounts; key numeric anchors include `root` UID/GID `0`, `nobody` `65534`, and service user `Debian-exim` `102`.
- **Dependencies**: Primary GIDs reference entries in `group`; account lock/login expectations pair with `shadow`.
- **Integration role**: Establishes initial UID/GID occupancy so test can detect whether `useradd` incorrectly accepts negative UID or mutates state.
- **Risks**: Inconsistent UID/GID mappings versus `group` or missing shadow counterparts can produce unrelated account-db validation failures.
- **Study notes**: Shell diversity (`/bin/sh`, `/bin/false`, `/bin/sync`) reflects realistic account types but is not central to UID-negativity logic.

## `sources/base-system/shadow/tests/usertools/01/13_useradd_negative_UID/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture for password-aging and lock state paired with the `passwd` fixture.
- **Important symbols/config**: `root` has hashed password; most system users are locked with `*`; `Debian-exim` uses `!`; aging fields largely `12977/12991:0:99999:7`.
- **Dependencies**: Username set must match `passwd` exactly for shadow-tools consistency checks.
- **Integration role**: Ensures test environment includes complete credential metadata so `useradd` failure-path behavior can be validated without unrelated missing-shadow issues.
- **Risks**: User list mismatch with `passwd` or malformed aging fields may cause early failures, hiding negative-UID validation results.
- **Study notes**: The fixture is intentionally conventional and static; emphasis is structural correctness over password semantics.

