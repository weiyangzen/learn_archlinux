# Research: sources/base-system/shadow/tests/cktools/pwck/25_pwck_usage_invalid_option/config/etc/gshadow

Source group: `group-005005-2fb23ac199dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/25_pwck_usage_invalid_option/config/etc/group`
- **Purpose:** Fixture `group` database for the `pwck` test case `25_pwck_usage_invalid_option`; provides realistic group inventory alongside passwd/shadow fixtures.
- **Important symbols/config:** Standard `name:passwd:GID:members` format; mostly `x` in group password field; includes system groups plus `foo` user/group (`foo:x:1000:`). Membership examples (`adm`, `lp`, `users`) are present.
- **Dependencies:** Parsed with libc/shadow group parsing rules; expected to align with `gshadow` and user names in `passwd` for consistency checks.
- **Integration role:** Part of a full `/etc` test fixture set used by cktools harness; even for “invalid option” usage tests, this gives deterministic filesystem state.
- **Risks:** Potential intentional/accidental mismatch with `gshadow` member lists (e.g., `tty`, `users`) can trigger extra diagnostics if a test unexpectedly reaches validation logic.
- **Study notes:** Compare each group’s member list against `gshadow` fourth field and `passwd` usernames to see whether inconsistencies are deliberate in this suite.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/25_pwck_usage_invalid_option/config/etc/gshadow`
- **Purpose:** Fixture secure group database complementing `group`.
- **Important symbols/config:** `name:passwd:admins:members` format; mostly `*` (locked group passwords), some `x` (`crontab`, `Debian-exim`), and explicit admin/member entries (`fax`, `cdrom`, `tty`, etc.).
- **Dependencies:** Must be parseable by shadow-utils gshadow reader; semantically tied to `group` entries (same group names/GIDs via `group` file).
- **Integration role:** Enables tests that may load full account databases, not just `passwd`/`shadow`.
- **Risks:** Divergence from `group` membership fields can produce warnings in integrity-check paths; password marker variation (`*` vs `x`) may affect tool output expectations.
- **Study notes:** Track whether this case asserts only CLI usage/exit behavior; if yes, fixture inconsistencies should be non-observable and still worth documenting as latent coupling.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/25_pwck_usage_invalid_option/config/etc/passwd`
- **Purpose:** Primary account fixture for `pwck` input.
- **Important symbols/config:** Standard `name:passwd:UID:GID:GECOS:home:shell`; uses `x` (shadow-backed passwords); includes system users, `nobody`, service account `Debian-exim`, and local user `foo` (`UID/GID 1000`, shell `/bin/false`).
- **Dependencies:** `pwck` cross-checks username/UID/GID/home/shell syntax and presence of matching `shadow` entries; GIDs map into `group`.
- **Integration role:** Core file for passwd integrity logic in shadow test harness.
- **Risks:** Distribution-specific account set and shells (`/bin/false`, `/bin/sync`) can make expectations brittle if tests assume a narrower baseline.
- **Study notes:** Verify one-to-one name coverage with `shadow` (appears complete here) and group ID existence in `group`.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/25_pwck_usage_invalid_option/config/etc/shadow`
- **Purpose:** Secure password-aging fixture paired with `passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:flag`; `root` has a real hash (`$1$...` MD5-crypt style), most system users `*` (non-login), `Debian-exim`/`foo` use `!` (locked). Aging fields commonly `12977`/`12991`, `0:99999:7`.
- **Dependencies:** Parsed by shadow-utils shadow reader; must match usernames from `passwd`.
- **Integration role:** Supplies password state semantics needed when `pwck` evaluates passwd/shadow consistency.
- **Risks:** Legacy hash format and fixed day counters are deterministic but old; behavior may vary if tooling enforces stricter hash-policy checks.
- **Study notes:** Confirm test intent does not depend on password policy diagnostics, since this case name suggests option-usage handling rather than deep account validation.

