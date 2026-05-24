# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/04_chpasswd_no_shadow_entry/config/etc/pam.d/common-password

Source group: `group-007572-4a013758522c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/04_chpasswd_no_shadow_entry/config/etc/pam.d/chpasswd`

**Purpose**
- Service-specific PAM entrypoint for Shadow’s `chpasswd` in this test fixture.
- Delegates all password-change policy to `common-password` via `@include`.

**Important symbols / configuration**
- `@include common-password`: imports the shared password stack; this file intentionally keeps no local module rules.

**Dependencies**
- Linux-PAM include mechanism.
- Companion file: `config/etc/pam.d/common-password` in the same fixture tree.

**Integration role**
- Acts as the PAM hook used by the `04_chpasswd_no_shadow_entry` scenario.
- Ensures test behavior is driven by shared password modules, not per-service custom rules.

**Risks**
- If include resolution differs by environment, behavior can drift.
- Any change in `common-password` directly changes `chpasswd` behavior in this test.

**Study notes**
- Minimal wrapper pattern: service file is only a dispatcher to shared policy.


### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/04_chpasswd_no_shadow_entry/config/etc/pam.d/common-password`

**Purpose**
- Defines the password module stack used by included services (here, `chpasswd`) in this fixture.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password update module (`pam_unix`), with control flow jump on success.
  - `obscure` enables extra password-quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard fail fallback when no prior module succeeds.
- `password required pam_permit.so`
  - Seeds positive status to avoid “no success code set” failures in this control-flow style.

**Dependencies**
- PAM core and modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Commented assumptions reference Debian/Ubuntu-style `pam-auth-update` management conventions.

**Integration role**
- Shared policy block consumed by `chpasswd` through `@include`.
- In this test context, it is the decisive logic for how password change attempts are accepted/rejected.

**Risks**
- Module availability/path differences across distros can break reproducibility.
- PAM control-flag semantics (`[success=1 default=ignore]`, `requisite`, `required`) are easy to misread; small edits can invert outcomes.
- `obscure` behavior may affect edge-case test expectations if password data changes.

**Study notes**
- Useful for understanding PAM stack flow:
  1. Try `pam_unix`.
  2. If not successful, `pam_deny` enforces failure.
  3. `pam_permit` maintains stack return consistency for this layout.
- File comments are mostly template/documentation; active behavior is in the three `password` lines.

