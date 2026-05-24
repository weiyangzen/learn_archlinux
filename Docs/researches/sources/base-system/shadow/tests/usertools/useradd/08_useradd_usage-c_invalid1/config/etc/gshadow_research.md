# Research: sources/base-system/shadow/tests/usertools/useradd/08_useradd_usage-c_invalid1/config/etc/gshadow

Source group: `group-007726-4e992fabac1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/08_useradd_usage-c_invalid1/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `useradd` test case (`08_useradd_usage-c_invalid1`), likely to ensure command-line validation does not corrupt group state.
- **Important symbols/config**: Standard `name:passwd:GID:members` format; mostly system groups with fixed low GIDs, plus `users` (`100`), `nogroup` (`65534`), and service groups (`crontab`, `Debian-exim`).
- **Dependencies**: Must stay consistent with `gshadow` group names and with `passwd` primary GIDs.
- **Integration role**: Input state for test harness/chroot-style fake `/etc`; `useradd` reads this via shadow/NSS parsing.
- **Risks**: If this file and companion fixtures diverge (missing group, mismatched GID), failures may reflect fixture inconsistency instead of the `-c` invalid-usage behavior.
- **Study notes**: Verify whether the test asserts *no mutation* to this file after invalid invocation.

### `sources/base-system/shadow/tests/usertools/useradd/08_useradd_usage-c_invalid1/config/etc/gshadow`
- **Purpose**: Secure group metadata counterpart to `/etc/group` in the same fixture set.
- **Important symbols/config**: `name:passwd:admins:members`; most entries use `*` (locked/no group password). `crontab` and `Debian-exim` use `x`, signaling shadow-managed password semantics.
- **Dependencies**: One-to-one group-name alignment with `/etc/group` is required by group/shadow tooling.
- **Integration role**: Ensures tests exercise realistic shadow-group parsing behavior, not just plain group parsing.
- **Risks**: Name mismatches with `/etc/group` can trigger parser/sync errors and mask the intended `useradd` argument-validation path.
- **Study notes**: Check whether test framework runs consistency checks (`grpck`-like) before/after command execution.

### `sources/base-system/shadow/tests/usertools/useradd/08_useradd_usage-c_invalid1/config/etc/passwd`
- **Purpose**: Baseline account database for the test environment.
- **Important symbols/config**: `name:passwd:UID:GID:GECOS:home:shell`; contains common system/service users, `nobody` (`65534`), and `Debian-exim` with `/bin/false`.
- **Dependencies**: Primary GIDs must exist in `/etc/group`; usernames should match `/etc/shadow` entries.
- **Integration role**: `useradd` consults this for UID/name collision checks and account allocation boundaries.
- **Risks**: Sparse or distro-specific account set may affect UID/GID allocation behavior across build configs; fixture drift can change expected diagnostics.
- **Study notes**: For this specific case (`usage-c_invalid1`), focus on whether `passwd` remains unchanged on invalid `-c` usage.

### `sources/base-system/shadow/tests/usertools/useradd/08_useradd_usage-c_invalid1/config/etc/shadow`
- **Purpose**: Shadow password fixture paired with `/etc/passwd`.
- **Important symbols/config**: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; locked system accounts use `*`, `Debian-exim` uses `!`, `root` has an MD5-style hash (`$1$...`), and aging defaults (`0:99999:7`) are uniform.
- **Dependencies**: Username alignment with `/etc/passwd` is mandatory for account-tool consistency.
- **Integration role**: Allows `useradd` test to run in a realistic shadow-enabled environment and verify no unintended credential-file changes.
- **Risks**: Legacy hash format and historical day counters are fixture artifacts; if tooling validates crypto policy strictly, behavior may differ from modern systems.
- **Study notes**: Confirm test expectations around immutable shadow state when argument parsing fails early.

