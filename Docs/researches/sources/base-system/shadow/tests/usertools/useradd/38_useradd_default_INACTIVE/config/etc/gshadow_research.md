# Research: sources/base-system/shadow/tests/usertools/useradd/38_useradd_default_INACTIVE/config/etc/gshadow

Source group: `group-007846-6b089ae9e6a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose**: Baseline group database fixture for the `useradd/38_useradd_default_INACTIVE` test environment.
- **Important symbols/config**:
  - Standard system groups with fixed GIDs (`root:0`, `sudo:27`, `users:100`, `nogroup:65534`).
  - Extra distro-style groups (`crontab:101`, `Debian-exim:102`).
  - Empty member lists for all groups, so membership side effects are minimized.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by `useradd`/`group` resolution logic (typically via libc/NSS in test harness).
- **Integration role**: Provides deterministic group namespace so `useradd` behavior under default `INACTIVE` settings is tested without host-system leakage.
- **Risks**:
  - Any UID/GID/name mismatch vs companion files can cause test failures unrelated to `INACTIVE`.
  - Fixture is Debian-like; behavior differences may appear if code assumes other distro defaults.
- **Study notes**: Verify whether test assertions depend on specific GID values or only on presence/consistency.

## `config/etc/gshadow`
- **Purpose**: Secure group database counterpart to `group` for the same test fixture.
- **Important symbols/config**:
  - Most entries use `*` as group password (non-usable).
  - `crontab` and `Debian-exim` use `x`, indicating password field indirection/placeholder behavior in this fixture.
  - No administrators or members listed in gshadow fields 3/4.
- **Dependencies**:
  - Must stay name-synchronized with `group`.
  - Used by shadow suite tooling when validating group security metadata handling.
- **Integration role**: Ensures group security file exists and is parseable during user/group operations.
- **Risks**:
  - Inconsistent `group`/`gshadow` entries can trigger parser or integrity checks.
  - Mixed `*` vs `x` styles may matter if tests assert exact serialization.
- **Study notes**: Check whether this specific test touches `gshadow` semantics or only requires file presence/consistency.

## `config/etc/passwd`
- **Purpose**: Baseline account database fixture for non-shadow identity fields.
- **Important symbols/config**:
  - System users with fixed UIDs/GIDs (`root`, `daemon`, `www-data`, `nobody`, `Debian-exim`).
  - Login shells mostly `/bin/sh`; service account `Debian-exim` uses `/bin/false`.
  - `root` uses `/bin/bash`; homes and gecos values are realistic distro defaults.
- **Dependencies**:
  - Username and UID/GID relationships must match `shadow`, `group`, and `gshadow`.
  - Read by account management commands and NSS lookup paths in tests.
- **Integration role**: Supplies canonical pre-existing users so `useradd` behavior can be evaluated from known initial state.
- **Risks**:
  - UID/GID collisions with newly created test users could alter expected results.
  - Shell/home defaults here can influence tests if `useradd` inherits or compares defaults.
- **Study notes**: Confirm whether test creates users near UID/GID boundaries or relies on next-available UID logic.

## `config/etc/shadow`
- **Purpose**: Password aging and account-lock state fixture backing `passwd`.
- **Important symbols/config**:
  - `root` has an actual hash; most system users are locked with `*`.
  - `Debian-exim` uses `!` (locked account marker variant).
  - Aging fields mostly `lastchg:12977/12991`, `min:0`, `max:99999`, `warn:7`, with empty inactive/expire fields.
- **Dependencies**:
  - Must align 1:1 with usernames in `passwd`.
  - Parsed by `useradd`/shadow libraries when applying default aging/inactive policy to new accounts.
- **Integration role**: Establishes a stable shadow-policy baseline so effects of default `INACTIVE` configuration can be isolated.
- **Risks**:
  - Distinguishing `*` vs `!` lock semantics may affect edge-case behavior.
  - Date/aging constants are static and old; tests that compare absolute age could become fragile.
- **Study notes**: For this work item, empty inactive field (`::`) is likely relevant context when comparing how `useradd` sets inactive days for newly created users.

