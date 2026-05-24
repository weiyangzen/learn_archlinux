# Research: sources/base-system/shadow/tests/grouptools/gpasswd/55_gpasswd_change_admin_list-no_gshadow_file/config/etc/gshadow

Source group: `group-005955-2b08d8d08d19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/55_gpasswd_change_admin_list-no_gshadow_file/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `gpasswd` test case targeting admin-list changes.
- **Important symbols/config:**
  - Standard `name:x:GID:members` layout.
  - User/group `foo` is central (`foo:x:1000:`, plus membership in `adm`, `lp`, `fax`, `floppy`, `users`).
  - `adm:x:4:root,foo` is a likely target group for admin/member mutation checks.
- **Dependencies:** Must stay UID/GID-consistent with `/etc/passwd`; membership interpretation can be affected by `/etc/gshadow` presence/absence.
- **Integration role:** Input state for grouptools tests; `gpasswd` may read/update this file directly when shadow group metadata is unavailable.
- **Risks:** Any mismatch with paired fixtures (`gshadow`, `passwd`) can make failures ambiguous (tool bug vs fixture inconsistency).
- **Study notes:** In shadow-utils behavior, `/etc/group` carries members only; group admins are represented in `/etc/gshadow`, so this file alone is incomplete for admin semantics.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/55_gpasswd_change_admin_list-no_gshadow_file/config/etc/gshadow`
- **Purpose:** Shadow-group fixture (`/etc/gshadow`) defining group passwords/admins/members in the same test dataset.
- **Important symbols/config:**
  - Format `group:passwd:admins:members`.
  - Explicit admin/member examples: `fax:*:foo:foo`, `cdrom:*:foo:foo`.
  - `adm:*::root,foo` puts `root,foo` in member field, not admin field.
  - `crontab:x::` and `Debian-exim:x::` use `x` instead of `*`.
- **Dependencies:** Paired with `/etc/group`; many tools prioritize/synchronize these files together.
- **Integration role:** Even though directory name says `no_gshadow_file`, this fixture likely represents a reference/alternate state for setup/assertion in the test harness.
- **Risks:** Divergences vs `/etc/group` (e.g., `tty`, `users`) are easy to misread and can produce non-obvious outcomes if synchronization assumptions are wrong.
- **Study notes:** For `gpasswd -A`/admin-list changes, this file is the authoritative location for admins when present.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/55_gpasswd_change_admin_list-no_gshadow_file/config/etc/passwd`
- **Purpose:** User database fixture providing identity records referenced by group operations.
- **Important symbols/config:**
  - `foo:x:1000:1000::/home/foo:/bin/false` provides the non-system test user.
  - System users align with common Debian-like IDs (`daemon`, `www-data`, `Debian-exim`, etc.).
- **Dependencies:** GID/username relationships must align with `/etc/group` and `/etc/gshadow` entries.
- **Integration role:** Ensures `gpasswd` can resolve account names used in group admin/member lists.
- **Risks:** If `foo` were missing or UID/GID changed, group/admin mutation tests could fail for lookup reasons unrelated to target logic.
- **Study notes:** `/bin/false` for `foo` indicates login is irrelevant; this is purely identity data for account/group resolution.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/55_gpasswd_change_admin_list-no_gshadow_file/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture complementing `/etc/passwd`; needed for realistic account state in integration-style tests.
- **Important symbols/config:**
  - Root has a real hash; most service accounts are `*` (non-login).
  - `Debian-exim` and `foo` are `!` (locked).
  - Standard aging fields present (`lastchg:min:max:warn`).
- **Dependencies:** Entry names must match `/etc/passwd`.
- **Integration role:** Usually ancillary for `gpasswd` group tests, but stabilizes tool behavior in a full NSS-like fixture.
- **Risks:** Not directly group-related; accidental edits here can create unrelated auth/permission failures in broader test runs.
- **Study notes:** Treat as supporting fixture, not the primary locus of admin-list semantics (that is `/etc/gshadow` and fallback `/etc/group`).

