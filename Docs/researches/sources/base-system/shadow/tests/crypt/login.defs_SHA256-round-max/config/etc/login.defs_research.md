# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/config/etc/login.defs

Source group: `group-005149-a9731d79c20d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/config/etc/group`
- **Purpose:** Fixture group database for the `shadow` crypt test environment.
- **Important symbols/config:** Canonical system groups (`root`, `daemon`, `tty`, `sudo`, etc.), plus `crontab` (GID 101) and `Debian-exim` (GID 102).
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Provides deterministic group resolution for account operations during test execution.
- **Risks:** Any GID/name drift versus `passwd`/`gshadow` can cause lookup or ownership mismatches in tests.
- **Study notes:** No regular-user group entries; this is a minimal system-account fixture.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/config/etc/gshadow`
- **Purpose:** Shadowed group-security companion to `/etc/group`.
- **Important symbols/config:** Mostly `*`-locked group passwords; `crontab` and `Debian-exim` use `x` in password field.
- **Dependencies:** Must mirror group names in `/etc/group`.
- **Integration role:** Ensures tools that read secure group metadata have complete fixture data.
- **Risks:** Nonuniform password markers (`*` vs `x`) are an edge condition; changing them may alter group-auth behavior.
- **Study notes:** Members/admin fields are empty throughout, consistent with a stripped test fixture.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/config/etc/login.defs`
- **Purpose:** Central policy file under test, especially crypt method/round handling.
- **Important symbols/config:** `ENCRYPT_METHOD SHA256`; `SHA_CRYPT_MAX_ROUNDS 7000`; `SHA_CRYPT_MIN_ROUNDS` intentionally commented. Also includes defaults for UID/GID ranges, PATH, retries/timeouts, password aging.
- **Dependencies:** Consumed by `shadow` utilities (`useradd`, `passwd`/`chpasswd` paths) and interacts with PAM-backed auth flow.
- **Integration role:** Defines the expected hashing policy for newly generated password hashes in this test scenario.
- **Risks:** Many settings are marked PAM-obsoleted; tests must target options still honored by the invoked tools. Ambiguity can occur if PAM/test harness overrides behavior.
- **Study notes:** This fixture is Debian-flavored and intentionally verbose; crypt-related assertions should focus on SHA256 + max-round semantics.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/config/etc/passwd`
- **Purpose:** Fixture account registry corresponding to system users.
- **Important symbols/config:** Standard service accounts; `root` uses `/bin/bash`; many service users use `/bin/sh`; `Debian-exim` uses `/bin/false`.
- **Dependencies:** UID/GID mappings must align with `/etc/group`; password placeholders (`x`) delegate to `/etc/shadow`.
- **Integration role:** Provides account identities for crypt/account-management test operations.
- **Risks:** Missing normal users (`UID >= 1000`) limits coverage to system-account behavior unless tests create users dynamically.
- **Study notes:** Account set is intentionally minimal and stable for deterministic test outcomes.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/config/etc/shadow`
- **Purpose:** Secure password/aging fixture backing `/etc/passwd`.
- **Important symbols/config:** `root` has hash `$1$...` (MD5-style prefix), while most others are locked (`*`), and `Debian-exim` is disabled (`!`). Aging fields mostly `0:99999:7`.
- **Dependencies:** Username parity with `/etc/passwd`; aging policy coheres with `login.defs` defaults.
- **Integration role:** Baseline credential state for tests that may modify or validate newly generated hashes.
- **Risks:** Existing root hash algorithm differs from `ENCRYPT_METHOD SHA256`; if a test assumes all preexisting hashes follow `login.defs`, it will fail. This may be intentional fixture design.
- **Study notes:** Distinguish “existing hash format” from “new hash generation policy” when analyzing failures in this test set.

