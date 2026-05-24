# Research: sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/config/etc/gshadow

Source group: `group-007750-8bc033e85751`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- **Purpose:** Baseline group database fixture for the `useradd` test case `14_useradd_usage-e_invalid2`; provides deterministic GID/name namespace before the command under test runs.
- **Important symbols/config:**
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - Includes core system groups (`root`, `daemon`, `bin`, etc.), user-space groups (`users:100`), and high-ID fallback (`nogroup:65534`).
  - `Debian-exim:x:102:` and `crontab:x:101:` align with corresponding service accounts.
- **Dependencies:** Must stay consistent with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/config/etc/passwd) primary GIDs and with [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/config/etc/gshadow) group-name set.
- **Integration role:** Input state consumed by shadow-utils test harness when validating `useradd` behavior under invalid `-e` usage.
- **Risks:** Any accidental GID/name drift versus `passwd`/`gshadow` can cause failures unrelated to `-e` validation (false negatives).
- **Study notes:** This file mostly defines identity topology, not expiry behavior directly; it is support context for account/group consistency checks.

## `config/etc/gshadow`
- **Purpose:** Shadowed group metadata fixture paired with `/etc/group` for group security/admin fields.
- **Important symbols/config:**
  - Format: `name:passwd:admins:members`.
  - Most entries use `*` (locked/no valid password); `crontab` and `Debian-exim` use `x`, indicating external/managed password semantics in this fixture.
- **Dependencies:** Name list should mirror [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/config/etc/group) to avoid parser/consistency errors.
- **Integration role:** Ensures `useradd` runs in an environment where both group DB layers exist, matching real-system expectations.
- **Risks:** Missing/mismatched entries can trigger group DB sync errors that mask the intended invalid-`-e` test path.
- **Study notes:** Values are intentionally minimal; focus is structural validity, not group password authentication workflows.

## `config/etc/passwd`
- **Purpose:** Baseline account database fixture for system/service users before `useradd` invocation.
- **Important symbols/config:**
  - Format: `name:passwd:UID:GID:GECOS:home:shell`.
  - Contains standard low-UID accounts plus `Debian-exim` (`UID/GID 102`) and `nobody` (`65534`).
  - Shell choices (`/bin/sh`, `/bin/false`, `/bin/sync`) emulate realistic non-login service accounts.
- **Dependencies:** Primary GIDs must resolve in [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/config/etc/group); usernames should match [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/config/etc/shadow).
- **Integration role:** Core identity source that `useradd` reads/updates; establishes collision and allocation context for new users.
- **Risks:** UID/GID or username mismatch with `shadow` can shift failures to account DB integrity instead of option parsing.
- **Study notes:** No target test user is pre-created here, so this appears to be a clean precondition fixture for command-line validation scenarios.

## `config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `/etc/passwd`.
- **Important symbols/config:**
  - Format: `name:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - Most service users use `*` (locked), `Debian-exim` uses `!` (disabled), root has an actual hash.
  - Aging defaults are uniform (`min 0`, `max 99999`, `warn 7`) for deterministic behavior.
- **Dependencies:** Username set must align with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/config/etc/passwd).
- **Integration role:** Provides complete account state so `useradd`/related tools can process account DBs without missing-shadow edge cases.
- **Risks:** Real hash material for root is test-fixture sensitive; if reused outside isolated tests, it is a security liability.
- **Study notes:** Despite test name referencing `-e` (expiry), this fixture appears to provide neutral baseline expiration fields rather than preloading edge-case expiry values.

