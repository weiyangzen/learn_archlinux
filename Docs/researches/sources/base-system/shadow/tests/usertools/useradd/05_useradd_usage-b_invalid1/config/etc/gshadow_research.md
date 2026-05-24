# Research: sources/base-system/shadow/tests/usertools/useradd/05_useradd_usage-b_invalid1/config/etc/gshadow

Source group: `group-007714-4c9a58b55cd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/05_useradd_usage-b_invalid1/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a `useradd` usage/error-path test case (`usage-b_invalid1` from directory name), providing baseline group namespace and GID map.
- **Important symbols/config**: Standard 4-field group records `name:passwd:GID:members`; includes system groups (`root`, `daemon`, `shadow`, `sudo`, etc.), regular group `users` (GID 100), and high-ID `nogroup` (65534).
- **Dependencies**: Must stay consistent with `gshadow` group names and with `passwd` primary GIDs for existing users.
- **Integration role**: Input data consumed by test harness or NSS-backed tooling when `useradd` validates group-related behavior under invalid `-b` usage scenario.
- **Risks**: Drift between `group` and `gshadow` entries can cause failures unrelated to the target CLI validation; changing reserved/system GIDs can alter expected behavior.
- **Study notes**: No supplemental members are listed (empty member field), so tests likely focus on structural existence/GID mapping rather than membership resolution.

### `sources/base-system/shadow/tests/usertools/useradd/05_useradd_usage-b_invalid1/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture to `/etc/group`, enabling a realistic secure group database layout in the test environment.
- **Important symbols/config**: 4-field format `name:passwd:admins:members`; most groups use `*` (locked/disabled group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: One-to-one name alignment with `/etc/group` is required; mismatches typically break group DB checks before `useradd` option-path logic is exercised.
- **Integration role**: Ensures `useradd` runs with complete group metadata stack, not just plain group file, so test conditions match real shadow-utils behavior.
- **Risks**: Inconsistent password markers (`*` vs `x`) may be intentional fixture detail; normalizing them blindly could invalidate expected parser/validation paths.
- **Study notes**: Empty admins/members throughout implies the fixture is minimal and avoids side effects from delegated group admins.

### `sources/base-system/shadow/tests/usertools/useradd/05_useradd_usage-b_invalid1/config/etc/passwd`
- **Purpose**: Baseline `/etc/passwd` fixture defining existing accounts before the `useradd` test runs.
- **Important symbols/config**: 7-field records `name:passwd:UID:GID:gecos:home:shell`; includes root, common system/service users, `nobody` (65534), and `Debian-exim` with `/bin/false`.
- **Dependencies**: UID/GID references depend on `/etc/group`; account names should correspond to `/etc/shadow` entries for shadow-enabled auth state.
- **Integration role**: Provides preexisting identity set so `useradd` option handling can be tested without interference from missing core accounts.
- **Risks**: UID/GID collisions or accidental account removal can turn a usage test into unrelated account-database integrity failures.
- **Study notes**: Password field is uniformly `x`, confirming shadow separation is active and `/etc/shadow` is authoritative for password state.

### `sources/base-system/shadow/tests/usertools/useradd/05_useradd_usage-b_invalid1/config/etc/shadow`
- **Purpose**: Credential-aging fixture paired with `/etc/passwd`, completing the account DB model for the test.
- **Important symbols/config**: 9-field shadow format `name:hash:lastchg:min:max:warn:inactive:expire:flag`; `root` has an MD5-style hash (`$1$...`), most system accounts use `*`, `Debian-exim` uses `!`.
- **Dependencies**: Username set must match `/etc/passwd`; account lock semantics (`*`, `!`) may be relied on by test setup assumptions.
- **Integration role**: Allows `useradd` execution in an environment that mimics real shadow-enabled systems, preventing fallback behavior differences.
- **Risks**: Touching date/aging fields can introduce nondeterministic behavior in tools that validate password aging; mismatched usernames break fixture integrity.
- **Study notes**: Uniform aging values for non-root accounts suggest fixture prioritizes structural validity over lifecycle edge cases.

