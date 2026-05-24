# Research: sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/data/gshadow

Source group: `group-007940-e170ece8f978`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/data/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/data/group)
- **Purpose:** Fixture for `/etc/group` state in a `useradd` test scenario.
- **Important symbols/config:** Standard `name:passwd:GID:members` entries; mostly system groups plus `users` (GID 100), `nogroup` (65534), and `foo` (GID 1000). `x` indicates group password data is shadowed to `gshadow`.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and with group names in `gshadow`.
- **Integration role:** Provides group-resolution context for account operations in the `61_useradd-K` test.
- **Risks:** Any GID/name drift vs `passwd`/`gshadow` can cause failures unrelated to the `-K` behavior under test.
- **Study notes:** Presence of a preexisting regular group `foo:1000` suggests the test is not a “fresh system” case.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/data/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/data/gshadow)
- **Purpose:** Fixture for `/etc/gshadow` (secure group auth/admin/member metadata).
- **Important symbols/config:** Format `name:passwd:admins:members`; most entries are `*` (locked/unusable group password). `crontab` and `Debian-exim` use `x`; `foo` uses `!` (locked).
- **Dependencies:** Mirrors group names from `group`; parsed jointly by shadow-utils during group/account updates.
- **Integration role:** Ensures group shadow state exists and is coherent when `useradd` logic touches group data.
- **Risks:** Missing or mismatched rows vs `group` can make test outcomes ambiguous (integrity error vs target behavior).
- **Study notes:** Empty admin/member fields across all rows keep this fixture focused on structural consistency, not membership logic.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/data/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/data/passwd)
- **Purpose:** Fixture for `/etc/passwd` baseline users.
- **Important symbols/config:** Format `name:passwd:uid:gid:gecos:home:shell`; `x` means password hash lives in `shadow`. Includes system users and `foo:x:1000:1000::/tmp/foo:/bin/foobar`.
- **Dependencies:** UID/GID and usernames must align with `shadow` and `group`.
- **Integration role:** Defines account identity/home/shell values that `useradd` and related tests read/update.
- **Risks:** Nonstandard shell `/bin/foobar` is likely intentional; if a test unexpectedly validates shell existence, this can become a confounder.
- **Study notes:** `foo` is pre-seeded as an existing non-system user, useful for boundary/collision or default-policy tests.

### FILE: [sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/data/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/data/shadow)
- **Purpose:** Fixture for `/etc/shadow` password and aging policy state.
- **Important symbols/config:** Format `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`. `*`/`!` mark locked passwords. `foo:!:@TODAY@:0:42:7:12:13849:` contains a dynamic `@TODAY@` token and explicit aging values (`max=42`, `warn=7`, `inactive=12`).
- **Dependencies:** Must match usernames in `passwd`; date token likely substituted by test harness at runtime.
- **Integration role:** Core evidence file for `useradd -K`-style overrides, since `-K` commonly targets login/shadow defaults.
- **Risks:** If `@TODAY@` substitution fails, test becomes date-format dependent and brittle. Aging-field misalignment can mask the actual option behavior being tested.
- **Study notes:** This file carries the strongest signal for the `61_useradd-K` intent: verifying shadow aging/default override effects rather than only account creation.

