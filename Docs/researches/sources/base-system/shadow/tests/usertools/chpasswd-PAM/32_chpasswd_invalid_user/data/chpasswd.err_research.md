# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/data/chpasswd.err

Source group: `group-007673-90325de295a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/data/chpasswd.err`

**Purpose**
- Golden stderr fixture for a `chpasswd` + PAM negative test where one input user is invalid (`bar`).
- Verifies failure path messaging and that password update is rejected for that line.

**Important symbols/configuration**
- `pam_chauthtok() failed` indicates PAM password-change stack returned an error.
- `Authentication token manipulation error` is the PAM-layer diagnostic text.
- `(line 2, user bar) password not changed` ties failure to a specific parsed input line/user.

**Dependencies**
- Output format from `chpasswd` in shadow-utils.
- PAM behavior/message mapping (`pam_chauthtok` and module stack).
- Test harness comparison logic (likely exact or near-exact stderr matching).

**Integration role**
- Acts as expected stderr for test case `32_chpasswd_invalid_user`.
- Confirms tool reports both PAM failure and per-line non-update status.

**Risks**
- Brittle against message wording/version differences across PAM implementations or locales.
- If stderr matching is strict, minor formatting changes can fail tests without semantic regression.

**Study notes**
- `bar` must be absent/unusable in the account DB fixture for this output to remain valid.
- Check whether test enforces exact full-text match vs regex/substring to gauge portability.

---

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/32_chpasswd_invalid_user/data/shadow`

**Purpose**
- Fixture `/etc/shadow` dataset for the same negative test scenario.
- Provides valid users plus sentinel entries so one requested user (`bar`) is invalid.

**Important symbols/configuration**
- Standard shadow fields: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- Template tokens:
  - `@PASS_SHA512 test2@`, `@PASS_SHA512 test@` (hash placeholders filled by harness).
  - `@TODAY@` (date placeholder).
- Key entries:
  - `foo:!` exists but locked.
  - `bar` is intentionally missing.
  - `lp` and `nobody` have templated password hashes (likely valid-change targets in input).

**Dependencies**
- Test harness preprocessor that expands `@PASS_SHA512 ...@` and `@TODAY@`.
- `chpasswd`/PAM account lookup against this shadow fixture (and likely paired passwd fixture elsewhere).

**Integration role**
- Defines account state used by `chpasswd` test input processing.
- Supports asserting mixed validity behavior: known users can be handled; unknown `bar` fails and emits fixture stderr.

**Risks**
- Token expansion failure would invalidate parsing or produce non-realistic auth state.
- Changes to account list/order can desync with line-number-based assertions (`line 2` in stderr).
- Locked account semantics (`!`) may vary in effect depending on PAM policy.

**Study notes**
- This fixture alone does not prove why `line 2` is `bar`; that mapping depends on test input file (not provided).
- To fully validate intent, correlate with companion input data and expected exit status in the same test directory.

