# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/21_chgpasswd_password_SHA256_rounds_9000/data/gshadow

Source group: `group-005715-c3442825cf34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/21_chgpasswd_password_SHA256_rounds_9000/data/gshadow`

### Purpose
Test fixture for `shadow`’s `chgpasswd` grouptools scenario focused on SHA256 password handling with a configured rounds value (`9000` per test directory name).  
This file provides initial `/etc/gshadow`-style group security state before test execution.

### Important symbols / configuration
- Format used: `group:password:admins:members`.
- Most groups are locked with `*` in password field (standard “no usable group password” state).
- Two key entries contain placeholder-based password material:
  - `lp:@PASS_SHA256 test2@::`
  - `nogroup:@PASS_SHA256 test@::`
- `crontab:x::` and `Debian-exim:x::` use `x`, indicating alternate/managed password storage behavior expected by tooling.
- `@PASS_SHA256 ...@` tokens are test templating markers, not literal production hashes.

### Dependencies
- Depends on the test harness/template expander that resolves `@PASS_SHA256 ...@` placeholders into deterministic SHA256 group-password hashes.
- Coupled to `chgpasswd` test logic under the same case directory (`21_chgpasswd_password_SHA256_rounds_9000`), including expected algorithm/round parameters.
- Implicit dependency on parser compatibility with classic `gshadow` syntax.

### Integration role
- Serves as input data loaded into isolated test environment (or fake root) for `chgpasswd` integration/functional validation.
- Lets the test verify that password updates/checks preserve or apply SHA256 + rounds policy for group passwords.
- Baseline includes many default system groups so behavior is tested in a realistic file context, not a minimal synthetic one.

### Risks / fragility
- Placeholder expansion mismatch (token naming, algorithm selection, rounds config) can create false failures.
- Any parser assumptions about spaces inside templated token content (`@PASS_SHA256 test@`) may break if tooling is strict.
- Fixture drift from distro-default group sets may reduce portability across environments if tests assume exact group presence/order.

### Study notes
- Compare this fixture with sibling files in the same test case (likely `group`, `passwd`, expected outputs) to map full state transition.
- Trace where `@PASS_SHA256` is defined in the test framework to confirm rounds=9000 is encoded/applied there vs. in runtime config.
- Validate whether `x` and `*` entries are intentionally mixed to test compatibility paths in group-password update logic.

