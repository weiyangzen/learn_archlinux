# Research: sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/data/gshadow

Source group: `group-007880-baa1582e6d79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/data/group`
- **Purpose**: Fixture for `/etc/group` state before running test `46_useradd-G_UID_duplicate`.
- **Important symbols/config**: Standard `name:passwd:GID:members` entries; notable custom row is `foo:x:1000:`. Several groups include member `foo` (`bin`, `adm`, `man`, `cdrom`), which exercises supplementary-group handling.
- **Dependencies**: Must stay consistent with `gshadow` (same group names/order expected by many parsers) and with `passwd` primary GIDs.
- **Integration role**: Establishes an existing GID/user namespace where `foo` already owns GID `1000`, shaping duplicate-ID test conditions.
- **Risks**: Any mismatch with `gshadow` or missing expected groups can cause false failures unrelated to UID-duplicate logic.
- **Study notes**: Confirm whether test expects `-G` behavior to preserve/merge memberships when UID duplication is attempted.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/data/gshadow`
- **Purpose**: Fixture for `/etc/gshadow` paired with the `group` file.
- **Important symbols/config**: Format `name:passwd:admins:members`; mostly `*` locked group passwords; `foo:!::` marks disabled group password for `foo`.
- **Dependencies**: Must mirror `group` entries one-to-one; tools like `gpasswd`/shadow utilities rely on synchronized group databases.
- **Integration role**: Provides secure-group metadata so `useradd` test runs against realistic shadow-group state, not just plain `/etc/group`.
- **Risks**: Drift from `group` (missing/extra names) can trigger parser or consistency errors before target behavior is exercised.
- **Study notes**: Check whether this test path touches gshadow updates directly or only validates that no unintended edits happen on failure.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/data/passwd`
- **Purpose**: Fixture for `/etc/passwd` user database.
- **Important symbols/config**: Standard `name:x:UID:GID:gecos:home:shell`; key row is `foo:x:1000:1000::/tmp/foo:/bin/foobar` (existing UID/GID 1000). Includes common system/service users and `nobody`.
- **Dependencies**: Coupled to `shadow` by username and to `group` by primary GID values.
- **Integration role**: Creates pre-existing UID `1000`, central to duplicate-UID scenario targeted by this test case.
- **Risks**: Nonstandard shell `/bin/foobar` could affect tests if shell validation is enabled; UID/GID mismatches across files would mask intended assertions.
- **Study notes**: Verify test driver’s `useradd` flags (`-u`, possibly `-o`, and `-G`) to determine whether failure is expected at UID check stage or later.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/46_useradd-G_UID_duplicate/data/shadow`
- **Purpose**: Fixture for `/etc/shadow` password-aging/auth state.
- **Important symbols/config**: Format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; service accounts mostly `*`/`!`; `foo:!:@TODAY@:0:99999:7:12:13849:` uses templated `@TODAY@`.
- **Dependencies**: Username alignment with `passwd` is required; test harness must substitute `@TODAY@` before execution.
- **Integration role**: Supplies realistic aging metadata while keeping `foo` locked, ensuring auth details don’t interfere with UID-duplicate logic.
- **Risks**: If `@TODAY@` is not expanded, parsing/semantic checks may fail; inconsistent lock markers across accounts can change behavior in strict modes.
- **Study notes**: Confirm templating step in harness and whether test assertions include “no shadow mutation on failed useradd” behavior.

