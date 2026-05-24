# Research: sources/base-system/shadow/tests/grouptools/gpasswd/57_gpasswd_remove_user_from_group-not_member/data/gpasswd.err

Source group: `group-005964-7a5722e6a648`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/57_gpasswd_remove_user_from_group-not_member/data/gpasswd.err`

**Purpose**
- Captures the expected stderr output for a Shadow `gpasswd` test case where removal is attempted for a user who is not in the target group.
- Acts as a golden file for negative-path behavior validation.

**Important Symbols / Configuration**
- Literal message under test: `gpasswd: user 'foo' is not a member of 'users'`.
- Encodes specific placeholder identities:
  - user: `foo`
  - group: `users`
- Implies this test verifies diagnostic text exactness, likely via strict string comparison.

**Dependencies**
- Upstream dependency on `gpasswd` message formatting in the Shadow suite.
- Locale/environment sensitivity risk: test likely depends on English output and stable punctuation/quoting.

**Integration Role**
- Belongs to `57_gpasswd_remove_user_from_group-not_member`, so this file is the expected error artifact for that scenario.
- Used by the test harness to confirm correct failure mode and user-facing error when operation is invalid.

**Risks**
- Brittle against wording changes in `gpasswd` (even minor punctuation or quote style edits).
- May fail under translated locales if test environment is not locale-pinned.
- Hard-coded sample names (`foo`, `users`) can hide edge cases (special chars, numeric names, etc.).

**Study Notes**
- Check corresponding test script/assertion to see whether it matches full stderr or substring.
- Verify whether exit status is also asserted; stderr-only checks can miss semantic regressions.
- If portability issues arise, consider locale normalization (`LC_ALL=C`) in test setup.

