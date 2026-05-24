# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/02_chgpasswd/gshadow

Source group: `group-005148-04a7d2ecbfba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-max/02_chgpasswd/gshadow`

**Purpose**
- Test fixture for `shadow` test case `login.defs_SHA256-round-max/02_chgpasswd`.
- Represents an input `gshadow` database state used before/around a `chgpasswd` crypt-behavior check.

**Important symbols / configuration**
- `gshadow` entry shape is `group:password:admins:members`.
- Most groups use `*` in password field (locked/no direct group password usage in this fixture).
- Two entries use `x` (`crontab`, `Debian-exim`), likely intentional coverage of alternate password marker handling.
- Key test-specific line: `nogroup:@PASS_SHA256 test@::`
  - Contains a placeholder-like token (`@PASS_SHA256 ...@`) in the password field.
  - Suggests harness-driven substitution/verification tied to SHA256 password generation/round settings.

**Dependencies**
- Consumed by `shadow` test harness for `chgpasswd`.
- Coupled to test scripts/config in the same scenario (`login.defs_SHA256-round-max`), especially placeholder expansion logic and expected crypt output handling.

**Integration role**
- Provides canonical group-password state so the test can validate whether `chgpasswd` writes/keeps expected hash format under configured SHA256 round constraints.
- Likely compared against expected post-operation state by adjacent test assets.

**Risks / brittleness**
- Placeholder token formatting is fragile (spacing, delimiters, exact marker text).
- Group order/content may be assumed by tests; reordering or “cleanup” edits can break fixtures.
- Mixed markers (`*`, `x`, placeholder token) imply parser/normalization edge cases; accidental normalization could invalidate coverage.

**Study notes**
- Verify how `@PASS_SHA256 ...@` is expanded (script, sed template, or harness variable injection).
- Check companion files in this case for expected-output comparison to understand why `nogroup` is the mutated target.
- Confirm whether `x` entries are semantic test coverage or inert inherited fixture data.

