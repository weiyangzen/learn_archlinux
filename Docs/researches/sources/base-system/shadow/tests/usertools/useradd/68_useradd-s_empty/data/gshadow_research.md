# Research: sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/data/gshadow

Source group: `group-007968-e9cebd48acd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/data/group`
- **Purpose**: Baseline `/etc/group` fixture for the `useradd` test case; defines system groups plus a pre-existing regular group `foo`.
- **Important symbols/configuration**:
  - Standard group entries use `name:x:GID:members`.
  - `foo:x:1000:` is the key non-system fixture entry.
  - Includes Debian-style defaults (`sudo`, `nogroup`, `Debian-exim`, etc.), implying distro-shaped expectations.
- **Dependencies**:
  - Must align with `passwd` primary GIDs (notably `foo` user with GID `1000`).
  - Paired with `gshadow` for group security metadata.
- **Integration role**: Supplies group namespace/state before running `useradd` scenario(s), so test logic can verify account/group behavior without creating from scratch.
- **Risks**:
  - Hardcoded GIDs may clash with assumptions if test harness injects extra groups.
  - Debian-specific baseline may reduce portability if reused outside this fixture model.
- **Study notes**: Presence of `foo` pre-seeded suggests test may focus on shell/account-field behavior rather than group creation.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/data/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture matching `group` entries.
- **Important symbols/configuration**:
  - Format `group:password:admins:members`.
  - Most entries `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x`; `foo:!::` explicitly locked.
- **Dependencies**:
  - Entry set should mirror `group` one-to-one by group name.
  - Used by shadow-utils group handling paths during user/group updates.
- **Integration role**: Ensures group password/admin/member state is defined so test can detect unintended gshadow mutations.
- **Risks**:
  - `x` vs `*`/`!` semantics are subtle; fixture changes here can alter expected lock behavior.
  - Missing or extra entries vs `group` can trigger parser/sync failures unrelated to test intent.
- **Study notes**: `foo` already exists and is locked, reinforcing that this case is likely not testing group password management.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/data/passwd`
- **Purpose**: Baseline `/etc/passwd` fixture with system users and pre-existing regular user `foo`.
- **Important symbols/configuration**:
  - Format `login:passwd:UID:GID:GECOS:home:shell`.
  - `foo:x:1000:1000::/tmp/foo:` has an **empty shell field** (line ends with trailing `:`), likely central to `s_empty`.
  - `Debian-exim` uses `/bin/false`; many system accounts use `/bin/sh`.
- **Dependencies**:
  - UID/GID linkage with `group` (`foo` group at `1000`).
  - Login/password marker alignment with `shadow` (`x` means shadow-backed auth).
- **Integration role**: Primary account database fixture against which `useradd` output is compared, especially shell handling.
- **Risks**:
  - Empty shell behavior can differ by policy (`/etc/default/useradd`, build flags, NSS expectations), making this sensitive.
  - Nonstandard home (`/tmp/foo`) may hide unrelated checks if test assumes persistent homes.
- **Study notes**: This fixture strongly indicates the scenario validates acceptance/preservation of empty shell values.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/68_useradd-s_empty/data/shadow`
- **Purpose**: Baseline `/etc/shadow` fixture for password and aging metadata.
- **Important symbols/configuration**:
  - Format `login:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most system users have `*` (disabled login) and standard aging `0:99999:7`.
  - `foo:!:@TODAY@:0:99999:7:12:13849:` is key:
    - `!` locked password,
    - `@TODAY@` token indicates harness-time substitution,
    - `inactive=12`, `expire=13849` set explicit aging/expiry behavior.
- **Dependencies**:
  - Must match `passwd` login set and `x` shadow usage.
  - Requires test harness preprocessing for `@TODAY@`.
- **Integration role**: Provides deterministic aging/password state so test can isolate effects of `useradd` options (likely empty `-s` shell handling) from auth metadata.
- **Risks**:
  - If `@TODAY@` replacement fails, comparisons become nondeterministic or invalid.
  - Date/aging fields are brittle when tooling changes interpretation (day-count epoch handling).
- **Study notes**: Dynamic token plus explicit inactive/expire values suggests this test asserts exact shadow field outcomes, not just account creation success.

