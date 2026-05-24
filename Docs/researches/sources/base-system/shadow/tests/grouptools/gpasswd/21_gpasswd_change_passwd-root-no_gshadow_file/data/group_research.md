# Research: sources/base-system/shadow/tests/grouptools/gpasswd/21_gpasswd_change_passwd-root-no_gshadow_file/data/group

Source group: `group-005826-8ea0d3924a1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/21_gpasswd_change_passwd-root-no_gshadow_file/data/group`

**Purpose**
- Test fixture for `/etc/group` used by a `gpasswd` test case (`change_passwd-root-no_gshadow_file`).
- Simulates a system where group metadata exists only in `group` (no `gshadow` file), so password-related behavior must be derived from this file alone.

**Important symbols / configuration**
- Standard system groups are present (`root`, `daemon`, `sudo`, etc.) with classic `name:passwd:gid:members` format.
- Key test-target line:
  - `users:@PASS_DES usersPAS@:100:foo`
  - `users` has GID `100`, member `foo`, and a non-`x` password field containing tokenized content (`@PASS_DES ... @`) likely intended for substitution by the test harness.
- User/group `foo:x:1000:` and membership `foo` in `users` create a controllable non-root principal for membership/password checks.
- `nogroup:x:65534:` and other high/low GIDs provide realistic baseline noise.

**Dependencies**
- Consumed by shadow’s `gpasswd` test framework under `tests/grouptools/...`.
- Implicitly depends on parser compatibility with `/etc/group` syntax and on fixture-token replacement logic (if `@PASS_DES...@` is templated).

**Integration role**
- Acts as baseline identity database state for validating root-driven group password changes when `gshadow` is absent.
- Helps verify fallback paths and compatibility behavior in `gpasswd` group password handling.

**Risks / edge cases**
- The `users` password field includes a space (`@PASS_DES usersPAS@`), which is unusual for actual group password entries; if not intentionally templated, this could trigger parse/path differences.
- Absence of `gshadow` may produce behavior differences across build/runtime configurations if code paths are conditional.
- Fixture realism is high, but broad system-group noise can hide minimal dependencies if tests assume exact line ordering.

**Study notes**
- Confirm how tokens like `@PASS_DES ... @` are expanded (or intentionally left raw) in this test suite.
- Verify whether the test asserts direct `/etc/group` mutation vs. generated fallback behavior due to missing `gshadow`.
- Check companion files in the same test case (expected outputs, command script) to see exact success criteria.

