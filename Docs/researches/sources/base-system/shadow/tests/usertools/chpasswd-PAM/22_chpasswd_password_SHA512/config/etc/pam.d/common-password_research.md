# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/22_chpasswd_password_SHA512/config/etc/pam.d/common-password

Source group: `group-007632-df10a450bc22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/22_chpasswd_password_SHA512/config/etc/pam.d/chpasswd`

- **Purpose**: Service-specific PAM entry for `chpasswd` in this test fixture. It delegates all password policy/auth logic to a shared file.
- **Important symbols/config**:
  - `@include common-password`: imports the `common-password` PAM stack.
- **Dependencies**:
  - PAM include mechanism.
  - Local file `config/etc/pam.d/common-password` for actual module behavior.
- **Integration role**:
  - Acts as the `chpasswd` PAM hook point in the Shadow test scenario `22_chpasswd_password_SHA512`.
  - Keeps service file minimal so test behavior is controlled in one shared stack file.
- **Risks**:
  - Any change in `common-password` directly changes `chpasswd` behavior.
  - No service-local override here, so debugging requires tracing included stack.
- **Study notes**:
  - For behavior analysis, this file alone is insufficient; inspect included stack and system crypt defaults.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/22_chpasswd_password_SHA512/config/etc/pam.d/common-password`

- **Purpose**: Defines the password-changing PAM stack used by `chpasswd` (via include) in this fixture.
- **Important symbols/config**:
  - `password [success=1 default=ignore] pam_unix.so obscure`
    - Primary module is `pam_unix.so`; `obscure` enables additional password-quality checks.
    - Control flag jumps over next rule on success.
  - `password requisite pam_deny.so`
    - Immediate failure fallback if prior path does not succeed.
  - `password required pam_permit.so`
    - Ensures a positive stack state when appropriate; typical pam-auth-update scaffold pattern.
- **Dependencies**:
  - PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - PAM control-flag semantics (`success=1`, `default=ignore`, `requisite`, `required`).
- **Integration role**:
  - Central policy stack consumed by `chpasswd` in this test directory.
  - Mirrors Debian/Ubuntu-style `common-password` template managed by `pam-auth-update`.
- **Risks**:
  - Despite scenario name containing `SHA512`, this file does not explicitly set hash method (no `sha512` option shown); resulting hash algorithm may depend on external defaults.
  - `obscure` can reject passwords based on quality rules, which may affect test determinism.
- **Study notes**:
  - To confirm SHA-512 behavior, inspect related crypt config (e.g., PAM defaults, `login.defs`, libc/crypt policy) in the same test fixture.
  - Validate expected control-flow with PAM stack tracing when diagnosing failures.

