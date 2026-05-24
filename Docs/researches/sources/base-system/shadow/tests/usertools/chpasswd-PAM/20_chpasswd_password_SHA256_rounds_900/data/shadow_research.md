# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/20_chpasswd_password_SHA256_rounds_900/data/shadow

Source group: `group-007625-7b4ad37c90c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/20_chpasswd_password_SHA256_rounds_900/data/shadow`

### Purpose
This is a **test fixture** for a `chpasswd` + PAM scenario. It provides a baseline `/etc/shadow`-style database where selected accounts (`lp`, `nobody`) use placeholder SHA-256 password values that the test harness likely materializes before execution.

### Important symbols / configuration
- Shadow record format is standard: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- `@PASS_SHA256 test2@` and `@PASS_SHA256 test@` are template tokens, not final hashes.
- `@TODAY@` is a template token for `lastchg` (days since epoch).
- Most system accounts use `*` (locked/no password), and `Debian-exim` uses `!` (disabled).
- `root` is preset with `$1$...` (MD5-crypt format), useful as an unchanged control entry.

### Dependencies
- Test preprocessor/token substitution logic that resolves `@PASS_SHA256 ...@` and `@TODAY@`.
- `chpasswd` test driver in `shadow` test suite.
- PAM + crypt backend (`libxcrypt`/`crypt(3)`) to validate resulting hash algorithm/parameters.

### Integration role
This file is input state for the specific test case directory (`...SHA256_rounds_900...`). The test likely runs `chpasswd`, then checks whether password hashes for target users are generated as SHA-256 with the configured rounds behavior while non-target accounts remain unchanged/locked.

### Risks
- Name/path says `SHA256_rounds_900`, but this file itself does not encode rounds explicitly; rounds behavior is probably configured elsewhere, so failures may come from external config mismatch.
- If token substitution fails, test may silently operate on literal `@PASS_SHA256 ...@` strings.
- Mixed hash schemes in one fixture (`$1$` for root vs SHA-256 targets) can confuse analysis if assertions are not account-specific.

### Study notes
- Correlate this fixture with the same test case’s PAM/login defs and expected-output assertions.
- Verify where `@PASS_SHA256 ...@` is expanded and whether expansion includes `rounds=900` in `$5$rounds=...$` format.
- Check assertions for both positive updates (`lp`, `nobody`) and invariants (locked system accounts unchanged).

