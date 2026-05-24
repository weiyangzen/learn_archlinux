# Research: sources/base-system/shadow/tests/usertools/chpasswd/01_chpasswd_invalid_user/data/chpasswd.err

Source group: `group-007684-5d434d3d0b6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd/01_chpasswd_invalid_user/data/chpasswd.err`

**Purpose**
- Golden error-output fixture for a `chpasswd` test case where input includes an invalid username (`foooo`).
- Verifies `chpasswd` reports the missing user and aborts applying changes.

**Important Symbols / Configuration**
- Error line format under test:
  - `chpasswd: line 3: user 'foooo' does not exist`
  - `chpasswd: error detected, changes ignored`
- Encodes expected behavior: detection at a specific input line (`line 3`) and transactional rollback semantics (“changes ignored”).

**Dependencies**
- Consumed by the surrounding test harness in `shadow` test suite (comparison against actual stderr from `chpasswd` run).
- Implicitly depends on stable stderr wording from the `chpasswd` implementation/version being tested.

**Integration Role**
- Acts as an assertion artifact in the invalid-user scenario test (`01_chpasswd_invalid_user`).
- Helps ensure regression coverage for error handling and no-partial-update behavior when one entry is invalid.

**Risks**
- Brittle to message text changes, localization, or formatting differences (line prefixes/quotes/punctuation).
- `line 3` makes the fixture sensitive to test input ordering/blank lines in companion input data.

**Study Notes**
- This file is not executable logic; it is expected-output data.
- If tests fail after upstream message tweaks, likely fix is fixture update or less strict stderr matching strategy (if project policy allows).

