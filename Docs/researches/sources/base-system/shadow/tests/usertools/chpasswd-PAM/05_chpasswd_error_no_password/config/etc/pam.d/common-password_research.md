# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/config/etc/pam.d/common-password

Source group: `group-007576-d3020cec3917`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/config/etc/pam.d/chpasswd`

### Purpose
PAM service definition for `chpasswd` in this test fixture. It delegates all password-change policy to a shared include.

### Important symbols / configuration
- `@include common-password`
  - Pulls in the password stack from `common-password` for this service.
  - No service-local overrides are defined here.

### Dependencies
- Depends on PAM include processing support and on the sibling file:
  - `config/etc/pam.d/common-password`
- Runtime module dependencies are indirect (resolved via included file).

### Integration role
- Acts as the entrypoint PAM policy for Shadow’s `chpasswd` test case `05_chpasswd_error_no_password`.
- Keeps this fixture minimal so behavior under test is driven by the shared password stack.

### Risks
- If include resolution differs across PAM implementations/environments, test behavior could drift.
- No local guardrails: any change in `common-password` directly changes this service’s behavior.

### Study notes
- For this test, error semantics likely come from how `chpasswd` invokes PAM plus stack behavior in `common-password`, not from logic in this file itself.

---

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/05_chpasswd_error_no_password/config/etc/pam.d/common-password`

### Purpose
Defines the reusable PAM password stack used by `chpasswd` in this fixture, modeled after Debian/Ubuntu-style `common-password`.

### Important symbols / configuration
- `password [success=1 default=ignore] pam_unix.so obscure md5`
  - Primary password-change module.
  - Control flags mean success skips the next rule; non-success defaults to ignore.
  - Options:
    - `obscure`: enables additional password quality checks in `pam_unix`.
    - `md5`: selects MD5 hashing (legacy; intentionally present in old-style configs).
- `password requisite pam_deny.so`
  - Immediate failure path if reached.
- `password required pam_permit.so`
  - Ensures a positive stack result exists when prior modules only “jump/ignore”.

### Dependencies
- PAM modules:
  - `pam_unix.so`
  - `pam_deny.so`
  - `pam_permit.so`
- PAM control-flag semantics (`success=1`, `default=ignore`, `requisite`, `required`).

### Integration role
- Central policy block consumed by `pam.d/chpasswd`.
- Determines pass/fail behavior for password updates in this test scenario; particularly relevant for malformed input cases (e.g., missing password).

### Risks
- `md5` is cryptographically obsolete; acceptable for test fixtures but risky if reused outside tests.
- Stack behavior is subtle: jump/ignore logic can be misread, causing incorrect assumptions about failure paths.
- Environment variance (module versions/options) may affect edge-case outcomes and test determinism.

### Study notes
- To understand the “no password” error case, trace control flow with PAM return codes from `pam_unix` under empty/malformed new-password input.
- The comment about `pam-auth-update` indicates this is a borrowed real-world template; in this repo it serves as deterministic test config, not distro-managed live policy.

