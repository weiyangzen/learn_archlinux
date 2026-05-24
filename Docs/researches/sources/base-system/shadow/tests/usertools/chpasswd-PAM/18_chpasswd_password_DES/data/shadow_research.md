# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/18_chpasswd_password_DES/data/shadow

Source group: `group-007617-70b9378b1558`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/18_chpasswd_password_DES/data/shadow`

**Purpose**
- Test fixture for `shadow` project’s `chpasswd` + PAM behavior when DES-style password hashes are expected.
- Represents the `/etc/shadow` state used as input/expected baseline in test case `18_chpasswd_password_DES`.

**Important symbols / configuration**
- Standard shadow entry format: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- Most system accounts are locked (`*` or `!`), which keeps focus on specific test users.
- Key templated fields:
  - `lp:@PASS_DES test2@:@TODAY@:0:99999:7:::`
  - `nobody:@PASS_DES test@:@TODAY@:0:99999:7:::`
- `@PASS_DES ...@` appears to be a test harness macro placeholder for a DES hash derived from given plaintext (`test`, `test2`).
- `@TODAY@` is a dynamic placeholder for current day count in shadow date format.
- `root` uses a fixed MD5-style hash (`$1$...`), likely to ensure unrelated accounts remain stable.

**Dependencies**
- Depends on test framework/template substitution that resolves `@PASS_DES ...@` and `@TODAY@`.
- Coupled to PAM + `chpasswd` test logic and expected hash algorithm configuration (DES path).
- Relies on shadow file parser semantics from `shadow` utilities.

**Integration role**
- Acts as controlled account database input for the DES-password test scenario.
- Verifies that only intended accounts/hash formats are changed or interpreted correctly under PAM policies.
- Helps distinguish DES-targeted behavior from other hash formats (e.g., root MD5 entry).

**Risks / fragility**
- Placeholder substitution failures (`@PASS_DES`, `@TODAY@`) can cause false negatives unrelated to PAM behavior.
- DES availability/policy differences across environments (PAM/libcrypt defaults, FIPS settings) may break expectations.
- Static day values for other accounts (`12977`, `12991`) may be harmless but can confuse date-sensitive assertions if tests are over-strict.

**Study notes**
- Compare this fixture with neighboring test cases (non-DES or different PAM settings) to isolate what changes per algorithm.
- Confirm in harness code how `@PASS_DES <plaintext>@` is generated (salt, deterministic/non-deterministic behavior).
- Check whether assertions validate exact hash strings or only hash prefix/algorithm class.

