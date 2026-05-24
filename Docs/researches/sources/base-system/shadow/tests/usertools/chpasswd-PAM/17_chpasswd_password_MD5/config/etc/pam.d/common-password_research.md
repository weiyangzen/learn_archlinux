# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/17_chpasswd_password_MD5/config/etc/pam.d/common-password

Source group: `group-007612-6a1936cf9bf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/17_chpasswd_password_MD5/config/etc/pam.d/chpasswd`

### Purpose
Service-specific PAM entry for `chpasswd` in this test fixture. It delegates all password logic to a shared policy file.

### Important symbols / configuration
- `@include common-password`
  - Pulls in the `common-password` PAM stack instead of defining modules locally.

### Dependencies
- PAM include mechanism (`@include` support).
- The referenced file `etc/pam.d/common-password` must exist and be valid.

### Integration role
- Acts as the binding point between Shadow’s `chpasswd` service and the shared password module chain used in this test scenario.
- Keeps service file minimal so behavior is controlled centrally via `common-password`.

### Risks
- Any change in `common-password` immediately changes `chpasswd` behavior.
- If include resolution fails, `chpasswd` password updates may fail or behave unexpectedly.

### Study notes
- For this test case, actual hashing/enforcement behavior is not in this file; it must be inferred from included config and surrounding test harness.


## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/17_chpasswd_password_MD5/config/etc/pam.d/common-password`

### Purpose
Defines the shared PAM password stack used by services (including `chpasswd`) in this fixture.

### Important symbols / configuration
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module is `pam_unix`.
  - Control flag jumps over next rule on success (`success=1`).
  - `obscure` enables additional password-quality checks.
- `password requisite pam_deny.so`
  - Hard-fail fallback when no prior module succeeds.
- `password required pam_permit.so`
  - Ensures stack can return success state in control-flow cases where no module sets one.
- Comments describe optional `md5` behavior, but the active `pam_unix.so` line shown does **not** include `md5`.

### Dependencies
- PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- PAM control-flag semantics for `success=1`, `requisite`, `required`.

### Integration role
- Central password policy stack included by `chpasswd` service config.
- Determines password change acceptance path and failure behavior for this test environment.

### Risks
- Potential mismatch with test intent: directory name implies MD5-focused scenario, but explicit `md5` option is absent in active module line.
- `obscure` may introduce policy-driven failures that affect deterministic test outcomes.
- Algorithm outcome may depend on external defaults (e.g., PAM/libcrypt defaults) if not explicitly pinned here.

### Study notes
- Verify how this test asserts “MD5”: explicit PAM option vs system default/environ.
- Check adjacent fixture files (e.g., `login.defs`, test driver expectations, generated hash checks) to confirm where encryption method is actually fixed.

