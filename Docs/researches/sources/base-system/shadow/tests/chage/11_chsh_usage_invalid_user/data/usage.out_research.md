# Research: sources/base-system/shadow/tests/chage/11_chsh_usage_invalid_user/data/usage.out

Source group: `group-004580-eb0457ff7003`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/11_chsh_usage_invalid_user/data/usage.out`

**Purpose**  
Golden-output fixture for a negative test case: invoking `chage` with a non-existent user should emit a specific error.

**Important symbols / configuration**  
- Exact expected line: `chage: user 'foo' does not exist in /etc/passwd`
- Hardcoded test user: `foo`
- Hardcoded account database path in message: `/etc/passwd`
- Implicitly depends on exact English wording/punctuation.

**Dependencies**  
- `chage` binary error formatting behavior.
- Test harness comparator (likely exact string match against `usage.out`).
- Runtime locale/message catalog behavior (if translated output is possible).

**Integration role**  
- Acts as expected stderr output for `11_chsh_usage_invalid_user`.
- Verifies invalid-user handling and user-facing diagnostics in the `shadow` test suite.
- Serves as a regression guard for CLI error-message changes.

**Risks**  
- Brittle to message text changes (wording, quoting, path formatting).
- Brittle to i18n/localization unless tests force `C` locale.
- Naming mismatch risk: directory is under `chage` but case name includes `chsh`, which may confuse maintenance/review.

**Study notes**  
- Confirm whether harness enforces exact match vs substring/regex.
- Check neighboring test metadata/scripts for locale pinning and stderr normalization.
- If failures occur after upstream message tweaks, assess whether behavior changed or only wording.

