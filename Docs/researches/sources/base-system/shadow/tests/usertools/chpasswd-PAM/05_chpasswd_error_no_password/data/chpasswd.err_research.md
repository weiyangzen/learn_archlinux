# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/data/chpasswd.err

Source group: `group-007577-7a25dfcabff7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/data/chpasswd.err`

### Purpose
Golden stderr fixture for a negative `chpasswd` test case where one input line is missing a password field.

### Important symbols / configuration
- `chpasswd: line 2: missing new password`
- Key checks encoded in this single line:
1. Program prefix is `chpasswd`.
2. Parser reports exact failing record (`line 2`).
3. Failure reason text is `missing new password`.

### Dependencies
- Depends on test harness comparing actual stderr to this exact expected text.
- Implicit dependency on `chpasswd` diagnostic wording stability (or harness normalization, if any).

### Integration role
Used as the assertion target for error-path behavior in `05_chpasswd_error_no_password`, validating input validation and user-facing diagnostics.

### Risks
- Brittle against wording/localization/version changes in `chpasswd` output.
- If line numbering behavior changes, this fixture will fail even if failure semantics remain correct.

### Study notes
- High-signal regression sentinel for parser error reporting.
- If tests are flaky across distros/locales, check whether stderr matching is strict byte-for-byte.

---

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/data/shadow`

### Purpose
Seed `/etc/shadow` fixture for the same negative test, providing a controlled account database before running `chpasswd`.

### Important symbols / configuration
- Standard shadow entries for system users (`daemon`, `bin`, `sys`, etc.) with locked passwords (`*`/`!`).
- `root` has an existing MD5-style hash (`$1$...`), representing a pre-existing valid credential state.
- `nobody:@PASS_MD5 test@:@TODAY@:0:99999:7:::` includes template tokens:
1. `@PASS_MD5 test@` likely placeholder-expanded by harness for deterministic hash injection.
2. `@TODAY@` likely placeholder-expanded to current day count.
- Field policy values (`0:99999:7`) encode min/max/expiry warning defaults.

### Dependencies
- Test harness token substitution mechanism for `@PASS_MD5 ...@` and `@TODAY@`.
- `chpasswd`/PAM path reading and writing shadow data in fixture environment.

### Integration role
Provides baseline state so the error case can verify behavior against realistic shadow content (and likely confirm no unintended credential updates on malformed input).

### Risks
- Placeholder expansion must be consistent; failed substitution can invalidate test meaning.
- MD5-related tokening reflects legacy hashing context; future policy hardening might require fixture updates.
- If account ordering or exact content is asserted elsewhere, small edits can cause unrelated failures.

### Study notes
- Treat this as a test data contract, not production policy guidance.
- When debugging failures, first confirm token expansion output before inspecting `chpasswd` logic.

