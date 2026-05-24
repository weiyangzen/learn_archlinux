# Research: sources/base-system/shadow/tests/log/lastlog/09_lastlog-u_range/config/etc/gshadow

Source group: `group-006545-b1ec0bd9d481`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group` (`.../09_lastlog-u_range/...`)
- **Purpose:** Group database fixture for a `shadow` test case (inferred from path: `tests/log/lastlog/09_lastlog-u_range`), providing system + regular groups around UID/GID boundaries.
- **Important symbols/configuration:** Standard `/etc/group` format `name:x:GID:members`; notable entries include `foo:x:1000:`, `users:x:100:foo`, many classic system groups, and `nogroup:x:65534:`.
- **Dependencies:** Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group names/membership semantics.
- **Integration role:** Supplies supplementary group membership context while `lastlog`-related tests focus on user ranges.
- **Risks/edge cases:** Some user primary GIDs in `passwd` (`1001`, `1002`) have no matching group here; membership can intentionally diverge from `gshadow`, which can expose parser/consistency behavior.
- **Study notes:** Track how test logic handles missing primary groups, large/nonsystem IDs, and cross-file membership mismatch.

## `config/etc/gshadow` (`.../09_lastlog-u_range/...`)
- **Purpose:** Shadowed group metadata fixture paired with `group`, including group passwords/admin/member fields.
- **Important symbols/configuration:** `/etc/gshadow` format `name:passwd:admins:members`; mostly `*` (disabled), but `crontab:x::` and `Debian-exim:x::` use `x`; examples with explicit admins/members include `fax:*:foo:foo`, `cdrom:*:foo:foo`.
- **Dependencies:** Name-level parity with `/etc/group`; effective group membership resolution may require reconciling both files.
- **Integration role:** Tests code paths that parse secure group metadata and disagreement cases versus `/etc/group`.
- **Risks/edge cases:** Intentional inconsistencies (`tty`, `cdrom`, `users`, etc.) can trigger divergent behavior depending on whether code trusts `group`, `gshadow`, or merge logic.
- **Study notes:** Verify whether tested components read `gshadow` at all for `lastlog` workflows, and document precedence rules if both files disagree.

## `config/etc/passwd` (`.../09_lastlog-u_range/...`)
- **Purpose:** User account fixture used by the `lastlog -u range` scenario.
- **Important symbols/configuration:** `/etc/passwd` format `name:x:UID:GID:gecos:home:shell`; key non-system users: `foo(1000)`, `bar(1001)`, `baz(1002)`; includes `nobody(65534)` and service accounts.
- **Dependencies:** Must match usernames in `/etc/shadow`; primary GIDs should exist in `/etc/group` (not always true here).
- **Integration role:** Core identity source for UID-range selection in test logic.
- **Risks/edge cases:** `bar`/`baz` primary groups (`1001`,`1002`) are missing in `group`; file order is noncanonical (e.g., `bar` placed early), useful for catching assumptions about sorting.
- **Study notes:** Confirm range parsing around 1000+ UIDs, treatment of service/non-login accounts, and robustness to absent primary group records.

## `config/etc/shadow` (`.../09_lastlog-u_range/...`)
- **Purpose:** Password-aging/auth-state fixture corresponding to `passwd` users.
- **Important symbols/configuration:** `/etc/shadow` format `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-style hash (`$1$...`), many system accounts use `*`, and `bar/foo/baz/Debian-exim` use `!` (locked).
- **Dependencies:** Username parity with `/etc/passwd`; auth state can influence whether accounts are considered active/loggable in related tooling.
- **Integration role:** Provides realistic account states while UID-range behavior is tested.
- **Risks/edge cases:** Mixed lock markers (`*` vs `!`) and aging fields can reveal parser differences; embedded static hash in fixtures can be sensitive if reused outside tests.
- **Study notes:** Check whether `lastlog` test code ignores password state or filters by account usability; verify handling of locked users inside requested UID ranges.

