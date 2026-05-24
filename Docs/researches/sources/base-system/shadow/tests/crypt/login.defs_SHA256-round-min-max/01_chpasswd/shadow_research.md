# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/01_chpasswd/shadow

Source group: `group-005152-044bcdb3b7f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/01_chpasswd/shadow`

**Purpose**
- Test fixture for a `shadow` file used by Shadow’s crypt/chpasswd test scenario (`login.defs_SHA256-round-min-max`).
- Captures expected account-password state and aging fields for validation.

**Important symbols / configuration**
- Shadow entry format is standard 9-field colon-separated records: `name:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `root` has a real hash: `$1$...` (MD5-crypt style marker), while many system users use locked markers (`*` or `!`).
- `nobody` uses template tokens: `@PASS_SHA256 test@` and `@TODAY@`, indicating dynamic substitution by test machinery.
- Aging policy values are mostly `0:99999:7` (min/max/warn), consistent across accounts.

**Dependencies**
- Depends on Shadow tools/parsers understanding canonical `/etc/shadow` semantics.
- Depends on the test harness/token expansion layer for `@PASS_SHA256 ...@` and `@TODAY@`.
- Coupled to `chpasswd` behavior under SHA256-related `login.defs` settings in this test suite.

**Integration role**
- Serves as expected/seed data for a specific crypt configuration test path.
- Lets tests verify both hash algorithm handling and preserved account metadata/locking semantics.

**Risks**
- Template-token format is brittle: if harness replacement rules change, fixture comparisons can fail.
- Mixed hash styles (`$1$` vs SHA256 token expectation) can confuse readers if test intent isn’t documented nearby.
- Hardcoded day values (`12977`, `12991`) may be opaque and reduce maintainability.

**Study notes**
- Confirm whether this file is an input fixture, expected output, or both in `01_chpasswd`.
- Track where `@PASS_SHA256 test@` is expanded to understand round/min/max assertions.
- Compare with sibling fixtures in the same test directory to see what fields are expected to change versus remain stable.

