# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/config/etc/pam.d/common-password

Source group: `group-007640-71473f0ef11e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/config/etc/pam.d/chpasswd`

- **Purpose**: Service-specific PAM entrypoint for Shadow’s `chpasswd` test scenario.
- **Important symbols/config**:  
  `@include common-password` delegates the entire password-change policy to `common-password`.
- **Dependencies**: PAM include mechanism and whatever modules are defined in `common-password`.
- **Integration role**: Connects `chpasswd` to the shared password stack so test behavior is controlled centrally via one file.
- **Risks / caveats**:  
  No local overrides here; any expected hash algorithm/round behavior must come from included configs or PAM/module defaults elsewhere.
- **Study notes**:  
  For this test case (`SHA512_rounds_9000`), this file alone does not encode SHA512 or rounds; verification must continue in included PAM config and other test config files.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/24_chpasswd_password_SHA512_rounds_9000/config/etc/pam.d/common-password`

- **Purpose**: Shared PAM password stack used by services (including `chpasswd`) in this test fixture.
- **Important symbols/config**:
  - `password [success=1 default=ignore] pam_unix.so obscure`  
    Primary password module; control flag skips next rule on success.
  - `password requisite pam_deny.so`  
    Immediate failure fallback when prior modules do not succeed.
  - `password required pam_permit.so`  
    Ensures a positive stack result path when control-flow jumps would otherwise leave no success code.
- **Dependencies**: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`; PAM control-flag semantics; optional distro tooling (`pam-auth-update`) per comments.
- **Integration role**: Defines the actual password-changing policy consumed by `chpasswd` through include indirection.
- **Risks / caveats**:
  - `obscure` enforces complexity checks that can cause test failures with weak inputs.
  - No explicit `sha512`/`rounds` option shown in `pam_unix.so`; expected SHA512/9000 behavior must rely on defaults or other files (e.g., system crypto/login defs).
  - Comments indicate this file is typically managed by `pam-auth-update`; manual edits can drift from generated state in real systems.
- **Study notes**:
  - The control flow is intentionally minimal and deterministic for tests.
  - To confirm this case’s stated rounds setting, inspect sibling config outside this file (likely `login.defs`, PAM module args in other variants, or test harness setup).

