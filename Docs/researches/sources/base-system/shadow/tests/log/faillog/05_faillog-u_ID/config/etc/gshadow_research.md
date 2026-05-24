# Research: sources/base-system/shadow/tests/log/faillog/05_faillog-u_ID/config/etc/gshadow

Source group: `group-006322-6d406f25e06a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/05_faillog-u_ID/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for a `shadow` test case targeting `faillog -u ID` behavior with realistic system/user groups.
- **Important symbols/configuration:** Standard group format `name:x:GID:members`; includes system groups (`0..102`, `65534`) plus user group `foo:x:1000:` and membership cases for `foo` (for example `adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies:** Must align with UID/GID entities in `passwd`; group names are expected to pair with `gshadow` entries.
- **Integration role:** Provides supplementary identity context while `faillog` resolves numeric IDs; helps ensure test environment resembles a real `/etc` namespace.
- **Risks/edge cases:** Membership mismatches vs `gshadow` (for example `tty`/`users`) may be intentional but can confuse assumptions if a test expects strict consistency.
- **Study notes:** Focus on GID mapping and secondary memberships for `foo`; this fixture is more about identity topology than authentication.

### `sources/base-system/shadow/tests/log/faillog/05_faillog-u_ID/config/etc/gshadow`
- **Purpose:** Companion `/etc/gshadow` fixture for secure group metadata in the same `faillog` test setup.
- **Important symbols/configuration:** Format `group:passwd:admins:members`; mostly `*` (disabled/placeholder), with notable `x` for `crontab` and `Debian-exim`; explicit admin/member examples (`fax:*:foo:foo`, `cdrom:*:foo:foo`).
- **Dependencies:** Mirrors `group` names; semantic pairing with `/etc/group` determines whether group databases are coherent.
- **Integration role:** Completes NSS/group database realism so tools in the `shadow` suite run against full expected files.
- **Risks/edge cases:** Divergence from `/etc/group` member lists can trigger warnings in group-management tooling; test behavior should not assume strict parity unless explicitly validated.
- **Study notes:** Track which entries use `*` vs `x` and where admins/members are populated, since these choices often encode negative/edge-path test intent.

### `sources/base-system/shadow/tests/log/faillog/05_faillog-u_ID/config/etc/passwd`
- **Purpose:** Core account database fixture for resolving usernames, UIDs, primary GIDs, homes, and shells during `faillog -u ID` tests.
- **Important symbols/configuration:** Format `user:x:UID:GID:gecos:home:shell`; includes target-style regular users `foo(1000)`, `bar(1001)`, `baz(1002)` plus system accounts and `nobody(65534)`.
- **Dependencies:** UIDs/GIDs should correspond to `group`; account lock/auth state is delegated to `shadow`.
- **Integration role:** Primary source for numeric-ID to account resolution, which is central to `-u ID` path testing.
- **Risks/edge cases:** Mixed shells (`/bin/sh`, `/bin/bash`, `/bin/false`) and non-login service users can affect expectations if tests accidentally assume interactive login accounts only.
- **Study notes:** For `faillog -u ID`, the high-value rows are the three user IDs 1000–1002 and any boundary/system IDs used in negative tests.

### `sources/base-system/shadow/tests/log/faillog/05_faillog-u_ID/config/etc/shadow`
- **Purpose:** Password/aging fixture controlling authentication state for accounts referenced in `passwd`.
- **Important symbols/configuration:** Format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has an MD5-style hash (`$1$...`), many service users use `*`, and several users (`bar`, `Debian-exim`, `foo`, `baz`) are locked with `!`.
- **Dependencies:** Username keys must match `passwd`; authentication semantics rely on marker meanings (`*`/`!` vs real hash).
- **Integration role:** Enables tests to distinguish resolvable accounts from authentically usable ones, relevant when `faillog` interacts with login-failure records.
- **Risks/edge cases:** Locked accounts may yield no meaningful auth attempts in broader flows; MD5 hash is weak by modern standards but acceptable as test data.
- **Study notes:** Understand `*` (non-login/disabled) versus `!` (locked) and aging defaults (`0:99999:7`) to interpret why some IDs may exist but not authenticate.

