# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/05_chgpasswd_error_no_password/data/chgpasswd.err

Source group: `group-005670-fe8a793b01f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/05_chgpasswd_error_no_password/data/chgpasswd.err`

### Purpose
Defines the expected stderr output for a negative test case where `chgpasswd` input has a malformed line (line 2 missing the new password field).

### Important symbols / configuration
- Error text is exact and likely used for strict output matching:
  - `chgpasswd: line 2: missing new password`
  - `chgpasswd: error detected, changes ignored`
- Implies parser behavior:
  - Line-numbered validation (`line 2`)
  - Transactional failure semantics (`changes ignored`)

### Dependencies
- Consumed by the test harness under `shadow/tests/grouptools/chgpasswd/...`.
- Coupled to `chgpasswd` stderr wording and formatting.

### Integration role
- Acts as a golden file for regression testing CLI error handling.
- Verifies both:
  - Correct detection of missing password input
  - Safe rollback/no partial changes on validation failure

### Risks
- Brittle to message-text changes (wording, punctuation, spacing, localization).
- If upstream error strings change, test can fail without behavior regression.

### Study notes
- Compare with companion test input file to confirm malformed record structure.
- Check whether tests normalize locale/environment; otherwise stderr text may vary.
- Consider whether regex-based matching is preferable if exact text stability is not guaranteed.

