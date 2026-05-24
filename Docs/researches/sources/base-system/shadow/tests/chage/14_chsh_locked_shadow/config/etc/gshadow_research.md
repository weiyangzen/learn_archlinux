# Research: sources/base-system/shadow/tests/chage/14_chsh_locked_shadow/config/etc/gshadow

Source group: `group-004588-32072b9ec505`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Group database fixture for the `14_chsh_locked_shadow` test scenario; defines system groups plus one custom group for test users.
- **Important symbols/configuration:** Standard `name:x:GID:members` format; includes `myuser:x:424242:` and many Debian-like baseline groups (`sudo`, `shadow`, `nogroup`, etc.).
- **Dependencies:** Must align with `passwd` primary GIDs and `gshadow` group names; `myuser` group GID `424242` matches `myuser1..7` primary group in `passwd`.
- **Integration role:** Supplies group identity resolution during account/shell-change test execution (`chsh`/`chage` test harness reads NSS-style flat files from this fixture tree).
- **Risks:** No explicit member lists for test users; behavior relies on primary GID mapping via `passwd`, not supplementary group membership.
- **Study notes:** Good fixture for testing high, non-system UID/GID ranges and ensuring tools handle large numeric IDs correctly.

### `config/etc/gshadow`
- **Purpose:** Secure group password/admin fixture paired with `group`.
- **Important symbols/configuration:** Format `group:passwd:admins:members`; most groups use `*` (no group password login), while `crontab`, `Debian-exim`, `myuser` use `x` placeholder.
- **Dependencies:** Group name set should match `group`; any mismatch can trigger parser or lookup failures in shadow utilities.
- **Integration role:** Validates that account-management tools behave with mixed gshadow password markers (`*` vs `x`) under a locked-shadow test profile.
- **Risks:** Empty admin/member fields everywhere means tests do not exercise delegated group administration paths.
- **Study notes:** The `*`/`x` mix is likely intentional to cover compatibility branches in shadow parsing logic.

### `config/etc/passwd`
- **Purpose:** User account fixture for shell/account-aging related tests.
- **Important symbols/configuration:** Format `user:x:UID:GID:gecos:home:shell`; custom users `myuser1..7` use UIDs `424242..424248`, shared primary GID `424242`, shell `/bin/bash`.
- **Dependencies:** Must map to `shadow` entries one-to-one by username; GID `424242` depends on `group` entry `myuser`.
- **Integration role:** Provides login shell and identity metadata that `chsh`/`chage`-adjacent tools read before enforcing shadow/account state.
- **Risks:** Shared home path `/home` for all custom users is synthetic; tests using per-user home assumptions may not be covered.
- **Study notes:** Presence of mostly service accounts plus clustered custom users suggests targeted matrix testing of shadow aging/lock fields rather than full login environment realism.

### `config/etc/shadow`
- **Purpose:** Password/aging/expiry fixture driving edge-case behavior for user account status checks.
- **Important symbols/configuration:** Format `user:hash:lastchg:min:max:warn:inactive:expire:flag`; includes:
  - `*` locked service accounts,
  - `Debian-exim:!` explicitly locked,
  - `myuser1..7` with varied aging fields (`min/max/warn`, `inactive`, `expire`) to create distinct states.
- **Dependencies:** Username parity with `passwd` is critical; semantics depend on shadow-utils parsing of empty vs `0` vs `1` in inactive/expire fields.
- **Integration role:** Core driver for “locked shadow” behavior in this test case, likely exercising `chsh` permission/state checks across multiple account expiry permutations.
- **Risks:** Uses legacy `$1$` (MD5-crypt) hashes, which are weak in production but acceptable for deterministic test fixtures; potential ambiguity in interpreting small numeric expire/inactive values if code assumes epoch-day semantics strictly.
- **Study notes:** The `myuser3..7` variations form a compact boundary-value set for shadow aging logic; useful to trace expected outcomes per field combination.

