# Research: sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/config/etc/login.defs

Source group: `group-007023-4d84ff582622`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for a Shadow test environment (path suggests `useradd` + subid validation case).
- **Important symbols/config:** Standard system groups and numeric GIDs (`root:0`, `users:100`, `nogroup:65534`, service groups like `www-data:33`, `Debian-exim:102`).
- **Dependencies:** Must align with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/config/etc/passwd ) primary GIDs and with [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/config/etc/gshadow ) group names.
- **Integration role:** Provides valid/non-failing group context so the test can isolate subuid config behavior.
- **Risks:** If group names/GIDs diverge from `passwd`/`gshadow`, failures could be misattributed to subid logic.
- **Study notes:** Mostly a conventional Debian-like minimal `/etc/group` snapshot used as stable fixture data.

### `config/etc/gshadow`
- **Purpose:** Secure group shadow companion to `group` for the same fixture.
- **Important symbols/config:** One entry per group; mostly locked (`*`), with explicit `x` for `crontab`/`Debian-exim`.
- **Dependencies:** Name parity with [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/config/etc/group ) is required by group-management tools.
- **Integration role:** Keeps group auth metadata structurally valid while subid validation is being tested elsewhere.
- **Risks:** Any missing/misaligned group entry can produce unrelated parser/consistency failures.
- **Study notes:** No subid-specific data here; this file is support scaffolding.

### `config/etc/login.defs`
- **Purpose:** Main control file for Shadow utilities in this test fixture; contains the key subuid settings under test.
- **Important symbols/config:**
- `UID_MIN 1000`, `UID_MAX 60000`; `GID_MIN 1000`, `GID_MAX 60000`.
- **Critical subuid block:** `SUB_UID_MAX 100000`, `SUB_UID_MIN 600100000`, `SUB_UID_COUNT 10000`.
- `SUB_GID_*` values are commented out.
- **Dependencies:** Read by `useradd` and related Shadow tools; interacts conceptually with [`subuid`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/config/etc/subuid ) allocation behavior.
- **Integration role:** Likely the intentional fault injector: `SUB_UID_MIN` is greater than `SUB_UID_MAX`, matching the test name “invalid_subuid_configuration1”.
- **Risks:** Inverted min/max can force allocation failure or error-path handling; if parser behavior changes, test expectations may drift.
- **Study notes:** This is the primary file to inspect for expected failure mode and error message assertions in the test harness.

### `config/etc/passwd`
- **Purpose:** Baseline user account database fixture.
- **Important symbols/config:** System/service accounts only (`root`, `daemon`, `www-data`, `Debian-exim`, etc.); no normal UID>=1000 users present.
- **Dependencies:** UIDs/GIDs should match [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/config/etc/group ); usernames align with [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/config/etc/shadow ).
- **Integration role:** Clean starting state for running `useradd` in isolation.
- **Risks:** Inconsistencies with `shadow` would cause account-db errors unrelated to subuid checks.
- **Study notes:** Fixture intentionally avoids preexisting regular users, reducing allocation side effects.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth metadata companion to `passwd`.
- **Important symbols/config:** Mostly locked passwords (`*`), `Debian-exim` disabled (`!`), `root` has empty password field in fixture context.
- **Dependencies:** Username parity with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/config/etc/passwd ) is required.
- **Integration role:** Ensures account security metadata exists so `useradd` test execution focuses on subid config validation.
- **Risks:** Auth-field oddities could matter in login tests, but likely irrelevant for `useradd` subuid-path tests.
- **Study notes:** Aging fields are uniform and deterministic, typical for controlled test fixtures.

### `config/etc/subgid`
- **Purpose:** Subordinate GID mapping file fixture.
- **Important symbols/config:** Empty file.
- **Dependencies:** Would normally pair with `SUB_GID_*` in `login.defs`, but those settings are commented out here.
- **Integration role:** Keeps subgid state neutral while test targets subuid invalid configuration.
- **Risks:** If code unexpectedly requires non-empty subgid mappings, behavior may vary by version.
- **Study notes:** Emptiness appears intentional to minimize confounding factors.

### `config/etc/subuid`
- **Purpose:** Subordinate UID mapping file fixture.
- **Important symbols/config:** Empty file.
- **Dependencies:** Directly relevant to `SUB_UID_*` policy in [`login.defs`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/12_useradd_invalid_subuid_configuration1/config/etc/login.defs ).
- **Integration role:** Combined with invalid `SUB_UID_MIN/MAX`, this likely drives `useradd` into config-validation failure before any mapping is written.
- **Risks:** If implementation auto-creates ranges despite invalid bounds, test may expose regression in guardrails.
- **Study notes:** Most test-specific signal is in `login.defs`; this file’s emptiness supports reproducible first-allocation behavior.

