# Research: sources/base-system/shadow/tests/usertools/19_usermod_change_supplementary_groups-unknown_numerical_group/config/etc/gshadow

Source group: `group-007383-2cfc8f5754fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Test fixture for NSS group database used by `shadow` usertools test `19_usermod_change_supplementary_groups-unknown_numerical_group`; defines baseline supplementary group memberships before `usermod` runs.
- **Important symbols/config:**
  - Format: `name:x:GID:member1,member2`.
  - Target user `foo` exists as both a user and a group (`foo:x:1000:`).
  - `foo` is initially listed in multiple supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - Contains `nogroup` with high numeric GID `65534`, relevant to numeric-group edge behavior.
- **Dependencies:** Must stay consistent with `passwd` (usernames/U/GIDs), and with `gshadow` (group names and membership/admin alignment).
- **Integration role:** Primary source `usermod` edits for supplementary group changes; test likely validates behavior when unknown numeric group IDs are requested/encountered.
- **Risks:** Divergence from `gshadow` membership can cause ambiguous test outcomes; legacy/system group set is distro-shaped and may hide assumptions if parser behavior changes.
- **Study notes:** Focus on how membership lists for `foo` change post-test and whether unknown numeric group references are rejected, ignored, or normalized.

### `config/etc/gshadow`
- **Purpose:** Shadow-group fixture paired with `group`; provides secure/admin/member metadata for each group.
- **Important symbols/config:**
  - Format: `group:passwd:admins:members`.
  - Most entries locked (`*`), some use `x` (`crontab`, `Debian-exim`), indicating mixed password-field states.
  - Membership/admin fields include `foo` for select groups (`tty`, `fax`, `cdrom`, `floppy`, etc.).
- **Dependencies:** Must mirror `group` group namespace; member/admin semantics should not contradict `group` membership expectations during usermod operations.
- **Integration role:** Ensures tests exercise both public (`/etc/group`) and shadow (`/etc/gshadow`) update paths, including consistency checks.
- **Risks:** Inconsistent member sets versus `group` may cause failures unrelated to the intended “unknown numerical group” condition.
- **Study notes:** Compare pre/post edits in both files to confirm `usermod` updates are atomic and coherent across group stores.

### `config/etc/passwd`
- **Purpose:** User account fixture for the same test scenario; supplies canonical UID/GID/home/shell data.
- **Important symbols/config:**
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - `foo:x:1000:1000::/home/foo:/bin/false` is the likely subject user.
  - System accounts present with expected low UIDs; `nobody` and service users included.
- **Dependencies:** Cross-links with `group` (`GID` existence, username references) and `shadow` (same user list/password policy fields).
- **Integration role:** Defines identity baseline so `usermod` can resolve primary vs supplementary groups and validate numeric group references.
- **Risks:** Missing or mismatched `foo` entry would invalidate the test purpose; shell/login fields are mostly irrelevant but can affect auxiliary tooling if reused.
- **Study notes:** Track whether test mutates only group memberships and leaves UID/GID and primary group in `passwd` unchanged unless explicitly intended.

### `config/etc/shadow`
- **Purpose:** Secure password-aging fixture aligned with `passwd`; supports complete account database state for usertool tests.
- **Important symbols/config:**
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most system accounts disabled via `*`; `Debian-exim` and `foo` use `!` (locked).
  - Root has an actual hash and distinct `lastchg` value.
- **Dependencies:** Username set must match `passwd`; used by tools that require full account consistency even when testing group behavior.
- **Integration role:** Likely not the direct mutation target for this test, but required to keep fixture realistic and avoid side effects in account-management code paths.
- **Risks:** Any accidental edit here can create false positives/negatives unrelated to supplementary-group handling.
- **Study notes:** For this test, confirm `shadow` remains unchanged unless the test explicitly includes password/account-lock transitions (unlikely from path naming).

