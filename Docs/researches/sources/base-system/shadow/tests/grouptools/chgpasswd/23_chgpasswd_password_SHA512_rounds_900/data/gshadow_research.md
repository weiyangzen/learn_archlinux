# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/23_chgpasswd_password_SHA512_rounds_900/data/gshadow

Source group: `group-005721-44ca2f3f6a88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/23_chgpasswd_password_SHA512_rounds_900/data/gshadow`

### Purpose
Fixture `gshadow` data for a `chgpasswd` test case focused on SHA-512 password handling with a configured rounds value (`...SHA512_rounds_900...`). It defines baseline group shadow entries before/after password update logic is exercised.

### Important Symbols / Configuration
- `@PASS_SHA512 test2@` on `lp` line and `@PASS_SHA512 test@` on `nogroup` line:
  - Placeholder tokens likely replaced by the test harness with generated SHA-512 hashes.
  - Presence of two targets suggests verification across multiple group entries.
- Typical `gshadow` field shape is `group:password:admins:members`.
  - Most groups use `*` (locked/disabled password entry).
  - `crontab:x::` and `Debian-exim:x::` use `x`, indicating a non-locked marker in this fixture context.
- Empty admin/member fields (`::`) for almost all entries keep fixture minimal and deterministic.

### Dependencies
- Consumed by Shadow test tooling for `grouptools/chgpasswd`.
- Depends on token expansion/substitution mechanism for `@PASS_SHA512 ...@`.
- Coupled to test expectations for hash algorithm and round count implied by directory name (`SHA512_rounds_900`).

### Integration Role
- Acts as canonical input data in a scenario validating that `chgpasswd` (group password path) writes/accepts SHA-512 hashes with specific rounds behavior.
- Large set of standard system groups provides realistic distro-like context while only selected entries (`lp`, `nogroup`) are active assertion targets.

### Risks / Fragility
- Token format is harness-specific; any parser/substitution change can silently break test semantics.
- Fixture includes distro-specific group names (`Debian-exim`, `www-data`), which may reduce portability if reused outside intended environment.
- Using plain-text token labels (`test`, `test2`) is fine for fixtures but may obscure which final hash is expected unless mapped clearly in test code.

### Study Notes
- Cross-check companion test scripts/expected outputs to confirm whether this file is initial state, expected state, or both via templating.
- Verify where `@PASS_SHA512 ...@` is resolved and how rounds (`900`) is enforced or asserted.
- Compare with neighboring `chgpasswd` test directories (different algorithms/rounds) to identify shared fixture conventions.

