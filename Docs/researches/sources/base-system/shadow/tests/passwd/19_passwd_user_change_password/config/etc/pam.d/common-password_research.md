# Research: sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/pam.d/common-password

Source group: `group-006893-b58407e247ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/19_passwd_user_change_password/config/etc/pam.d/common-password`

### Purpose
Test PAM password stack fixture for the `passwd` test case (`19_passwd_user_change_password`).  
Defines how password-change requests are processed in this test environment, via `common-password` include semantics.

### Important symbols / configuration
- `password [success=1 default=ignore] pam_unix.so obscure sha256`
  - Primary password module.
  - Uses `pam_unix` with `obscure` policy checks and `sha256` hashing.
  - Control flag jumps over next rule on success (`success=1`).
- `password requisite pam_deny.so`
  - Immediate hard-fail fallback if no prior module has succeeded.
- `password required pam_permit.so`
  - Ensures a positive stack result is available when control-flow jumps would otherwise leave no success code.
- Comments indicate this file pattern is normally managed by `pam-auth-update`; here it is static test config.

### Dependencies
- PAM framework and parser for `/etc/pam.d/*`.
- PAM modules:
  - `pam_unix.so`
  - `pam_deny.so`
  - `pam_permit.so`
- Service-specific PAM files must include `common-password` for this stack to apply.

### Integration role
- Acts as shared password policy backend for the test’s simulated `/etc/pam.d` tree.
- Controls expected behavior when `passwd` attempts user password changes in the test scenario.
- Encodes both success path (`pam_unix`) and deterministic failure/stack-finalization behavior (`pam_deny`/`pam_permit`).

### Risks / caveats
- Hash choice is `sha256` (not `sha512`), which may differ from distro defaults and could affect expectation portability.
- `obscure` introduces policy-driven rejection risk for weak test passwords.
- Reliance on PAM control-flow (`success=1`) makes behavior sensitive to rule ordering.
- Using `pam_permit` is safe in this narrow stack design but can be dangerous if copied blindly into broader auth configs.

### Study notes
- Validate how the corresponding service PAM file includes `common-password` in this test case.
- Compare expected test passwords against `obscure` rules to explain acceptance/rejection outcomes.
- For debugging, map return-code flow:
  1. `pam_unix` success skips `pam_deny`
  2. `pam_permit` finalizes stack
  3. If `pam_unix` does not succeed, `pam_deny` terminates with failure.

