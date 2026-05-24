# Research: sources/base-system/shadow/tests/usertools/01/17_useradd_create_homedir/gshadow

Source group: `group-007299-e6aedc85e68d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `group` (`.../17_useradd_create_homedir/group`)
- **Purpose**: Fixture for `/etc/group` state used by the `useradd create homedir` test scenario.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.) with fixed GIDs.
  - `test1:x:1000:` indicates the new per-user primary group exists with GID `1000`.
- **Dependencies**:
  - Must align with `passwd` (`test1` has primary GID `1000`).
  - Group names should match `gshadow`.
- **Integration role**: Validates that `useradd` (or test setup) creates the matching primary group entry when creating user `test1`.
- **Risks**:
  - Hardcoded distro-like group set/GIDs can be brittle across environments.
  - Missing or mismatched `test1` group would break account consistency checks.
- **Study notes**: Cross-check one-to-one group name/GID consistency with `passwd` and `gshadow` before interpreting test failures.

### `gshadow` (`.../17_useradd_create_homedir/gshadow`)
- **Purpose**: Fixture for `/etc/gshadow` paired with the `group` fixture.
- **Important symbols/config**:
  - Mostly locked group passwords (`*`), some `x`, and `test1:!::` for locked/disabled group password.
- **Dependencies**:
  - Must contain same group names as `group` in compatible order/content.
- **Integration role**: Ensures shadow-group metadata exists for all groups, including newly introduced `test1`.
- **Risks**:
  - Divergence from `group` can cause tool behavior differences or parse/validation failures.
  - Mixed `*` vs `x` semantics may depend on parser expectations.
- **Study notes**: Treat `group` + `gshadow` as a coupled dataset; verify synchronization first when diagnosing test issues.

### `passwd` (`.../17_useradd_create_homedir/passwd`)
- **Purpose**: Fixture for `/etc/passwd` showing account metadata after/for the test.
- **Important symbols/config**:
  - `test1:x:1000:1000::/home/test1:/bin/sh` is the key test account.
  - Home directory is explicitly `/home/test1`, matching test name intent (“create_homedir”).
- **Dependencies**:
  - Username must exist in `shadow`.
  - Primary GID `1000` must exist in `group`/`gshadow`.
- **Integration role**: Core verification target for `useradd` behavior: UID/GID assignment and home path configuration.
- **Risks**:
  - If home path/shell defaults differ by config (`/etc/default/useradd`, login.defs), fixture assumptions may fail.
  - Static UID/GID choices can collide in broader test matrices.
- **Study notes**: For this scenario, prioritize validating `test1` line fields (name, UID/GID, home, shell) over legacy system accounts.

### `shadow` (`.../17_useradd_create_homedir/shadow`)
- **Purpose**: Fixture for `/etc/shadow` password-aging state corresponding to `passwd`.
- **Important symbols/config**:
  - `test1:!:@TODAY@:0:99999:7:::` is the key line.
  - `@TODAY@` is a placeholder token, likely substituted during test execution to make date checks deterministic.
  - `!` indicates locked password by default for `test1`.
- **Dependencies**:
  - Must include every account present in `passwd` (notably `test1`).
  - Date/token handling depends on test harness preprocessing.
- **Integration role**: Verifies account creation side effects in shadow aging fields, especially creation-day semantics.
- **Risks**:
  - Token substitution failure (`@TODAY@` unresolved) will cause false negatives.
  - Timezone/date-boundary issues can affect day-number expectations.
- **Study notes**: Confirm where `@TODAY@` is expanded and what epoch/day calculation is used before debugging aging-related assertions.

