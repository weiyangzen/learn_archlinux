# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/11_chgpasswd_usage-s_without-c/data/usage.out

Source group: `group-005686-9f97fc76626a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/11_chgpasswd_usage-s_without-c/data/usage.out`

### Purpose
Captured expected CLI output for a negative-usage test of `chgpasswd`: passing `-s` without `-c` should produce an error plus usage/help text.

### Important Symbols / Configuration
- Error line: `chgpasswd: -s flag is only allowed with the -c flag`
- Command form: `Usage: chgpasswd [options]`
- Option semantics shown:
  - `-c, --crypt-method METHOD` with allowed values: `NONE DES MD5 SHA256 SHA512`
  - `-s, --sha-rounds` applies to SHA* crypt algorithms
  - `-e, --encrypted`, `-R, --root`, `-h, --help`

### Dependencies
- Depends on `chgpasswd` binary behavior and its argument-validation logic.
- Depends on exact wording/format of help output expected by the test harness.

### Integration Role
- Test fixture (golden output) for a specific `shadow` test case:
  - Scenario: invalid flag combination (`-s` without `-c`)
  - Verifies both correctness of validation and user-facing diagnostics.

### Risks
- Brittle to minor text/format changes (spacing, wrapping, punctuation, option ordering).
- If upstream help strings are localized or revised, this fixture may fail despite correct functional behavior.

### Study Notes
- This file encodes UX contract, not business logic.
- The key invariant is flag coupling: SHA rounds are meaningful only when an explicit crypt method is set.
- When reviewing related tests, check whether they assert full output equality vs pattern matching, since that determines maintenance cost.

