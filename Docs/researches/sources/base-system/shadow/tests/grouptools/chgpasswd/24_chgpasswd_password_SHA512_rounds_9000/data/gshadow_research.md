# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/24_chgpasswd_password_SHA512_rounds_9000/data/gshadow

Source group: `group-005724-7626376a8e24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/24_chgpasswd_password_SHA512_rounds_9000/data/gshadow`

### Purpose
Test fixture for `chgpasswd` group-password behavior when SHA-512 hashing is used with a specific rounds setting (`9000`, from the test directory name). It provides a baseline `gshadow` dataset with placeholder password entries for validation.

### Important Symbols / Configuration
- `@PASS_SHA512 test2@` and `@PASS_SHA512 test@`:
  - Template-like placeholders in the password field, likely replaced/checked by the test harness against expected SHA-512 outputs.
- Password field variants:
  - `*` for most groups (locked/no usable group password).
  - `x` for `crontab` and `Debian-exim` (shadowed/managed indicator pattern in test data).
- File format pattern appears as `group:password:admins:members` with empty admin/member fields (`::`).

### Dependencies
- Depends on the `shadow` test framework for token expansion/assertion (the fixture alone does not define replacement logic).
- Coupled to the specific test case path:
  - `.../24_chgpasswd_password_SHA512_rounds_9000/...`
- Implicit dependency on `gshadow` parser semantics in `chgpasswd`/group tooling.

### Integration Role
- Acts as input or expected-state fixture in group-password tests.
- Provides controlled coverage of:
  - unchanged locked groups,
  - selected target groups (`lp`, `nogroup`) with SHA-512 placeholder passwords,
  - mixed password marker styles (`*`, `x`, tokenized hash placeholders).

### Risks
- Placeholder syntax must exactly match harness expectations; any token mismatch can cause false failures.
- Subtle formatting issues (extra spaces/colons/newlines) can break strict parser or golden-file comparisons.
- `x` vs `*` semantics may differ across tooling implementations; portability-sensitive assertions are possible.

### Study Notes
- Verify where `@PASS_SHA512 ...@` is expanded and how `rounds=9000` is asserted (generation vs comparison).
- Cross-check companion files in the same test case (input commands/expected outputs) to confirm whether this file is pre-state or post-state.
- Confirm whether tests validate only hash algorithm/rounds or also preservation of untouched group entries.

