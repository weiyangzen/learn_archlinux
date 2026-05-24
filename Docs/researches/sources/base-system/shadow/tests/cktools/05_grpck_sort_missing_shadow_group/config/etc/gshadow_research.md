# Research: sources/base-system/shadow/tests/cktools/05_grpck_sort_missing_shadow_group/config/etc/gshadow

Source group: `group-004840-3d64536e29aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/05_grpck_sort_missing_shadow_group/config/etc/group`

- **Purpose:** Test fixture for `/etc/group` in a `grpck` consistency/sorting scenario (`05_grpck_sort_missing_shadow_group`).
- **Important symbols/configuration:** Standard `name:password:GID:members` records. Notable entries: `users:x:100:foo`, `foo:x:1000:`, `Debian-exim:x:102:`.
- **Dependencies:** Must align with `gshadow` group-name set and with `passwd` primary GIDs.
- **Integration role:** Acts as the authoritative group list that `grpck` checks against `gshadow`; likely input for detecting missing `gshadow` entries and possibly order normalization.
- **Risks/edge signals:**  
  - Group ordering is non-monotonic (e.g., `kmem` before `sys`, `shadow` before `gnats`), which may intentionally exercise sort behavior.  
  - Contains `Debian-exim` group that is **absent** from fixture `gshadow` (core inconsistency for this case).
- **Study notes:** Verify expected `grpck` behavior: whether it only reports/fixes missing `gshadow` groups, and whether it rewrites ordering.

## FILE: `sources/base-system/shadow/tests/cktools/05_grpck_sort_missing_shadow_group/config/etc/gshadow`

- **Purpose:** Companion fixture for `/etc/gshadow` used by `grpck`.
- **Important symbols/configuration:** `name:passwd:admins:members` format. Most entries use `*` in password field; `crontab` uses `x`.
- **Dependencies:** Should be 1:1 with `/etc/group` by group name; member/admin fields should remain coherent with group membership semantics.
- **Integration role:** Primary mismatch target for test logic against `group`.
- **Risks/edge signals:**  
  - `Debian-exim` entry is missing while present in `/etc/group` (likely intentional failure trigger).  
  - `crontab:x::` differs from surrounding `*` pattern; may validate parser tolerance or highlight unusual but parseable state.
- **Study notes:** Confirm whether test expects auto-creation of missing `gshadow` line and what default password marker `grpck` writes (`*`, `!`, or inherited).

## FILE: `sources/base-system/shadow/tests/cktools/05_grpck_sort_missing_shadow_group/config/etc/passwd`

- **Purpose:** User/account fixture providing UID/GID relationships for consistency checks.
- **Important symbols/configuration:** `name:x:UID:GID:gecos:home:shell`. Includes system users plus `foo:x:1000:1000:::/bin/false` and `Debian-exim:x:102:102`.
- **Dependencies:** Primary GIDs must exist in `/etc/group` (they do in this fixture, including `102` and `1000`).
- **Integration role:** Supports realistic environment for group-check tools; cross-validates that group DB has required primary groups.
- **Risks/edge signals:** No obvious missing-primary-group issue here; main inconsistency remains between `group` and `gshadow`.
- **Study notes:** `users` supplementary membership (`foo` in group file) plus `foo` primary group (`1000`) gives useful dual-path membership coverage.

## FILE: `sources/base-system/shadow/tests/cktools/05_grpck_sort_missing_shadow_group/config/etc/shadow`

- **Purpose:** Password-aging fixture for users; mostly orthogonal to group mismatch but part of full account DB snapshot.
- **Important symbols/configuration:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`. `root` has real hash; many system accounts use `*`; `Debian-exim` and `foo` use `!`.
- **Dependencies:** Must align user-name set with `passwd` (it does).
- **Integration role:** Ensures test environment resembles complete `/etc` auth state, preventing unrelated missing-file/user errors during tool execution.
- **Risks/edge signals:** Mixed lock markers (`*` vs `!`) are intentional/normal in fixtures but can affect tool output if checks include account lock semantics.
- **Study notes:** For this specific test name, `shadow` likely serves as background context rather than the direct assertion target.

