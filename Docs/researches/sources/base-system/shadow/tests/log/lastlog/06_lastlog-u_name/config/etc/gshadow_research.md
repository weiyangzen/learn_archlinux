# Research: sources/base-system/shadow/tests/log/lastlog/06_lastlog-u_name/config/etc/gshadow

Source group: `group-006536-6221ed08f8b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/lastlog/06_lastlog-u_name/config/etc/group`
- **Purpose:** Group database fixture for the `lastlog` test case `06_lastlog-u_name`; provides canonical GID/name mappings and supplemental memberships.
- **Important symbols/config:** Standard `/etc/group` fields `name:passwd:GID:members`; key test actors include `foo` (user/group `1000`), `users` (`100` with member `foo`), and common system groups.
- **Dependencies:** Must align with `/etc/passwd` usernames and primary GIDs; partially mirrored by `/etc/gshadow`.
- **Integration role:** Supplies NSS-style group context for the isolated test root so account-name operations run against deterministic local files.
- **Risks/edge signals:** Intentional-looking inconsistencies vs `gshadow` (for example `tty` membership differs) can hide whether behavior is validating strict group/gshadow sync or ignoring it.
- **Study notes:** Track which groups reference `foo` and whether tested code ever consults supplementary groups for a username-only `lastlog` path.

### `sources/base-system/shadow/tests/log/lastlog/06_lastlog-u_name/config/etc/gshadow`
- **Purpose:** Shadow-group fixture paired with `/etc/group`, controlling group passwords/admin/member lists under the same test environment.
- **Important symbols/config:** `/etc/gshadow` fields `name:passwd:admins:members`; most entries are `*` (disabled group password), while `crontab`/`Debian-exim` use `x`; explicit admin/member entries exist for `adm`, `fax`, `cdrom`, `floppy`, `tty`.
- **Dependencies:** Logical companion to `/etc/group`; usernames must exist in `/etc/passwd`.
- **Integration role:** Completes the account database snapshot expected by shadow-suite tooling, even if `lastlog` itself may not require group shadow data directly.
- **Risks/edge signals:** Divergence from `/etc/group` membership may be deliberate fuzzing; if code assumes perfect sync, tests can fail for the wrong reason.
- **Study notes:** Verify whether this case exercises robustness to minor account DB skew or simply carries forward historical Debian-like fixtures.

### `sources/base-system/shadow/tests/log/lastlog/06_lastlog-u_name/config/etc/passwd`
- **Purpose:** Core identity fixture for username-to-UID resolution in `lastlog -u <name>` behavior.
- **Important symbols/config:** `/etc/passwd` fields `name:x:UID:GID:gecos:home:shell`; critical non-system users are `foo:1000`, `bar:1001`, `baz:1002`; `nobody:65534`; `Debian-exim` has non-login shell `/bin/false`.
- **Dependencies:** Must correspond to `/etc/shadow` entries and to primary GIDs present in `/etc/group`.
- **Integration role:** Primary lookup table for selecting target account(s) by username in the test case.
- **Risks/edge signals:** Mixed account types (service accounts, locked users, non-login shells, sparse UID ordering) can expose assumptions in name parsing and account filtering.
- **Study notes:** Focus on whether test assertions target exact name matching (`foo` vs absent names) rather than login eligibility.

### `sources/base-system/shadow/tests/log/lastlog/06_lastlog-u_name/config/etc/shadow`
- **Purpose:** Password-aging/auth-state fixture paired with `/etc/passwd` for complete account records in the test root.
- **Important symbols/config:** `/etc/shadow` fields `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has a real hash, many system users use `*`, and `bar`/`Debian-exim`/`foo`/`baz` are locked with `!`.
- **Dependencies:** One-to-one username correspondence with `/etc/passwd`.
- **Integration role:** Ensures account records are structurally valid for shadow-aware utilities during `lastlog` test execution.
- **Risks/edge signals:** Locked-password states might affect tools that incorrectly conflate “account exists” with “can authenticate”; old day counters (`12977`/`12991`) are fixed test data, not real-time semantics.
- **Study notes:** For `lastlog -u name`, confirm code path only needs user existence/UID and does not incorrectly gate on password lock state.

