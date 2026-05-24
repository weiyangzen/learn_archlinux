# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/02_chgpasswd/gshadow

Source group: `group-005153-365daeb6c172`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min-max/02_chgpasswd/gshadow`

**Purpose**
- Test fixture for `shadow` crypt-related tests, specifically the `02_chgpasswd` case under `login.defs_SHA256-round-min-max`.
- Provides an input `gshadow` database state before/after `chgpasswd` behavior is exercised.

**Important symbols / configuration**
- `gshadow` record format is `group:password:administrators:members`.
- Most groups use `*` in password field (locked/no usable group password): e.g. `root:*::`.
- Two groups use `x` (`crontab:x::`, `Debian-exim:x::`), typically meaning password data is managed elsewhere/placeholder semantics.
- Notable test data line: `nogroup:@PASS_SHA256 test@::`
  - Contains explicit marker-like tokens (`@PASS_SHA256`, `test@`) likely used by the test harness to verify hashing/round policy behavior.

**Dependencies**
- Consumed by shadow test tooling and `chgpasswd` test scripts in this directory tree.
- Depends on parser compatibility with strict colon-separated `gshadow` syntax and exact line content.

**Integration role**
- Acts as controlled input corpus for validating how `chgpasswd` interacts with SHA256-related defaults (`login.defs` min/max rounds).
- The `nogroup` entry appears to be the targeted assertion surface for crypt/hash transformation checks.

**Risks / fragility**
- Very format-sensitive: wrong field count, spacing, or missing newline can break tests.
- Marker-like tokens (`@...`) may be interpreted by helper scripts; accidental edits can invalidate assertions.
- Semantics of `x` vs `*` can affect expected outcomes if the test logic distinguishes them.

**Study notes**
- When tracing failures, compare this fixture with sibling expected-output files in the same test case.
- Focus first on how `chgpasswd` test scripts read/replace `@PASS_SHA256` and whether round constraints are asserted in generated hashes.


