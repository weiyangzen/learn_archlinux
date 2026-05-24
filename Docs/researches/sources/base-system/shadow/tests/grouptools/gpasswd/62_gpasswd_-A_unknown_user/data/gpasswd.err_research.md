# Research: sources/base-system/shadow/tests/grouptools/gpasswd/62_gpasswd_-A_unknown_user/data/gpasswd.err

Source group: `group-005983-3b72b8eb4645`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/62_gpasswd_-A_unknown_user/data/gpasswd.err`

- **Purpose**
  - Golden stderr fixture for a `gpasswd` test case where `-A` is given an unknown user.
  - Encodes the expected diagnostic text for regression checking.

- **Important symbols / configuration**
  - Literal expected message:
    - `gpasswd: user 'foooo' does not exist`
  - Test-case naming suggests scenario: `62_gpasswd_-A_unknown_user` (invalid admin user via `-A`).

- **Dependencies**
  - Depends on `gpasswd` emitting exactly this stderr wording (including quoting, punctuation, and newline).
  - Implicitly depends on locale/output being stable (likely C/English in test harness).

- **Integration role**
  - Used by the surrounding test harness as a comparison target (expected stderr vs actual stderr).
  - Helps ensure CLI error handling for nonexistent users remains consistent.

- **Risks**
  - Fragile to upstream message wording changes, localization differences, or formatting tweaks.
  - If tests run under non-English locale, strict string match may fail.

- **Study notes**
  - Treat as a snapshot/contract test artifact, not executable logic.
  - When updating user-facing diagnostics in `gpasswd`, this fixture likely needs synchronized updates.

