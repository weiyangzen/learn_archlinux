# Research: sources/base-system/shadow/tests/usertools/01/12_usermod_change_gid_number/gshadow

Source group: `group-007293-f4d36dcca810`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/01/12_usermod_change_gid_number/group`
- Purpose: Baseline `/etc/group` fixture for a `usermod` test focused on changing a user’s GID by numeric value.
- Important symbols/configuration: Standard system groups plus `test1:x:1000:` (user-private-style group); `daemon` has GID `1`, which matches `test1`’s primary GID in `passwd`.
- Dependencies: Must stay numerically consistent with `passwd` primary GID fields and `gshadow` group names.
- Integration role: Provides group-name↔GID resolution input when `usermod` is asked to switch primary group by number.
- Risks: If group IDs drift from `passwd`, test assertions can fail for the wrong reason; duplicate/missing group IDs would change lookup behavior.
- Study notes: The interesting setup is `test1` account using GID `1` while a separate `test1` group exists at GID `1000`, a common edge case for primary-group changes.

### FILE: `sources/base-system/shadow/tests/usertools/01/12_usermod_change_gid_number/gshadow`
- Purpose: Baseline `/etc/gshadow` fixture aligned with the `group` file for shadow-group metadata.
- Important symbols/configuration: Same group-name set as `group`; most entries use `*`; `test1:!::` indicates locked/disabled group password.
- Dependencies: Name alignment with `group` is critical; tooling may expect one-to-one entries.
- Integration role: Ensures group database is complete during test execution so updates/reads don’t fail due to missing shadow-group state.
- Risks: Name mismatches vs `group` can cause parser or update-path failures unrelated to GID-change logic.
- Study notes: Numeric GIDs are not stored here; this file mainly validates structural completeness of group-shadow records.

### FILE: `sources/base-system/shadow/tests/usertools/01/12_usermod_change_gid_number/passwd`
- Purpose: Baseline `/etc/passwd` fixture containing the target user state before `usermod` runs.
- Important symbols/configuration: `test1:x:1000:1::/home/test1:/bin/sh` is key (UID 1000, primary GID 1). `daemon` group in `group` owns GID 1.
- Dependencies: Primary GID values depend on `group` numeric map; usernames should align with `shadow` entries.
- Integration role: Primary source for checking whether `usermod` correctly rewrites the user’s numeric primary GID.
- Risks: If `test1` entry differs from expected precondition, the test may not exercise “change gid number” semantics.
- Study notes: This fixture intentionally separates username (`test1`) from primary group identity (currently numeric 1), enabling before/after verification.

### FILE: `sources/base-system/shadow/tests/usertools/01/12_usermod_change_gid_number/shadow`
- Purpose: Baseline `/etc/shadow` fixture for account password-aging metadata during the same `usermod` scenario.
- Important symbols/configuration: `test1:!:@TODAY@:0:99999:7:::` uses `@TODAY@` token (likely replaced by harness/runtime date), password field `!` (locked).
- Dependencies: Username set must match `passwd`; date token handling depends on test harness preprocessing.
- Integration role: Keeps account database coherent so `usermod` can operate in a realistic shadow-enabled environment without password DB errors.
- Risks: If `@TODAY@` is not substituted as expected, parsing or golden-output comparisons may fail; mismatched usernames vs `passwd` break account linkage.
- Study notes: No GID data lives here; this file is mostly stability scaffolding, with the date token being the notable dynamic element.

