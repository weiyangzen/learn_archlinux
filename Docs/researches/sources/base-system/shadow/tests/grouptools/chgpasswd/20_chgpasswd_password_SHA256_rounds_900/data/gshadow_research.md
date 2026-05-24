# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/data/gshadow

Source group: `group-005712-199f8ec103b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/20_chgpasswd_password_SHA256_rounds_900/data/gshadow`

### Purpose
This is a **test fixture** `gshadow` file used by the `chgpasswd` grouptools test scenario for **SHA256 password hashing with 900 rounds**. It provides baseline group-password entries before/after substitution logic in the test harness.

### Important Symbols / Configuration
- `@PASS_SHA256 test2@` on `lp` and `@PASS_SHA256 test@` on `nogroup`:
  - Placeholder tokens likely replaced by expected SHA256-hashed group passwords for specific plaintext inputs (`test2`, `test`).
- `*` in most password fields:
  - Conventional “no usable group password / locked” marker.
- `x` in `crontab` and `Debian-exim`:
  - Indicates password data is stored elsewhere or intentionally non-direct in this fixture context.
- Format follows `gshadow` colon-separated layout: `group:password:admins:members`, with many empty admin/member fields.

### Dependencies
- Depends on shadow test harness components that:
  - Parse `gshadow` format.
  - Expand or compare `@PASS_SHA256 ...@` placeholders.
  - Enforce SHA256-rounds policy (900) for expected output validation.
- Indirectly coupled to `chgpasswd` behavior for group password update/hashing.

### Integration Role
- Serves as canonical input/expected-data artifact in the `20_chgpasswd_password_SHA256_rounds_900` test case.
- Verifies that only targeted groups (`lp`, `nogroup`) carry hashed password expectations while unrelated system groups remain unchanged/locked.

### Risks / Fragility
- Placeholder syntax is harness-specific; any parser/tokenizer change can silently invalidate comparisons.
- `gshadow` semantics are sensitive to field order and separators; minor formatting drift can break tests.
- Cross-distro differences in default group sets could cause fixture mismatch if reused outside intended environment.

### Study Notes
- Confirm where `@PASS_SHA256 ...@` is expanded and how rounds (`900`) are injected into hash generation.
- Trace assertion logic to see whether this file is treated as input, expected output, or both.
- Compare with adjacent test cases (other algorithms/rounds) to isolate what varies: token type, rounds parameter, and target groups.

