# Research: sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/default/useradd

Source group: `group-007460-6cf167dbb9eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `usertools` suite, providing a controlled `/etc/default/useradd` used during `38_usermod_invalid_user`. It fixes account-creation defaults so test behavior is deterministic.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell path (likely to force non-default behavior).
- `GROUP=10`: explicit default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory for created users.
- `INACTIVE=12`: password-expiry grace period before disablement.
- `EXPIRE=2007-12-02`: fixed absolute account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are documented but unset/commented.

### Dependencies
- Parsed by `useradd(8)` logic from Shadow.
- Semantics tied to flags/behavior documented in `useradd` (notably `-n`, default group/home/shell handling).
- Used via test harness config overlay under `tests/usertools/.../config/etc/default/`.

### Integration role
- Acts as environment/input data for a negative `usermod` test scenario (`invalid_user`), ensuring known defaults if any account-related code path consults `useradd` defaults.
- Helps isolate test outcomes from host distro defaults.

### Risks / edge cases
- `SHELL=/bin/foobar` may be nonexistent; if account creation is triggered unexpectedly, failures may reflect fixture strictness rather than target logic.
- `EXPIRE=2007-12-02` is in the past, which can force immediate expiry-related behavior and mask unrelated issues.
- `GROUP=10` is distro-sensitive in meaning; hardcoding may cause portability assumptions if tests infer group semantics.

### Study notes
- This file is less about valid production defaults and more about deterministic, adversarial test inputs.
- For debugging failures in this test, first verify whether code under test should read `useradd` defaults at all; unexpected reads can explain side-effect failures.

