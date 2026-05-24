# Research: sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/config/etc/gshadow

Source group: `group-007930-449ef34df8e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `useradd` test case; defines the group database state before running the test.
- **Important symbols/configuration:** Standard `name:x:GID:members` entries; includes system groups (`root`, `daemon`, `adm`, etc.), regular catch-all groups (`users` GID 100, `nogroup` GID 65534), and service groups (`crontab` 101, `Debian-exim` 102).
- **Dependencies:** Must stay aligned with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role:** `useradd` reads this to resolve default/specified primary/supplementary groups and to allocate/validate group IDs during account creation.
- **Risks:** Test fragility if expected GIDs/group names differ across environments; mismatch with `gshadow` can cause utility behavior differences.
- **Study notes:** Verify whether the test asserts unchanged group membership or only account aging fields from `-e -1 -f -1`.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/config/etc/gshadow`
- **Purpose:** Shadow group fixture companion to `/etc/group` for privileged group metadata.
- **Important symbols/configuration:** Format `group:passwd:admins:members`; most entries use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Group name set should match `/etc/group` 1:1 for consistent shadow-utils behavior.
- **Integration role:** Ensures `useradd`/group tools operate in a realistic secure-group environment when reading/writing account data.
- **Risks:** `group`↔`gshadow` divergence can trigger warnings/errors or unexpected update paths in tooling.
- **Study notes:** Check if this test ever mutates group files; if not, this file is likely a strict consistency prerequisite.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/config/etc/passwd`
- **Purpose:** Baseline passwd database fixture with system/service accounts before user creation.
- **Important symbols/configuration:** `name:x:UID:GID:GECOS:home:shell`; includes core accounts (`root`, `daemon`, `nobody`) and service users (`www-data`, `Debian-exim`). `Debian-exim` uses `/bin/false`.
- **Dependencies:** UID/GID references depend on `/etc/group`; corresponding sensitive auth fields are in `/etc/shadow`.
- **Integration role:** `useradd` uses this for UID allocation and collision checks; test likely verifies new entry insertion semantics against this baseline.
- **Risks:** Hard-coded UID landscape may hide allocation edge cases if test harness assumes specific next UID policy.
- **Study notes:** For this case name (`-e -1 -f -1`), inspect expected new passwd line fields (home/shell/GECOS defaults) separately from aging behavior.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/config/etc/shadow`
- **Purpose:** Baseline shadow password/aging fixture to validate account aging effects of `useradd` options.
- **Important symbols/configuration:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; system users mostly `*` (locked), `Debian-exim` has `!` (disabled), `root` has an MD5-style `$1$...` hash. Aging defaults mostly `0:99999:7`.
- **Dependencies:** Must map exactly to `/etc/passwd` usernames.
- **Integration role:** Central file for validating `useradd -e -1 -f -1` behavior, since `-e` (expire date) and `-f` (inactive days) are shadow aging fields.
- **Risks:** Old hash format in fixture is intentional but obsolete; tests may rely on legacy semantics not representative of modern defaults.
- **Study notes:** Key verification target is whether new user’s `inactive`/`expire` fields are blank or `-1`-equivalent per shadow-utils normalization rules.

