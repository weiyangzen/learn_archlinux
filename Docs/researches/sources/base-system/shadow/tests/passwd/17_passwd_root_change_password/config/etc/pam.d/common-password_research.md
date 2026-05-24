# Research: sources/base-system/shadow/tests/passwd/17_passwd_root_change_password/config/etc/pam.d/common-password

Source group: `group-006885-e9c9275495b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/17_passwd_root_change_password/config/etc/pam.d/common-password`

### Purpose
Shared PAM password stack used by service-specific PAM configs in this test fixture. In this `passwd` test context, it defines how password-change attempts are evaluated (including root-triggered password changes).

### Important symbols / configuration
- `password [success=1 default=ignore] pam_unix.so obscure md5`
  - Primary password module.
  - Control syntax means: on success, skip next rule; on other outcomes, ignore and continue.
  - Options:
    - `obscure`: enables stricter password-quality checks in `pam_unix`.
    - `md5`: hash algorithm selection for password updates in this fixture.
- `password requisite pam_deny.so`
  - Hard-fail fallback if prior modules did not produce a success path.
- `password required pam_permit.so`
  - Ensures a positive return can exist in stack flow; part of Debian-style `pam-auth-update` template logic.
- Comments indicate this file is managed by `pam-auth-update` and structured as “Primary” + fallback + “Additional” blocks.

### Dependencies
- PAM framework and parser behavior for control flags/jump logic.
- Modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- `pam-auth-update` conventions (file structure and managed block assumptions).

### Integration role
- Meant to be `include`d by service-specific files (e.g., `passwd` PAM service config).
- In this test case, it supplies deterministic password-change policy for validating root password-change behavior in `shadow` tests.

### Risks / gotchas
- `md5` is legacy/weak by modern standards; behavior may differ from current defaults (`sha512`/`yescrypt`) on newer systems.
- Stack control is order-sensitive; changing module order or control flags can invert pass/fail outcomes.
- `obscure` policy checks can cause environment-dependent failures if test passwords are borderline.
- `pam-auth-update` managed-file expectations may conflict with manual edits in real systems.

### Study notes
- Verify the corresponding service PAM file (`passwd`) to confirm inclusion path and exact stack execution.
- Compare this fixture with newer distro `common-password` templates to understand portability limits of the test.
- For failure analysis, trace PAM return codes through the jump (`success=1`) and fallback chain.

