# Research: sources/base-system/shadow/tests/usertools/useradd/12_useradd_usage-d_invalid3/config/etc/gshadow

Source group: `group-007742-1937b3b5b906`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/12_useradd_usage-d_invalid3/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for a `shadow` `useradd` test case (`usage -d invalid3`), providing known group namespace and GID map before test execution.
- **Important symbols/configuration:** Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus service groups (`www-data`, `Debian-exim`, `crontab`); all entries use `name:x:GID:` with empty member lists.
- **Dependencies:** Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role:** Acts as input state for `useradd`/account-db parsing logic in test harness; likely copied into an isolated test root.
- **Risks:** Any name/GID drift versus `passwd` or `gshadow` can cause failures unrelated to the `-d` usage scenario; distro-specific IDs make fixture portability assumptions explicit.
- **Study notes:** The dataset looks Debian-like and intentionally minimal on memberships to isolate option-validation behavior rather than group membership behavior.

### `sources/base-system/shadow/tests/usertools/useradd/12_useradd_usage-d_invalid3/config/etc/gshadow`
- **Purpose:** Companion `/etc/gshadow` fixture for secure group metadata aligned to the `group` fixture.
- **Important symbols/configuration:** Most groups have `*` (locked/no usable group password). `crontab` and `Debian-exim` use `x`, which is notable and intentional fixture data.
- **Dependencies:** Group names must match `/etc/group` exactly and in compatible semantics for parser expectations.
- **Integration role:** Ensures tools touching group security data can parse/validate full account DB set during test setup.
- **Risks:** Mismatched group presence/order with `/etc/group` may trigger parser or consistency errors that mask the target `useradd -d` behavior.
- **Study notes:** No administrators/members are declared (`::`), reinforcing that membership logic is out-of-scope for this test.

### `sources/base-system/shadow/tests/usertools/useradd/12_useradd_usage-d_invalid3/config/etc/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture defining existing users and primary UID/GID allocations.
- **Important symbols/configuration:** Includes core system accounts and service users (`www-data`, `Debian-exim`, `nobody`), with typical non-login shells for service identities (`/bin/false`, `/bin/sh`).
- **Dependencies:** Usernames must align with `/etc/shadow`; primary GIDs must exist in `/etc/group`.
- **Integration role:** Input state for `useradd` conflict/next-ID/home-dir behavior checks under test harness.
- **Risks:** UID/GID or shell/home path changes can alter branch coverage (e.g., user-classification paths) and destabilize expected stderr/exit checks.
- **Study notes:** This fixture appears focused on deterministic legacy-style account data, likely to keep option-usage tests independent from modern distro account-management tooling.

### `sources/base-system/shadow/tests/usertools/useradd/12_useradd_usage-d_invalid3/config/etc/shadow`
- **Purpose:** `/etc/shadow` fixture paired with `passwd`, supplying password-aging/auth-state fields.
- **Important symbols/configuration:** `root` has a real hash; most system users have `*` (disabled login); `Debian-exim` has `!` (locked). Aging fields are populated uniformly (`0:99999:7` pattern).
- **Dependencies:** Username one-to-one correspondence with `/etc/passwd`.
- **Integration role:** Completes authentication DB consistency so `useradd` tests run with realistic account files.
- **Risks:** Security-sensitive sample hash (legacy `$1$` MD5 format) is test-only but can be misread as production guidance; username mismatch with `passwd` can cause setup failures.
- **Study notes:** Uniform aging values suggest this file is primarily for parser completeness, not for testing password policy edge cases in this specific `-d` usage scenario.

