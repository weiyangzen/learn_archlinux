# Research: sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/config/etc/gshadow

Source group: `group-005042-6ff2d6030fed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/config/etc/group`
- **Purpose:** Fixture for legacy group database input to a `grpconv`-style conversion test.
- **Important symbols/config:** Uses `name:passwd:GID:members` format. Most groups use `x`; key case is `foo:$1$foogroupPassword:1000:` (hash stored in `/etc/group`), plus `users:x:100:foo` membership.
- **Dependencies:** Must be interpreted together with matching [`gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/config/etc/gshadow ), and indirectly passwd identities.
- **Integration role:** Primary source for group password migration behavior; likely validates copying legacy group password into secure storage when `gshadow` already exists.
- **Risks:** World-readable group password hash is insecure by design (legacy state). `foo` appears as group/member data but not in `passwd`, so identity consistency is intentionally imperfect.
- **Study notes:** This file encodes the pre-conversion condition; `foo` is the focal entry.

### `sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/config/etc/gshadow`
- **Purpose:** Existing secure group database fixture for the same conversion scenario.
- **Important symbols/config:** `name:passwd:admins:members` format. Most entries are `*` (locked/no password). `crontab`, `Debian-exim`, and `foo` are set to `x`, which is the notable pre-conversion marker state.
- **Dependencies:** Name alignment with [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/config/etc/group ) is critical.
- **Integration role:** Tests behavior when `gshadow` already exists, specifically whether `foo`’s password data from `group` is copied/normalized correctly rather than recreated from scratch.
- **Risks:** Divergence between `group` and `gshadow` password fields can cause auth/administration ambiguity; this fixture intentionally stresses that edge.
- **Study notes:** Compare `foo` across both files first; that pair likely defines expected assertion logic.

### `sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/config/etc/passwd`
- **Purpose:** Baseline user account database fixture for the test environment.
- **Important symbols/config:** Standard `name:x:UID:GID:gecos:home:shell`; no `foo` user exists, while many system accounts map to low UIDs/GIDs.
- **Dependencies:** Pairs with [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/config/etc/shadow ) for user password state and with group GIDs for consistency.
- **Integration role:** Environmental context for account/group tooling; likely not the direct mutation target of `grpconv` but needed for realistic `/etc` set.
- **Risks:** Group member `foo` without passwd entry is an inconsistency that may expose tool behavior on dangling members.
- **Study notes:** Treat as supporting fixture; main conversion signal is still in `group`/`gshadow`.

### `sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/config/etc/shadow`
- **Purpose:** Secure user password database companion to `passwd` in the fixture.
- **Important symbols/config:** Standard shadow fields; `root` has hash, most system users `*` (locked), `Debian-exim` uses `!` (disabled login).
- **Dependencies:** Must align by username with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/convtools/05_grpconv_copy_passwd_existing_gshadow/config/etc/passwd ).
- **Integration role:** Completes realistic auth dataset so conversion tool runs in a full account context.
- **Risks:** If user/shadow alignment breaks, unrelated failures could mask group-conversion assertions.
- **Study notes:** No direct `foo` entry here reinforces that test focus is group password migration, not user password migration.

