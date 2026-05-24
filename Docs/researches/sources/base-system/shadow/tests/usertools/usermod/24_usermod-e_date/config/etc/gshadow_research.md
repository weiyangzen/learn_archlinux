# Research: sources/base-system/shadow/tests/usertools/usermod/24_usermod-e_date/config/etc/gshadow

Source group: `group-008107-b9aaab55e955`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for `usermod` test `24_usermod-e_date`; defines group IDs and supplemental memberships before running the test.
- **Important symbols/configuration:** Standard `/etc/group` format `name:passwd:GID:user_list`. Notable test user/group entries: `foo:x:1000:` and memberships like `adm` (`root,foo`), `lp` (`foo,root`), `users` (`foo`), `fax` (`foo`), `floppy` (`foo`).
- **Dependencies:** Must align with `passwd` users and `gshadow` group names for coherent account/group state.
- **Integration role:** Supplies pre-test supplemental group membership context while `usermod` primarily targets account expiration (`-e`) in `shadow`.
- **Risks:** Deliberate or accidental cross-file mismatches can affect test behavior; membership semantics may differ if harness validates `group` vs `gshadow` consistency strictly.
- **Study notes:** Includes many distro-like system groups to keep fixture realistic, with `foo` mixed into selected groups to ensure non-trivial state.

### `config/etc/gshadow`
- **Purpose:** Secure group database companion fixture for the same test scenario.
- **Important symbols/configuration:** `/etc/gshadow` format `name:passwd:admins:members`. Most entries are locked (`*`), some use `x` (`crontab`, `Debian-exim`). Examples with explicit admins/members: `fax:*:foo:foo`, `cdrom:*:foo:foo`, `adm:*::root,foo`.
- **Dependencies:** Must map group names in `group`; user names should exist in `passwd`/`shadow`.
- **Integration role:** Provides group-admin/member metadata that may be read by tooling around account/group maintenance during tests.
- **Risks:** Several entries differ from `group` membership presentation (e.g., `tty`, `users`), which may be intentional for robustness but can confuse assumptions about canonical membership source.
- **Study notes:** Presence of mixed lock markers (`*`, `x`) can be useful for testing parser tolerance across realistic variants.

### `config/etc/passwd`
- **Purpose:** Account identity fixture used by `usermod` test setup.
- **Important symbols/configuration:** `/etc/passwd` format `login:passwd:UID:GID:GECOS:home:shell`. Target user appears as `foo:x:1000:1000::/home/foo:/bin/false`; includes typical system accounts and `Debian-exim`.
- **Dependencies:** Usernames must correspond to `shadow`; primary GIDs should exist in `group`.
- **Integration role:** Defines stable UID/GID and shell/home context while expiration-related behavior is expected to be validated via `shadow`.
- **Risks:** Non-login shells (`/bin/false`) and minimal GECOS/home assumptions can hide behavior unrelated to expiration; test harness must avoid relying on interactive login semantics.
- **Study notes:** `foo` is clearly the non-system test principal (UID/GID 1000), likely the subject of `usermod -e` actions.

### `config/etc/shadow`
- **Purpose:** Password aging/expiry fixture central to `usermod -e` date testing.
- **Important symbols/configuration:** `/etc/shadow` format `login:passwd:lastchg:min:max:warn:inactive:expire:flag`. `foo` entry is `foo:blahblah:12977:0:99999:7::42:` where `expire=42` (8th field) is the key expiration-day value. `Debian-exim` uses `!` (locked), many system users use `*`.
- **Dependencies:** Must match usernames in `passwd`; expiration updates by `usermod` should preserve unrelated fields.
- **Integration role:** Primary assertion surface for this test case: `usermod -e` should rewrite the `expire` field for the target user.
- **Risks:** Epoch-day handling is sensitive to parsing/format conversion logic; malformed/non-crypt password placeholder (`blahblah`) is fine for fixture use but unsuitable outside tests.
- **Study notes:** `foo` already has a finite expire day, suggesting this case likely verifies changing an existing expiration rather than setting one from empty.

