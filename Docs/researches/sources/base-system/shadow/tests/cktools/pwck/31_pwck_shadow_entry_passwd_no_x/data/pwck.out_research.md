# Research: sources/base-system/shadow/tests/cktools/pwck/31_pwck_shadow_entry_passwd_no_x/data/pwck.out

Source group: `group-005024-587db3acbed9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/31_pwck_shadow_entry_passwd_no_x/data/pwck.out`

**Purpose**
- Golden/expected output for a `pwck` test case where a user has a `/etc/shadow` entry but the corresponding `/etc/passwd` password field is not `x`.

**Important symbols / configuration**
- Diagnostic line:
  - `user foo has an entry in /etc/shadow, but its password field in /etc/passwd is not set to 'x'`
- Final status line:
  - `pwck: no changes`
- Encodes expected behavior: report inconsistency, do not auto-modify files in this scenario.

**Dependencies**
- `pwck` behavior and message formatting from the Shadow suite.
- Traditional passwd/shadow split semantics (`x` placeholder in `/etc/passwd` when shadow is used).
- Test harness that compares actual output to this fixture.

**Integration role**
- Acts as assertion data for test `31_pwck_shadow_entry_passwd_no_x`.
- Validates regression-sensitive CLI diagnostics and non-mutating behavior.

**Risks**
- Brittle to exact wording/punctuation changes in `pwck` output.
- Locale/i18n differences could break strict text matching if tests are not locale-pinned.
- Minor formatting changes (whitespace/newlines) may produce false failures.

**Study notes**
- Confirm whether harness checks exact match vs pattern/substring.
- Check companion fixtures (`passwd`, `shadow`, expected exit status) to understand full contract.
- If maintaining tests across versions, consider stabilizing via locale (`LC_ALL=C`) and tolerant matching where appropriate.

