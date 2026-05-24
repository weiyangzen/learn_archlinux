# Research: sources/base-system/shadow/tests/grouptools/gpasswd/44_gpasswd_-r_locked_gshadow/config/etc/gshadow

Source group: `group-005911-0b55c74ed5c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database for the `gpasswd` test scenario; defines group names, GIDs, and member lists used by the tool under test.
- **Important symbols/configuration**:
  - Standard format: `group:passwd_placeholder:gid:members`.
  - Most entries use `x` placeholder in field 2.
  - `foo:x:1000:` defines a local group matching test user `foo`.
  - Membership-bearing groups include `adm` (`root,foo`), `lp` (`foo,root`), `users` (`foo`), etc.
- **Dependencies**:
  - Must align with `/etc/gshadow` group names for group password/admin/member resolution.
  - Member usernames should exist in `/etc/passwd` (notably `foo`, `root`).
- **Integration role**:
  - Primary public group source that `gpasswd` edits/validates alongside gshadow.
  - Likely loaded into an isolated test root for deterministic behavior.
- **Risks**:
  - Some memberships differ from gshadow (intentional fixture drift), which can trigger sync/merge edge paths.
  - Legacy/system groups and fixed GIDs can hide portability issues if host assumptions leak.
- **Study notes**:
  - Compare each group against gshadow counterpart to see which file is authoritative in this test path.
  - `-r` behavior should be interpreted with gshadow password state, not only `group` placeholders.

### `config/etc/gshadow`
- **Purpose**: Secure group database fixture, central to this test (`locked_gshadow`) for validating `gpasswd -r`.
- **Important symbols/configuration**:
  - Format: `group:passwd:admins:members`.
  - Many groups have `*` in password field (locked/no group password use).
  - Notable exceptions: `crontab:x::`, `Debian-exim:x::` use `x` in password field.
  - `foo:*::` indicates target-like locked state for group `foo`.
  - Admin/member examples: `fax:*:foo:foo`, `cdrom:*:foo:foo`.
- **Dependencies**:
  - Group names must match `/etc/group`.
  - Admin/member users should exist in `/etc/passwd`.
- **Integration role**:
  - Direct input to `gpasswd` for password reset/removal logic; this file likely carries the assertion focus for test 44.
- **Risks**:
  - Mixed markers (`*` vs `x`) create semantic edge cases; behavior may differ if parser/treatment is strict.
  - Inconsistencies with `/etc/group` membership can confound whether failures come from password handling or reconciliation logic.
- **Study notes**:
  - For `gpasswd -r`, verify expected transition from locked/non-locked markers and whether command no-ops on already-locked entries.
  - Track whether test expects normalization of only password field or full record sync.

### `config/etc/passwd`
- **Purpose**: User account fixture backing group member/admin identity resolution in group tools tests.
- **Important symbols/configuration**:
  - Standard entries for system accounts and test principal `foo:x:1000:1000::/home/foo:/bin/false`.
  - `root` present with `/bin/bash`; many service users use `/bin/sh` or `/bin/false`.
- **Dependencies**:
  - Referenced by `/etc/group` and `/etc/gshadow` member/admin lists.
  - Paired with `/etc/shadow` for password lock/auth state.
- **Integration role**:
  - Ensures named principals in group files are valid users, enabling deterministic `gpasswd` validation paths.
- **Risks**:
  - Non-login shells (`/bin/false`) for `foo` may affect tests if they attempt interactive auth flows rather than file-level operations.
  - Missing users for any listed group member/admin would shift failures away from the intended `-r` password-state check.
- **Study notes**:
  - Confirm all referenced principals (`root`, `foo`) exist here; they do.
  - UID/GID 1000 pairing for `foo` matches group `foo` (from `/etc/group`).

### `config/etc/shadow`
- **Purpose**: Password-aging/auth fixture complementing passwd; mostly locked system accounts plus explicit states for `root`, `Debian-exim`, and `foo`.
- **Important symbols/configuration**:
  - `root` has a real hash (`$1$...`), others mostly `*` (disabled) or `!` (locked).
  - `Debian-exim:!` and `foo:!` indicate locked passwords.
  - Aging fields are populated uniformly (`...:0:99999:7...`) for most users.
- **Dependencies**:
  - Must correspond to usernames in `/etc/passwd`.
  - Indirectly relevant if `gpasswd` test path invokes authentication checks.
- **Integration role**:
  - Stabilizes account auth state so group-password behavior can be tested without unrelated login variability.
- **Risks**:
  - If harness unexpectedly authenticates as `foo`, locked `!` state may block flows and obscure group-password assertions.
  - Old-style hash format for root (`$1$`, MD5 crypt) may be intentional but dated.
- **Study notes**:
  - This file is likely secondary for this specific `gpasswd -r` case; primary logic should still live in gshadow mutation.
  - Useful to confirm test is about **group password field semantics**, not user password auth.

