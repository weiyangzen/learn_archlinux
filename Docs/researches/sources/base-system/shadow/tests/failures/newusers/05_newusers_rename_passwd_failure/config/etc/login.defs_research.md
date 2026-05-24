# Research: sources/base-system/shadow/tests/failures/newusers/05_newusers_rename_passwd_failure/config/etc/login.defs

Source group: `group-005388-cdfd44565281`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/newusers/05_newusers_rename_passwd_failure/config/etc/group`
- **Purpose:** Test fixture for `/etc/group` in a `newusers` failure scenario; provides a mostly Debian-like baseline plus a custom test group.
- **Important symbols/config:**
  - System groups with fixed low GIDs (`root:0`, `daemon:1`, etc.).
  - Regular-user range marker via `users:x:100`.
  - Custom entry `foo:x:1000:` aligns with test user `foo`.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Used by shadow test harness as the group database state before/after `newusers` actions.
- **Risks:** Any mismatch with `passwd/gshadow` can cause failures unrelated to the intended rename-passwd failure path.
- **Study notes:** Group membership lists are empty, so tests likely focus on account/group existence and ID mapping, not supplementary memberships.

### `sources/base-system/shadow/tests/failures/newusers/05_newusers_rename_passwd_failure/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for the same failure test.
- **Important symbols/config:**
  - Most groups have `*` in password field (no usable group password).
  - `crontab` and `Debian-exim` use `x`, signaling indirection/managed password handling.
  - `foo:*::` exists, matching `group`.
- **Dependencies:** Name-level parity with `/etc/group` is required; shadow tools expect both files to remain synchronized.
- **Integration role:** Lets the test validate behavior when group-shadow metadata coexists with passwd/shadow updates.
- **Risks:** Divergence from `/etc/group` can trigger consistency errors, masking the target failure condition.
- **Study notes:** Admin/member columns are empty across entries; fixture minimizes unrelated group-management complexity.

### `sources/base-system/shadow/tests/failures/newusers/05_newusers_rename_passwd_failure/config/etc/login.defs`
- **Purpose:** Global shadow/login policy config used to make account-management behavior deterministic in tests.
- **Important symbols/config (likely relevant to `newusers`):**
  - `UID_MIN 1000`, `UID_MAX 60000`
  - `GID_MIN 100`, `GID_MAX 60000`
  - `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`
  - `USERGROUPS_ENAB yes`
  - `MAIL_DIR /var/mail`
- **Dependencies:** Parsed by shadow utilities (`newusers`, `useradd`-family behavior); interacts with passwd/shadow generation rules.
- **Integration role:** Supplies policy defaults while the test manipulates account files under `config/etc`.
- **Risks:** Large file includes many legacy/obsolete comments/options; accidental edits to key numeric limits can change test semantics unexpectedly.
- **Study notes:** This appears to be a near-stock Debian-style `login.defs`, suggesting the failure target is not policy parsing but file-update/rename behavior.

### `sources/base-system/shadow/tests/failures/newusers/05_newusers_rename_passwd_failure/config/etc/passwd`
- **Purpose:** Primary account database fixture before invoking `newusers` in a failure-path test.
- **Important symbols/config:**
  - Standard system accounts plus custom user `foo`.
  - `foo:abc:1000:1000::/nonexistent:/bin/sh` is notable: password token is in `passwd` field (not `x`), unlike typical shadow setups.
  - `foo` GID `1000` matches `group` entry `foo:x:1000:`.
- **Dependencies:** Must stay aligned with `/etc/shadow` (same usernames) and `/etc/group` (primary GIDs).
- **Integration role:** One of the files likely targeted by atomic rewrite/rename logic in `newusers`; this test name suggests passwd rename failure handling is under test.
- **Risks:** The unusual `foo` password field vs. shadow lock state can be intentional; changing it may invalidate expected failure assertions.
- **Study notes:** Presence of Debian-like baseline accounts indicates fixture is designed to resemble a real system, with one crafted edge user.

### `sources/base-system/shadow/tests/failures/newusers/05_newusers_rename_passwd_failure/config/etc/shadow`
- **Purpose:** Secure password-aging database fixture paired with `passwd`.
- **Important symbols/config:**
  - Most service accounts are locked (`*`).
  - `Debian-exim:!` and `foo:!` are explicitly locked.
  - Root has a legacy MD5-crypt hash (`$1$...`) and aging fields (`12991:0:99999:7`).
- **Dependencies:** Username parity with `/etc/passwd` is essential; aging semantics influenced by `login.defs` defaults.
- **Integration role:** Ensures `newusers` operations are tested in a shadow-enabled environment, not passwd-only mode.
- **Risks:** Root hash format and mixed lock markers are legacy-like; if test code assumes modern hash policy, behavior can differ across builds/config flags.
- **Study notes:** `foo` is locked here while passwd contains `abc`; this inconsistency is likely deliberate fixture state for robustness/failure-path validation.

