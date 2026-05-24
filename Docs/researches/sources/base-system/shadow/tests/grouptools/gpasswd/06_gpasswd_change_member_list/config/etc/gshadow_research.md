# Research: sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/config/etc/gshadow

Source group: `group-005767-885bdd2039e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- Purpose: Primary group database fixture for `gpasswd` member-list change tests (`06_gpasswd_change_member_list`).
- Important symbols/config: `users:x:100:foo,bin` is the key mutable target entry; `foo:x:1000:` provides a dedicated group for user `foo`; many standard system groups are present to resemble a real distro baseline.
- Dependencies: Must stay consistent with [`gshadow`](./sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/config/etc/gshadow) member/admin fields and with [`passwd`](./sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/config/etc/passwd) user identities (`foo`, `bin`).
- Integration role: Input state consumed by grouptools test harness; `gpasswd` is expected to edit membership here and in `gshadow` atomically.
- Risks: Any mismatch of `users` membership vs `gshadow` can cause false failures or hide sync bugs; duplicate GIDs (intentional here: `users` at 100, `foo` at 1000) should not be altered accidentally.
- Study notes: Focus on before/after diffs of `users` line to verify list replacement semantics and ordering behavior.

### `config/etc/gshadow`
- Purpose: Shadow-group fixture paired with `/etc/group`, holding secure group metadata for the same test case.
- Important symbols/config: `users:*::foo,bin` mirrors visible group membership; most groups use `*` (no valid group password), while `crontab` and `Debian-exim` use `x` placeholders.
- Dependencies: Must mirror membership from [`group`](./sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/config/etc/group); user names must exist in [`passwd`](./sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/config/etc/passwd).
- Integration role: Verifies `gpasswd` updates shadow-side member list in lockstep with `/etc/group`.
- Risks: Drift between `group` and `gshadow` member lists can break NSS behavior and invalidate test conclusions about tool correctness.
- Study notes: In this case, the `users` entry is the critical assertion point; admin field is empty, so test isolates member-list mutation only.

### `config/etc/passwd`
- Purpose: User account fixture providing identity namespace referenced by group membership tests.
- Important symbols/config: `bin` (UID 2) and `foo` (UID 1000) exist, enabling `users` membership `foo,bin`; service/system accounts provide realistic background entries.
- Dependencies: Referenced indirectly by `gpasswd`/group utilities for user existence validation; tied to [`shadow`](./sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/config/etc/shadow) for password state.
- Integration role: Establishes valid principals so member-list operations are meaningful and not rejected as unknown users.
- Risks: Removing/renaming `foo` or `bin` would convert this from membership-change testing into user-validation failure testing.
- Study notes: `foo` has shell `/bin/false` and empty gecos/home fields, signaling this is a test principal rather than a login user.

### `config/etc/shadow`
- Purpose: Password-aging/auth fixture paired with `/etc/passwd`; mostly inert for member-list mutation but needed for coherent account database.
- Important symbols/config: `root` has an MD5-style hash (`$1$...`), most system users are locked with `*`, `Debian-exim`/`foo` use `!` lock marker.
- Dependencies: Username alignment with [`passwd`](./sources/base-system/shadow/tests/grouptools/gpasswd/06_gpasswd_change_member_list/config/etc/passwd) is required for account database consistency.
- Integration role: Supports test environment realism so account/group tools run against a complete `/etc`-style dataset.
- Risks: Auth-field inconsistencies are usually out-of-scope for this case but can still cause harness/setup failures if parsers enforce strict validity.
- Study notes: For this specific `gpasswd` scenario, `shadow` is contextual scaffolding; membership assertions should remain centered on `group` + `gshadow`.

