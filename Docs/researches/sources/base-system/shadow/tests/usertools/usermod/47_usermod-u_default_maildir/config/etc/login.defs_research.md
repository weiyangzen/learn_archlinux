# Research: sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/config/etc/login.defs

Source group: `group-008201-03779386637f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/config/etc/group`
- **Purpose:** Group database fixture for the `usermod` test case; provides deterministic GID/name mapping and supplementary membership.
- **Important symbols/config:** Standard system groups plus test-relevant entries like `foo:x:1000:` and `users:x:100:`; mostly empty member lists.
- **Dependencies:** Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group names/order.
- **Integration role:** Used by shadow utilities during test execution to resolve primary/supplementary group state while modifying user metadata.
- **Risks:** Any mismatch with `passwd`/`gshadow` (missing group, different GID) can cause false failures unrelated to the target `usermod -u` behavior.
- **Study notes:** `foo` exists as a dedicated group (`gid 1000`), aligning with user-private-group style setups.

### `sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/config/etc/gshadow`
- **Purpose:** Secure group database companion fixture to `/etc/group`.
- **Important symbols/config:** Group admin/member fields are mostly empty; passwords are mostly `*` (disabled), with a few `x` placeholders (`crontab`, `Debian-exim`).
- **Dependencies:** Name-level parity with `/etc/group` is required; shadow tools expect both files to describe the same group set.
- **Integration role:** Ensures `usermod` and related group-handling code paths can parse/update group-shadow state in a realistic Debian-like baseline.
- **Risks:** Divergence from `/etc/group` may trigger parser or consistency errors that mask the maildir-focused test intent.
- **Study notes:** `foo:*::` confirms the test user’s group has no special admin/member metadata.

### `sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/config/etc/login.defs`
- **Purpose:** Central policy fixture controlling shadow utility defaults and behaviors in the test environment.
- **Important symbols/config:**  
  - `MAIL_DIR` and `MAIL_FILE` are commented out despite comments labeling mail settings as required.  
  - `UID_MIN/GID_MIN=1000`, `UID_MAX/GID_MAX=60000`.  
  - `USERGROUPS_ENAB yes`, `UMASK 022`, `PASS_MAX_DAYS 99999`, etc.
- **Dependencies:** Read by `usermod`/`useradd` library code (`login.defs` parser) to determine operational defaults and side effects.
- **Integration role:** For this test (`u_default_maildir`), absence of explicit `MAIL_DIR/MAIL_FILE` is likely the key condition to exercise default mail-spool logic.
- **Risks:** Mail behavior may become implementation- or distro-default sensitive when explicit mail settings are omitted; test assertions must account for that.
- **Study notes:** Most options are baseline noise for realism; focus review on mail-related comments/settings and ID-range policies.

### `sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/config/etc/passwd`
- **Purpose:** User account fixture supplying identity, UID/GID, home, and shell data.
- **Important symbols/config:** Test account `foo:x:1000:1000::/home/foo:/bin/false`; service/system accounts mirror common Debian layout.
- **Dependencies:**  
  - Primary GID values must exist in `/etc/group`.  
  - User names must match `/etc/shadow`.
- **Integration role:** `usermod -u` operates primarily on this file (and related files), so this is the authoritative pre-change UID state.
- **Risks:** Inconsistent UID/GID/user presence across files can produce collateral failures; `/bin/false` shells for some accounts are intentional and should not be “fixed.”
- **Study notes:** `foo` is non-login (`/bin/false`) but still valid for metadata mutation tests.

### `sources/base-system/shadow/tests/usertools/usermod/47_usermod-u_default_maildir/config/etc/shadow`
- **Purpose:** Password-aging and account-lock fixture paired with `/etc/passwd`.
- **Important symbols/config:** `foo:!` and `Debian-exim:!` are locked; many system users have `*`; root has a legacy hash; aging fields are populated.
- **Dependencies:** Username parity with `/etc/passwd` is mandatory for shadow-aware tools.
- **Integration role:** Lets `usermod` run in an environment with realistic shadow semantics while the test targets UID/maildir behavior.
- **Risks:** If entries are removed or reordered unexpectedly, tool behavior may shift (lookup/update paths), obscuring the test’s intended signal.
- **Study notes:** `foo` being locked reduces authentication side effects; this fixture is about account metadata integrity, not login success.

