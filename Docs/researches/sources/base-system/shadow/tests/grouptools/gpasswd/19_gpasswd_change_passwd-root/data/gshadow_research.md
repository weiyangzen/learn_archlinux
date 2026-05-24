# Research: sources/base-system/shadow/tests/grouptools/gpasswd/19_gpasswd_change_passwd-root/data/gshadow

Source group: `group-005820-e09920a01a5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/19_gpasswd_change_passwd-root/data/gshadow`

**Purpose**
- Fixture for a `gpasswd` test case (`change_passwd-root`) in Shadow’s grouptools tests.
- Simulates a `gshadow` database state before/after root-driven group password operations.

**Important symbols / configuration**
- File uses standard `gshadow` record shape: `group:passwd:admins:members`.
- Most groups are `*` in password field, representing disabled/non-usable group password entries for test baseline.
- Notable custom entry:
  - `users:@PASS_DES usersPAS@::`
  - Looks like a placeholder/tokenized password payload used by the test harness (not a normal static hash).
- Some entries use `x` (`crontab`, `Debian-exim`), likely intentional variant coverage in parser/behavior tests.
- `foo:*::` appears as an extra synthetic group for test scope.

**Dependencies**
- Consumed by Shadow test infrastructure plus `gpasswd` binary behavior under test.
- Depends on colon-delimited parsing semantics and group-name matching.
- Likely paired with companion fixtures (e.g., `group`, expected outputs) in the same test directory.

**Integration role**
- Acts as input state for a root-context password change scenario.
- Ensures `gpasswd` updates target group password fields while preserving unrelated entries/format.

**Risks / fragility**
- Placeholder token (`@PASS_DES usersPAS@`) may be brittle if hashing/token substitution rules change.
- Behavior around `*` vs `x` may differ across implementations, making portability-sensitive assertions.
- Large baseline list can hide unintended diffs if tests compare full-file output naively.

**Study notes**
- Verify how this test harness resolves `@PASS_DES...@` tokens (preprocessing vs runtime substitution).
- Check expected-output fixture to confirm exactly which line(s) should change.
- Compare with neighboring `gpasswd` tests to map coverage of root vs non-root and hash algorithm variants.

