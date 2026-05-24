# Research: sources/base-system/shadow/tests/chage/39_chage_interactive-d-1/config/etc/login.defs

Source group: `group-004655-52908cea1090`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
- Purpose: Static `/etc/group` fixture for `chage` interactive test environment (`39_chage_interactive-d-1`), providing group namespace and GID mapping.
- Important symbols/config:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`).
  - Test-specific normal group `foo:x:1000:`.
  - No supplementary members listed for any group (4th field empty).
- Dependencies:
  - Must align with `/etc/passwd` primary GIDs for account resolution.
  - Should correspond to `/etc/gshadow` group-name set.
- Integration role: Lets test binaries resolve group IDs while operating on passwd/shadow aging data.
- Risks:
  - `foo` group exists without corresponding passwd user.
  - Some passwd GIDs (e.g., `424242`) are not declared here, so name lookups may fail/fallback numerically.
- Study notes: Treat as minimal compatibility fixture, not a fully consistent production group database.

## `config/etc/gshadow`
- Purpose: Shadow-group companion for `/etc/group` in the same test sandbox.
- Important symbols/config:
  - Format `group:passwd:admins:members`; admin/member fields are empty throughout.
  - Most entries use `*` (non-usable group password), while `crontab` and `Debian-exim` use `x`.
- Dependencies:
  - Group names should match `/etc/group`.
  - Parsed by shadow utilities that inspect or lock group metadata.
- Integration role: Completes expected file set for tools that may check group shadow data during account operations.
- Risks:
  - Mixed `*` vs `x` markers could trigger behavior differences in strict validators.
- Study notes: No delegated admins/members means group membership testing is intentionally out of scope here.

## `config/etc/login.defs`
- Purpose: Policy baseline for shadow/login utilities in test config root.
- Important symbols/config:
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - UID/GID allocation ranges: `UID_MIN 1000..60000`, `GID_MIN 100..60000`.
  - Auth/logging toggles: `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`.
  - Environment defaults: `ENV_SUPATH`, `ENV_PATH`.
- Dependencies:
  - Consumed by shadow tools (`chage`, `useradd`, `login`-related utilities), though PAM may override some behavior.
- Integration role: Provides deterministic defaults so test behavior doesn’t depend on host `/etc/login.defs`.
- Risks:
  - Fixture `/etc/passwd` includes UIDs/GIDs beyond declared min/max policy (e.g., `424242`), so this file is not authoritative for existing entries.
- Study notes: For `chage` behavior, focus on whether tool uses per-user `/etc/shadow` fields directly vs fallback defaults here.

## `config/etc/passwd`
- Purpose: Account identity fixture for `chage` test, including multiple synthetic users.
- Important symbols/config:
  - System/service accounts plus test users `myuser1`..`myuser7`.
  - Test users use high UIDs (`424242`..`424248`) and shared primary GID `424242`.
  - Shells mostly `/bin/bash` for test users; service users mostly `/bin/sh` or `/bin/false`.
- Dependencies:
  - Usernames must match `/etc/shadow`.
  - GIDs should resolve via `/etc/group` (not fully true here for `424242`).
- Integration role: Supplies user records that `chage` targets when altering shadow aging fields.
- Risks:
  - Missing group definitions for high GIDs can affect name-based group lookups.
  - Nonstandard `/home` path shared across test users is synthetic and not a realistic home layout.
- Study notes: `myuser*` are clearly scenario carriers; map each to corresponding shadow line for case intent.

## `config/etc/shadow`
- Purpose: Core aging/password-state fixture for validating `chage` interactive handling (notably `-d -1` semantics).
- Important symbols/config:
  - Field structure: `login:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Test matrix across `myuser1`..`myuser7`:
  - `myuser1` has empty `lastchg`.
  - `myuser2` uses non-default min/max/warn (`1/99996/5`).
  - `myuser3`/`myuser4` vary `expire` (`0` vs `1`).
  - `myuser5`/`myuser6`/`myuser7` vary `inactive` (`0`/`1`) with related combinations.
- Dependencies:
  - Usernames must exist in `/etc/passwd`.
  - `chage` and related shadow tools parse and rewrite these fields.
- Integration role: Primary assertion surface for this test case; command effects are observed as exact field updates here.
- Risks:
  - Uses legacy MD5-style hashes (`$1$...`), weak by modern standards (acceptable for test fixtures).
  - Sentinel values (`0`, `1`, empty, `-1` transitions) are easy to misinterpret without field-level semantics.
- Study notes: For this specific case, verify how interactive `-d -1` maps to `lastchg` output (typically empty/sentinel handling) while preserving unrelated aging fields.

