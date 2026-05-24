# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/21_chpasswd_password_SHA256_rounds_9000/config/etc/pam.d/common-password

Source group: `group-007628-c7810225659c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/21_chpasswd_password_SHA256_rounds_9000/config/etc/pam.d/chpasswd`

- **Purpose**
  - Service-specific PAM entry for Shadow’s `chpasswd` in this test fixture.
  - Delegates actual password policy/behavior to shared config via include.

- **Important symbols/configuration**
  - `@include common-password`: the only operative directive; imports the password stack from `common-password`.

- **Dependencies**
  - Depends directly on `config/etc/pam.d/common-password` content.
  - Implicitly depends on PAM include semantics and modules referenced downstream.

- **Integration role**
  - Acts as a thin integration point so `chpasswd` uses the same password module chain as other services.
  - In this test scenario, any hashing/check behavior comes from included stack, not this file itself.

- **Risks**
  - Very high coupling to shared file: changes in `common-password` alter `chpasswd` behavior immediately.
  - No service-local overrides; cannot enforce `chpasswd`-specific policy here.

- **Study notes**
  - For behavior debugging, start with this file only to confirm include wiring, then inspect included stack.
  - Given the test path mentions `SHA256_rounds_9000`, verify where rounds/hash algorithm are actually set (not visible here).

---

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/21_chpasswd_password_SHA256_rounds_9000/config/etc/pam.d/common-password`

- **Purpose**
  - Shared PAM password stack intended to be included by service-specific files.
  - Defines control flow for password change operations.

- **Important symbols/configuration**
  - `password [success=1 default=ignore] pam_unix.so obscure`
    - Primary password module; `obscure` enables legacy complexity checks behavior referenced in comments.
    - Control flag jumps over next rule on success (`success=1`).
  - `password requisite pam_deny.so`
    - Immediate hard fail if reached.
  - `password required pam_permit.so`
    - Ensures a positive return path if stack logic otherwise yields no success code.
  - Comment block indicates this follows `pam-auth-update` style “Primary/Additional” structure.

- **Dependencies**
  - Runtime dependency on PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - Depends on PAM control-flag evaluation semantics (`success=1`, `default=ignore`, `requisite`, `required`).

- **Integration role**
  - Central policy point reused by `chpasswd` (and potentially other services in fixture).
  - Provides deterministic fallback behavior: deny if primary doesn’t succeed, then normalize return handling.

- **Risks**
  - No explicit hash algorithm/rounds options are present in the shown `pam_unix.so` line; test intent (`SHA256_rounds_9000`) may rely on external defaults or other config not shown.
  - `obscure` checks can cause password update failures that may look like hashing issues if not isolated.
  - Shared-file blast radius: edits affect all including services.

- **Study notes**
  - To validate test expectations, trace effective `pam_unix` hashing parameters from all config sources used by this fixture.
  - Confirm control-flow path with a failing vs passing password to ensure `pam_deny`/`pam_permit` behavior matches assumptions.

