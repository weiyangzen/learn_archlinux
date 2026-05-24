# Research: sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/data/gshadow

Source group: `group-007976-804dee36831a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/data/group`
- **Purpose:** Seed `/etc/group` fixture for a `useradd` test case focused on default supplemental groups (`-R` root-dir mode, based on path naming).
- **Important symbols/configuration:** Standard system groups plus test-specific `foo:x:999:`; includes `users:x:100:` and `nogroup:x:65534:` to exercise common distro defaults.
- **Dependencies:** Must stay consistent with paired `gshadow` group names and with `passwd` primary GIDs (e.g., `foo` user uses GID `999`).
- **Integration role:** Baseline group database read by `useradd` during test execution; determines whether default group names resolve and how memberships are assigned.
- **Risks:** Name/GID drift against `gshadow` or `passwd` can cause false failures; distro-specific assumptions (Debian-like group set) may reduce portability.
- **Study notes:** This fixture is intentionally populated, not minimal, suggesting the test validates behavior amid realistic preexisting groups.

### `sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/data/gshadow`
- **Purpose:** Seed `/etc/gshadow` companion fixture for group security/admin metadata.
- **Important symbols/configuration:** Group names mirror `group`; most entries use `*` (locked/no usable group password), `foo:!::` explicitly locked, and a few `x` markers (`crontab`, `Debian-exim`).
- **Dependencies:** Requires 1:1 group-name alignment with `group`; parsed together by shadow tools.
- **Integration role:** Ensures `useradd` and related library paths that consult secure group data behave consistently in chroot-style test data.
- **Risks:** Any missing/misaligned entry vs `group` can trigger parser or lookup errors unrelated to target behavior.
- **Study notes:** Presence of mixed lock markers (`*`, `!`, `x`) helps catch code paths that incorrectly assume a single sentinel value.

### `sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/data/passwd`
- **Purpose:** Seed `/etc/passwd` fixture with system users plus test user `foo`.
- **Important symbols/configuration:** `foo:x:101:999::/tmp/foo:/bin/foobar` ties UID 101 to GID 999 (`foo` group). Includes many canonical service accounts and `nobody`.
- **Dependencies:** GIDs must exist in `group`; usernames should match `shadow` entries.
- **Integration role:** Provides account namespace/state before running `useradd`; prevents tests from running against empty/passive account DB.
- **Risks:** Nonexistent shells/homes are deliberate in tests but may break if harness accidentally validates runtime login properties instead of file semantics.
- **Study notes:** UID/GID layout appears crafted to test nontrivial collisions/order (e.g., user `foo` exists with custom shell while group `foo` exists separately).

### `sources/base-system/shadow/tests/usertools/useradd/70_useradd-r_default_GROUPS_name/data/shadow`
- **Purpose:** Seed `/etc/shadow` fixture for password-aging and lock-state behavior.
- **Important symbols/configuration:** Most system users have locked passwords (`*`), `Debian-exim` and `foo` use `!`; `foo:!:@TODAY@::::::` contains `@TODAY@` placeholder token for dynamic date substitution by test harness.
- **Dependencies:** Username alignment with `passwd`; harness must replace `@TODAY@` before execution.
- **Integration role:** Enables deterministic checks around account creation/modification with realistic shadow aging fields.
- **Risks:** If `@TODAY@` substitution fails, parsing/logic may break or produce flaky date-dependent results.
- **Study notes:** This file is the strongest signal that the test framework performs templating/preprocessing, not just static fixture copying.

