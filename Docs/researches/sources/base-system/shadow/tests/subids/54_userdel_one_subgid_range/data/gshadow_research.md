# Research: sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/data/gshadow

Source group: `group-007193-9fdf220fdb75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/data/group`

- **Purpose**: Baseline `/etc/group` fixture for a Shadow test case under `userdel` + subordinate IDs (`subids`).
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `bin`, ...), mostly low GIDs.
  - `nogroup:x:65534:` sentinel-style high GID.
  - A few explicit admin memberships (for example `sys` and `adm` include `root`).
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - GIDs should align with primary GIDs referenced in `passwd`.
- **Integration role**:
  - Provides group database state the test harness loads before running `userdel` behavior checks.
- **Risks**:
  - If group names diverge from `gshadow`, test failures may reflect fixture corruption rather than `userdel` logic.
  - Hidden coupling to distro-like defaults can make tests brittle if parser expectations change.
- **Study notes**:
  - No obvious test-specific custom group; fixture looks like near-stock Debian-style system state.

### FILE: `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/data/gshadow`

- **Purpose**: Baseline `/etc/gshadow` companion fixture for secure group metadata.
- **Important symbols/config**:
  - Most entries use `*` in password field (locked/unset group passwords).
  - `crontab` and `Debian-exim` use `x` marker instead of `*`, matching historical shadow/group conventions.
  - `sys` and `adm` list `root` as member.
- **Dependencies**:
  - Group name set should mirror `group` exactly.
  - Membership/admin fields should remain compatible with `group` memberships where relevant.
- **Integration role**:
  - Ensures `userdel` operations are validated against both public and shadow group databases.
- **Risks**:
  - Mismatch with `group` can trigger unrelated integrity errors.
  - Parser behavior around `*` vs `x` may vary if tests assume one canonical marker.
- **Study notes**:
  - This file appears intentionally conservative (minimal admins/members), reducing side effects during deletion tests.

### FILE: `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/data/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture defining users available before test execution.
- **Important symbols/config**:
  - Only system/service accounts plus `root`; no regular human user entry present.
  - `nobody` uses UID/GID `65534`.
  - `Debian-exim` shell is `/bin/false`, consistent with non-login service account.
- **Dependencies**:
  - Usernames must align with `shadow` entries.
  - Primary GIDs must exist in `group`.
- **Integration role**:
  - Supplies account metadata for `userdel` target resolution and account database consistency checks.
- **Risks**:
  - Since no explicit non-system test user is shown here, target user for `userdel` may be injected elsewhere; missing that context can mislead analysis.
  - UID/GID drift across fixtures can produce false-negative test outcomes.
- **Study notes**:
  - Fixture strongly resembles a minimal Debian passwd snapshot used to simulate realistic system deletion behavior.

### FILE: `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/data/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture for password aging/lock state.
- **Important symbols/config**:
  - `root` has hashed password (`$1$...`, MD5-crypt format).
  - Most service accounts use `*` (non-login/disabled auth).
  - `Debian-exim` uses `!` (explicitly locked).
  - Aging fields mostly `12977:0:99999:7`.
- **Dependencies**:
  - Username set should match `passwd`.
  - Auth-state semantics may be relevant if `userdel` path checks account status before deletion.
- **Integration role**:
  - Completes account database quartet so test can execute with realistic NSS/shadow consistency.
- **Risks**:
  - Legacy hash format for `root` could interact with strict policy checks in newer tooling, though likely irrelevant for deletion tests.
  - Any username mismatch with `passwd` can short-circuit intended test path.
- **Study notes**:
  - Uniform aging values imply focus is not password policy; fixture is mainly structural for account presence.

### FILE: `sources/base-system/shadow/tests/subids/54_userdel_one_subgid_range/data/subgid`

- **Purpose**: Subordinate GID allocation fixture (`/etc/subgid`) for subid-related `userdel` behavior.
- **Important symbols/config**:
  - File is empty (no subordinate GID ranges declared in this snapshot).
- **Dependencies**:
  - `userdel` subid cleanup logic likely reads this file; behavior with empty input is part of coverage.
- **Integration role**:
  - Establishes “no existing subgid mappings” baseline, or a pre-step state before range insertion in another phase.
- **Risks**:
  - Path name suggests “one subgid range,” but this file currently has none; the range may be created during test steps not shown here.
  - Misreading this as final-state data could lead to incorrect conclusions about intended assertions.
- **Study notes**:
  - Key follow-up is to inspect the test driver/expected outputs to see when and where the single range is introduced and removed.

