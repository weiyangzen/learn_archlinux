# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/27_chpasswd_no_shadow_file_1st_invalid_passwd_entry/config/etc/pam.d/common-password

Source group: `group-007652-75fa7f0823c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/27_chpasswd_no_shadow_file_1st_invalid_passwd_entry/config/etc/pam.d/chpasswd`

- **Purpose**
  - Service-specific PAM entrypoint for Shadow’s `chpasswd` in this test fixture.
  - Delegates password policy/auth stack to shared config via `@include common-password`.

- **Important symbols/configuration**
  - `@include common-password`: imports the full password stack defined in sibling PAM config.

- **Dependencies**
  - Hard dependency on `config/etc/pam.d/common-password` content and semantics.
  - Runtime dependency on PAM include processing and modules referenced by included file.

- **Integration role**
  - Minimal wrapper that binds `chpasswd` service name to the reusable “common-password” policy.
  - Keeps test setup aligned with distro-style PAM layering (service file + common include).

- **Risks**
  - If include resolution fails or `common-password` is missing/misnamed, `chpasswd` PAM flow breaks.
  - Behavior is fully indirect; debugging requires inspecting included stack, not this file.

- **Study notes**
  - This file is intentionally tiny; meaningful behavior lives in `common-password`.
  - Good point to verify include-path behavior in isolated test roots/chroots.

---

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/27_chpasswd_no_shadow_file_1st_invalid_passwd_entry/config/etc/pam.d/common-password`

- **Purpose**
  - Defines the shared PAM **password** stack used by services (including `chpasswd` here).
  - Encodes default password-change handling and fallback behavior.

- **Important symbols/configuration**
  - `password [success=1 default=ignore] pam_unix.so obscure md5`
    - Primary module: `pam_unix.so`.
    - Control flags: on success, skip next rule (`success=1`); otherwise ignore by default.
    - Options shown: `obscure`, `md5`.
  - `password requisite pam_deny.so`
    - Hard fail fallback when prior modules do not produce success path.
  - `password required pam_permit.so`
    - Ensures a positive stack return path exists when appropriate (per file comments).

- **Dependencies**
  - PAM core + modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - Service configs that `@include` this file (e.g., `chpasswd`).
  - Password storage/auth backend behavior of `pam_unix` (system passwd/shadow state).

- **Integration role**
  - Centralized password-policy block reused across service PAM configs.
  - In this test case, it is the effective logic behind `chpasswd` execution.

- **Risks**
  - `md5` is a weak/legacy hash option by modern standards (security concern in real deployments).
  - Control-flow (`success=1`, fallback deny, final permit) is subtle; small edits can invert outcomes.
  - Comments indicate distro tooling (`pam-auth-update`) typically manages this block; manual drift risk.

- **Study notes**
  - For behavior analysis, trace PAM control flags step-by-step rather than reading module list only.
  - In this specific test scenario (“no shadow file / invalid passwd entry”), `pam_unix` edge behavior is likely the key determinant.

