# Research: sources/base-system/shadow/tests/usertools/23_usermod-a_existing_supplementary_group+rename/config/etc/gshadow

Source group: `group-007399-beb987e8179d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/23_usermod-a_existing_supplementary_group+rename/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `usermod` test focused on combining `-a` (append supplementary groups) with user rename behavior.
- **Important symbols/config:**
  - Group schema: `name:passwd:GID:members`.
  - Test subject appears to be `foo` (UID/GID 1000 elsewhere), already present in multiple supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - `foo:x:1000:` exists as the primary private group.
- **Dependencies:** Must stay coherent with `/etc/passwd` (usernames/GIDs) and `/etc/gshadow` (group security/admin/member mirrors).
- **Integration role:** Provides authoritative visible group membership state that `usermod` should read/modify.
- **Risks:** Any mismatch with `gshadow` can cause tool behavior differences depending on which database/path the tested code path reads first.
- **Study notes:** Good fixture for verifying idempotence and duplicate handling when appending to an already-present supplementary group.

### `sources/base-system/shadow/tests/usertools/23_usermod-a_existing_supplementary_group+rename/config/etc/gshadow`
- **Purpose:** Secure group database counterpart to `/etc/group` for the same test fixture.
- **Important symbols/config:**
  - Schema: `name:passwd:admins:members`.
  - Multiple entries include `foo` in admin/member positions (`fax`, `cdrom`, etc.).
  - Some entries use `x` instead of `*` (`crontab`, `Debian-exim`) indicating varied locked-password markers in fixture data.
- **Dependencies:** Should logically align with `/etc/group`, especially membership lists for the same group names.
- **Integration role:** Exercises whether `usermod` updates/reads supplementary membership consistently across both group stores during rename + append operations.
- **Risks:** There are visible inconsistencies vs `/etc/group` (for example `tty`, `users`, `cdrom` membership patterns differ), which can be intentional but increase ambiguity if assertions do not pin expected source-of-truth behavior.
- **Study notes:** Key file for understanding edge cases where admin/member fields and plain group membership diverge.

### `sources/base-system/shadow/tests/usertools/23_usermod-a_existing_supplementary_group+rename/config/etc/passwd`
- **Purpose:** Account database fixture defining users and primary groups before running `usermod`.
- **Important symbols/config:**
  - Schema: `name:passwd:UID:GID:GECOS:home:shell`.
  - `foo:x:1000:1000::/home/foo:/bin/false` indicates non-login test account with primary group `1000` (`foo` group in `/etc/group`).
  - System accounts and standard Debian-like baseline users are included to simulate realistic environment density.
- **Dependencies:** Must match `/etc/group` GIDs and `/etc/shadow` usernames.
- **Integration role:** Source for rename target identity and primary-group linkage when `usermod` applies changes.
- **Risks:** Rename tests are sensitive to cross-file propagation; stale username references in group files are a common failure mode.
- **Study notes:** Presence of many non-target accounts helps ensure test catches unintended global side effects.

### `sources/base-system/shadow/tests/usertools/23_usermod-a_existing_supplementary_group+rename/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture aligned with `/etc/passwd`.
- **Important symbols/config:**
  - Schema: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most service users are locked (`*`), while `Debian-exim` and `foo` are `!`-locked.
  - `root` has an actual hash; others mostly disabled, consistent with a controlled test environment.
- **Dependencies:** Username set must match `/etc/passwd` exactly for shadow-aware account operations.
- **Integration role:** Ensures account rename/update logic does not break shadow linkage while testing group append semantics.
- **Risks:** If rename updates `passwd` but misses `shadow`, account consistency breaks; this fixture helps detect that class of bug.
- **Study notes:** Shadow content is mostly orthogonal to `-a` group append behavior, but crucial for full rename-path integrity checks.

