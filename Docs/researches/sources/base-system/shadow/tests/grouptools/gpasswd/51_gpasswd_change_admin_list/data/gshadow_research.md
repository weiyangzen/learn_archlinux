# Research: sources/base-system/shadow/tests/grouptools/gpasswd/51_gpasswd_change_admin_list/data/gshadow

Source group: `group-005941-b5b1dcf7a09c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/51_gpasswd_change_admin_list/data/gshadow`

**Purpose**
- Test fixture for `gpasswd` behavior when changing a group’s admin list.
- Represents a synthetic `/etc/gshadow` snapshot used by shadow test `51_gpasswd_change_admin_list`.

**Important symbols / configuration**
- File format per line: `group:password:admins:members`.
- Most system groups are locked (`*`) with empty admins/members (`::`).
- Key test-relevant records:
  - `users:*:foo:root`
    - `foo` is currently an admin of group `users`.
    - `root` is a member of `users`.
  - `foo:*::`
    - Ensures `foo` exists as a group entry, supporting admin-list test scenarios.
- Mixed password markers (`*` and `x`) appear (`crontab:x::`, `Debian-exim:x::`), likely to preserve realistic distro-like data variety.

**Dependencies**
- Consumed by shadow test harness and `gpasswd` test scripts under `tests/grouptools/gpasswd/...`.
- Semantics depend on shadow’s gshadow parser and group admin update logic.

**Integration role**
- Baseline state before invoking `gpasswd` in the test case.
- Enables assertions about admin-list mutation (add/remove/replace) against known initial admins/members.

**Risks / edge cases**
- Test brittleness if parser expectations change for password marker handling (`*` vs `x`).
- Implicit dependence on exact group names (`users`, `foo`, `root`); renaming in scripts can silently invalidate intent.
- Dense fixture may hide minimal required lines, making maintenance harder.

**Study notes**
- For this test family, track transitions specifically on field 3 (admins) of `users`.
- Compare pre/post fixture diffs line-wise rather than full-file semantic assumptions.
- If extending tests, prefer adding focused groups over editing many system-like entries to keep intent explicit.

