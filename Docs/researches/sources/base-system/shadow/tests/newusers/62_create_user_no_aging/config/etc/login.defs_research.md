# Research: sources/base-system/shadow/tests/newusers/62_create_user_no_aging/config/etc/login.defs

Source group: `group-006832-4af5027ffbb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/62_create_user_no_aging/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `newusers` test case (`62_create_user_no_aging`).
- **Important symbols/config:** Standard colon format `name:passwd:GID:members`; mostly system groups (low GIDs), plus `users` (100), `crontab` (101), `Debian-exim` (102), `nogroup` (65534).
- **Dependencies:** Must align with `/etc/gshadow` group names/GIDs and `/etc/passwd` primary GIDs.
- **Integration role:** Provides deterministic group database state before `newusers` runs.
- **Risks:** Any GID/name mismatch with `passwd`/`gshadow` can cause test failures unrelated to aging behavior.
- **Study notes:** No regular user-private groups yet; this helps isolate what `newusers` adds.

### `sources/base-system/shadow/tests/newusers/62_create_user_no_aging/config/etc/gshadow`
- **Purpose:** Secure group-shadow fixture paired with `group`.
- **Important symbols/config:** Format `name:password:admins:members`; most entries use `*` (locked), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must mirror group names in `/etc/group`; consumed by shadow utilities when group passwords/admins are handled.
- **Integration role:** Ensures test environment includes both public and shadow group databases.
- **Risks:** Divergence from `/etc/group` (missing/extra groups) can trigger integrity errors.
- **Study notes:** Empty admin/member fields across the board keep focus on user creation, not group admin semantics.

### `sources/base-system/shadow/tests/newusers/62_create_user_no_aging/config/etc/login.defs`
- **Purpose:** Main policy fixture controlling defaults used by shadow tools (`newusers`, `useradd`, login stack behavior).
- **Important symbols/config:**
  - Aging-related: `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, `PASS_MAX_DAYS` commented out.
  - Home/permissions: `UMASK 022`, `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`.
  - ID allocation: `UID_MIN 1000`, `UID_MAX 60000`, system UID/GID ranges 101–999.
  - Security knob: `PREVENT_NO_AUTH superuser`.
- **Dependencies:** Read by shadow utilities during account creation; interacts with `passwd`/`shadow` generated fields.
- **Integration role:** Critical for this test’s “no aging” behavior because aging defaults come from here when input omits explicit aging data.
- **Risks:** Commented `PASS_MAX_DAYS` may rely on tool defaults; behavior can differ if upstream defaults change.
- **Study notes:** This file is broad, but only a subset affects `newusers`; focus on PASS_*, UMASK/HOME, UID/GID ranges.

### `sources/base-system/shadow/tests/newusers/62_create_user_no_aging/config/etc/passwd`
- **Purpose:** Baseline account database fixture before test execution.
- **Important symbols/config:** Only system/service accounts present (`root`, `daemon`, `www-data`, `Debian-exim`, etc.); no human user in UID>=1000 range.
- **Dependencies:** Primary GIDs must exist in `/etc/group`; corresponding secure password state is in `/etc/shadow`.
- **Integration role:** Starting point for verifying exactly what account line(s) `newusers` adds.
- **Risks:** Changing shell/home defaults here could alter side effects and muddy test intent.
- **Study notes:** Presence of `nobody`/`nogroup` and service users gives realistic distro-like baseline without regular users.

### `sources/base-system/shadow/tests/newusers/62_create_user_no_aging/config/etc/shadow`
- **Purpose:** Secure password/aging baseline fixture paired with `passwd`.
- **Important symbols/config:** Format `login:hash:lastchg:min:max:warn:inactive:expire:reserved`; most service users have `*` (locked), `Debian-exim` has `!` (locked), `root` has empty hash, aging fields mostly `0:99999:7`.
- **Dependencies:** Must stay in sync with `/etc/passwd` usernames; parsed by shadow utilities for aging/password state.
- **Integration role:** Reference state for asserting how `newusers` writes new shadow entries under “no aging” input conditions.
- **Risks:** Root empty password is insecure outside tests; accidental production reuse would be dangerous.
- **Study notes:** Uniform aging triplet on existing users provides a clean contrast to whatever aging fields the newly created test user receives.

