# Research: sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/data/passwd

Source group: `group-007690-885e47fe9413`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/data/passwd`

**Purpose**
- Test fixture for a `chpasswd` scenario where no shadow file is present.
- Provides a synthetic `/etc/passwd`-style dataset so password updates are exercised directly against passwd entries instead of `/etc/shadow`.

**Important symbols / configuration**
- Standard 7-field passwd records (`name:passwd:uid:gid:gecos:home:shell`).
- Most users use `x` in password field, but two entries embed template tokens:
  - `lp:@PASS_DES test2@...`
  - `nobody:@PASS_DES test@...`
- `@PASS_DES ...@` appears to be a harness placeholder for DES-hash materialization at test runtime.
- Includes realistic system-account spread (UID/GID low IDs + `65534` nobody) to mimic baseline system passwd content.

**Dependencies**
- Depends on shadow test harness/token expansion logic that resolves `@PASS_DES ...@`.
- Depends on `chpasswd` behavior when `/etc/shadow` is absent and passwd file carries password hashes.
- Implicitly depends on strict passwd parser expectations (field count, delimiters, numeric UID/GID).

**Integration role**
- Input data for test case `03_chpasswd_no_shadow_file`.
- Likely paired with expected-output files and runner scripts in the same test directory to validate update semantics and compatibility in non-shadow mode.

**Risks / edge considerations**
- Placeholder substitution failure would invalidate test semantics (false failures).
- DES-hash usage is legacy/weak cryptographically; acceptable for compatibility testing but easy to misread as best practice.
- Mixing `x` entries with hash-bearing entries can mask assumptions if test code expects uniform password-field policy.

**Study notes**
- Confirm where `@PASS_DES` is expanded and whether expansion is deterministic across environments.
- Verify which account(s) `chpasswd` input targets in this case (likely `lp`/`nobody`), since only those expose explicit hash tokens.
- Compare with adjacent test cases to understand expected behavior differences between shadow-present vs shadow-absent flows.

