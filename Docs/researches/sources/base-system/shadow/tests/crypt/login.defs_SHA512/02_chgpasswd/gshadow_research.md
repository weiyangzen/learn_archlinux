# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA512/02_chgpasswd/gshadow

Source group: `group-005163-93007633de11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA512/02_chgpasswd/gshadow`

### Purpose
Fixture `gshadow` file for a `shadow` test case (`02_chgpasswd`) under `login.defs_SHA512`. It provides the starting group-shadow database state before `chgpasswd` runs.

### Important symbols / configuration
- `gshadow` record format used throughout: `group:password:admins:members`.
- Most system groups use `*` as password field (`root:*::`, `daemon:*::`, etc.), meaning no usable group password.
- `nogroup:@PASS_SHA512 test@::` is the key test entry:
  - `@PASS_SHA512 test@` appears to be a test-template token for a SHA-512 hash derived from `test`.
  - Empty admins/members fields keep focus on password behavior.
- `crontab:x::` and `Debian-exim:x::` use `x`, which in shadow/group fixtures commonly indicates alternate password handling semantics (distinct from `*`).

### Dependencies
- Consumed by `shadow` test harness for `chgpasswd`.
- Depends on token-expansion/preprocessing support for `@PASS_SHA512 ...@`.
- Semantics depend on `gshadow` parsing behavior from shadow tools/libs.

### Integration role
Acts as deterministic input data for crypt-policy testing: verifies how `chgpasswd` handles existing group password states when SHA-512 policy is in effect.

### Risks / fragility
- If token substitution fails, `@PASS_SHA512 test@` becomes invalid literal data and can break test intent.
- `*` vs `x` semantics are easy to misread and may cause false assumptions in assertions.
- Fixture includes distro-flavored groups (`Debian-exim`), so portability assumptions should stay test-local.

### Study notes
- Primary assertion target is likely `nogroup` password transformation/verification path.
- Other group rows are mostly noise-control baseline to emulate realistic `/etc/gshadow` shape while keeping admins/members empty.

