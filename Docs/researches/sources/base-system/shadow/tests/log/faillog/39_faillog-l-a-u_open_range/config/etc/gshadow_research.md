# Research: sources/base-system/shadow/tests/log/faillog/39_faillog-l-a-u_open_range/config/etc/gshadow

Source group: `group-006446-580342b0f7e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Test fixture for UNIX group database used by `shadow` test `39_faillog-l-a-u_open_range`; defines GID map and supplementary memberships.
- **Important symbols/config:** Standard `name:x:GID:members` layout. Key test actors: `foo` group (`GID 1000`), `users` (`GID 100` with member `foo`), and many system groups (`0..102`, `65534`).
- **Dependencies:** Must align with `/etc/passwd` primary GIDs and is paired with `/etc/gshadow` for secure group metadata.
- **Integration role:** Supplies membership context when tooling resolves user/group identity during faillog-related user-range operations.
- **Risks:** Contains deliberate-looking asymmetries vs `gshadow` (e.g., `tty`, `cdrom`, `users`) that can break assumptions in code expecting strict parity.
- **Study notes:** Focus on how parser/logic handles mixed system + regular accounts and sparse membership lists.

### `config/etc/gshadow`
- **Purpose:** Secure group metadata fixture (`/etc/group` companion) for the same test scenario.
- **Important symbols/config:** `group:passwd:admins:members` format. Most entries use `*`, but `crontab` and `Debian-exim` use `x`; some groups assign `foo` as admin/member (`fax`, `cdrom`, `tty`).
- **Dependencies:** Consumed together with `/etc/group`; membership/administration semantics may differ intentionally.
- **Integration role:** Exercises code paths that read shadow-group records, especially where secure metadata diverges from plain group entries.
- **Risks:** Non-uniform password markers (`*` vs `x`) and mismatched member lists can expose fragile normalization logic.
- **Study notes:** Check whether test expects precedence rules between `group` and `gshadow` membership sources.

### `config/etc/passwd`
- **Purpose:** Account database fixture defining login names, UIDs/GIDs, homes, and shells for faillog user-selection testing.
- **Important symbols/config:** `name:x:UID:GID:gecos:home:shell`. Regular users of interest: `foo(1000)`, `bar(1001)`, `baz(1002)`. Includes system users and `nobody(65534)`.
- **Dependencies:** Primary group IDs should exist in `/etc/group`; authentication state comes from `/etc/shadow`.
- **Integration role:** Core source for UID-range/open-range behavior (the test name suggests `-u` range handling), plus `-a` all-user style traversal.
- **Risks:** Mixed shells (`/bin/false`, `/bin/sync`, `/bin/sh`) and mixed account types can cause filtering differences if code assumes “interactive users only.”
- **Study notes:** Track how UID boundaries include/exclude system IDs and how order in file affects iteration behavior.

### `config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `passwd` for the same faillog test.
- **Important symbols/config:** `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`. Notable states: `root` has hash, many system users `*`, `bar`/`Debian-exim` use `!` (locked), `foo`/`baz` have simple placeholder passwords (`a`, `b`).
- **Dependencies:** Usernames must match `/etc/passwd`; aging fields provide additional account-state context.
- **Integration role:** Lets tests cover faillog behavior across unlocked, locked, and non-login-style accounts while iterating user ranges.
- **Risks:** Simplified/weak password values are test-only and can mislead if reused outside fixture context.
- **Study notes:** Compare treatment of `*` vs `!` in any account eligibility logic used by faillog-related commands.

