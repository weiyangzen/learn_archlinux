# Research: sources/base-system/shadow/tests/chage/38_chage_interactive-I-1/config/etc/login.defs

Source group: `group-004652-90820903d9b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chage/38_chage_interactive-I-1/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for the `chage` interactive test environment.
- **Important symbols/config:** Standard system groups plus test/local groups (`crontab`, `Debian-exim`, `foo`), with `foo:x:1000:`.
- **Dependencies:** Should pair with `/etc/gshadow` by group name; may be consulted indirectly via libc/NSS during account lookups.
- **Integration role:** Provides a realistic Debian-like baseline so test execution happens in a plausible account database context.
- **Risks:** Test users in `/etc/passwd` use primary GID `424242`, which is not defined here; tools that validate full passwd/group consistency could warn/fail even if `chage` itself doesn’t require it.
- **Study notes:** No supplementary members listed in group entries, so group membership behavior is intentionally minimal.

## `sources/base-system/shadow/tests/chage/38_chage_interactive-I-1/config/etc/gshadow`
- **Purpose:** Shadow group database fixture corresponding to `/etc/group`.
- **Important symbols/config:** Mostly `*` (group password/login disabled), with notable `x` entries for `crontab` and `Debian-exim`.
- **Dependencies:** Name/order should stay aligned with `/etc/group`; consistency matters for `grpck`-style checks.
- **Integration role:** Completes account DB realism for tests running in a chroot-like config tree.
- **Risks:** Any drift from `/etc/group` can create integrity-check noise unrelated to the `chage` behavior under test.
- **Study notes:** Empty admin/member fields across entries keep group-admin semantics out of scope for this test.

## `sources/base-system/shadow/tests/chage/38_chage_interactive-I-1/config/etc/login.defs`
- **Purpose:** Global shadow-suite policy defaults used by login/account-management utilities.
- **Important symbols/config:** `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `UID_MIN 1000`, `GID_MIN 100`, `USERGROUPS_ENAB yes`, path/env and tty defaults.
- **Dependencies:** Parsed by shadow utilities/library helpers; many auth behaviors are PAM-controlled (as comments note).
- **Integration role:** Provides deterministic policy backdrop when utilities consult defaults instead of explicit per-user values.
- **Risks:** Mix of active, PAM-obsoleted, and deprecated knobs can confuse interpretation if a test assumes every key is enforced.
- **Study notes:** No explicit inactivity default here; inactivity behavior for this test must come from `/etc/shadow` per-user fields.

## `sources/base-system/shadow/tests/chage/38_chage_interactive-I-1/config/etc/passwd`
- **Purpose:** User identity database fixture for system and test accounts.
- **Important symbols/config:** `myuser1`..`myuser7` with UIDs `424242`..`424248`, shared primary GID `424242`, `/bin/bash`; standard system/service accounts included.
- **Dependencies:** Must align one-to-one by username with `/etc/shadow`; GID references ideally resolve in `/etc/group`.
- **Integration role:** Supplies account existence/metadata so `chage` can target users and map to shadow entries.
- **Risks:** Missing group definition for GID `424242`; shared home path `/home` for all test users may mask per-user home assumptions in unrelated tools.
- **Study notes:** Test users are clearly synthetic and designed for aging-policy permutations rather than full login realism.

## `sources/base-system/shadow/tests/chage/38_chage_interactive-I-1/config/etc/shadow`
- **Purpose:** Core password-aging fixture; primary data `chage` reads/writes.
- **Important symbols/config:** Shadow fields encode aging controls (`lastchg:min:max:warn:inactive:expire`); `myuser1`..`myuser7` intentionally vary:
  - `inactive` variants: empty, `0`, `1`, `3`
  - `expire` variants: empty, `0`, `1`
  - one custom min/max/warn profile (`myuser2`)
- **Dependencies:** Username alignment with `/etc/passwd` is required; semantics interpreted by `chage` and shadow library routines.
- **Integration role:** Encodes edge cases likely targeted by `38_chage_interactive-I-1` (interactive handling of inactivity/expiry boundaries).
- **Risks:** Uses legacy MD5-style hashes (`$1$...`) and mixed lock markers (`*`, `!`), which are fine for fixtures but not production-safe; malformed field edits would directly break test expectations.
- **Study notes:** This file carries the meaningful test matrix; other config files mostly scaffold environment realism.

