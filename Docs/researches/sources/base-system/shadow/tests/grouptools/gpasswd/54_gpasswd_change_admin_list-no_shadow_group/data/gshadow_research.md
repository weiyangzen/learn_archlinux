# Research: sources/base-system/shadow/tests/grouptools/gpasswd/54_gpasswd_change_admin_list-no_shadow_group/data/gshadow

Source group: `group-005953-b119ef9b4693`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/54_gpasswd_change_admin_list-no_shadow_group/data/gshadow`

**Purpose**
- Fixture `gshadow` content for a `gpasswd` test case (`change_admin_list-no_shadow_group`).
- Simulates a realistic `/etc/gshadow` with many baseline system groups plus a few targeted test identities (`foo`, `users`).

**Important symbols / configuration**
- Format is standard `gshadow`: `group:password:admins:members`.
- Most groups use `*` (locked/no valid group password), e.g. `root:*::`.
- A few entries use `x` in password field (`crontab`, `Debian-exim`, `users`), useful for parser/behavior coverage.
- Test-relevant principals:
  - `foo:*::` (group exists with empty admin/member lists).
  - `users:x:foo:` (`foo` is admin of `users`, empty member list).
  - Multiple groups include `foo` as admin/member (`adm`, `tty`, `fax`, `cdrom`, `floppy`, etc.), exercising list parsing and comma handling.

**Dependencies**
- Consumed by Shadow’s `gpasswd` test harness and gshadow parsing/writing logic.
- Likely paired with companion fixture files (especially `group`) in the same test case directory.

**Integration role**
- Provides initial state for admin-list mutation checks.
- Lets the test validate that `gpasswd` updates only intended group admin fields and preserves unrelated entries/ordering/content.

**Risks / edge cases**
- Semantics of `*` vs `x` may vary in assumptions across tools; tests can fail if behavior is interpreted differently.
- Large baseline fixture is brittle if tests assume exact file text/order rather than semantic equality.
- Empty admin/member fields (`::`, trailing `:`) are sensitive to serializer correctness.

**Study notes**
- Compare this fixture with the test’s expected post-run `gshadow` output to identify the exact mutation contract.
- Trace handling of comma-separated admin/member lists and preservation of untouched groups during write-back.

