# Research: sources/base-system/shadow/tests/cktools/grpck/33_grpck_locked_group/config/etc/gshadow

Source group: `group-004932-a41df978fd51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary group database fixture for `grpck` test case `33_grpck_locked_group`; defines canonical group names, GIDs, and member lists.
- **Important symbols/config**:
  - Format: `group:passwd:GID:members`.
  - Second field is uniformly `x`, so real group password state is expected in `gshadow`.
  - Notable memberships: `adm`/`lp` include `foo` and/or `root`; `users` includes `foo`; local group `foo` has GID `1000`.
- **Dependencies**:
  - Cross-validated by `grpck` against `gshadow`.
  - Membership/user names should exist in `passwd` (`foo`, `root` do).
- **Integration role**: Baseline group side of consistency checks in this scenario; likely used to trigger or validate lock-related handling in `gshadow`.
- **Risks / edge signals**:
  - Any `group` vs `gshadow` membership divergence can trigger `grpck` warnings/fixes.
  - Non-system user `foo` appears in multiple system groups, increasing mismatch surface.
- **Study notes**:
  - Compare line-by-line with `gshadow` for member/admin parity (`users`, `tty`, `disk`, etc. stand out).

### `config/etc/gshadow`
- **Purpose**: Secure group database fixture for the same `grpck` test; carries group password lock state plus admins/members.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (non-usable/locked group password style).
  - `crontab` and `Debian-exim` use `x` in password field (unusual compared with surrounding `*` pattern).
  - Contains admin/member assignments not mirrored everywhere in `group` (e.g., `tty`, `users`).
- **Dependencies**:
  - Must align with `/etc/group` group names and memberships.
  - Member/admin user names should exist in `passwd` (`foo`, `root` do).
- **Integration role**: Core file for “locked group” behavior in `grpck`; likely the main trigger for this case’s expected diagnostics.
- **Risks / edge signals**:
  - `x` in gshadow password field may be interpreted differently than `*`/`!` and can be flagged.
  - Member mismatches vs `group` are intentional-test candidates but also primary failure vectors.
- **Study notes**:
  - Focus review on lock token semantics (`*` vs `x`) and reconciliation behavior with `/etc/group`.

### `config/etc/passwd`
- **Purpose**: User account fixture used so `grpck` can validate that referenced group members/admins exist as users.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:gecos:home:shell`.
  - Includes system users plus local `foo` (`UID/GID 1000`, shell `/bin/false`).
  - `root` present; required for `group`/`gshadow` references.
- **Dependencies**:
  - Referenced by `group`/`gshadow` member and admin names.
  - Paired with `shadow` for password/lock state (though `grpck` primarily checks group consistency).
- **Integration role**: Existence oracle for usernames appearing in group membership/admin lists.
- **Risks / edge signals**:
  - If a member/admin name were absent here, `grpck` would report invalid entries.
  - Service accounts with non-login shells are expected and not inherently inconsistent.
- **Study notes**:
  - Verify only referenced principals (`root`, `foo`) are present; they are.

### `config/etc/shadow`
- **Purpose**: Password-aging/lock fixture for users, included for full account database realism in this test config.
- **Important symbols/config**:
  - Format: `user:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most system accounts use `*` (non-login); `Debian-exim` and `foo` use `!` (locked); `root` has a hash.
- **Dependencies**:
  - Must correspond to usernames in `passwd`.
  - Indirectly relevant when tools load full NSS-style account sets during checks.
- **Integration role**: Ancillary consistency file; less central than `group`/`gshadow` for `grpck`, but prevents unrelated account-db failures.
- **Risks / edge signals**:
  - Username mismatch with `passwd` would break account integrity.
  - Lock markers (`*`/`!`) are account-level, separate from group lock semantics in `gshadow`.
- **Study notes**:
  - Treat as supporting context; primary analysis focus remains `group` + `gshadow` reconciliation.

