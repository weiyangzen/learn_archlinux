# Research: sources/base-system/shadow/tests/passwd/18_passwd_root_change_password_user/config/etc/pam.d/common-password

Source group: `group-006889-bcfdcd7d034a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/18_passwd_root_change_password_user/config/etc/pam.d/common-password`

### Purpose
Defines the shared PAM password-change stack (`common-password`) used by service-specific PAM configs. In this test fixture, it models how password updates are validated/accepted during `passwd` flows.

### Important symbols / configuration
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module.
  - `obscure` enables extra password-quality checks in `pam_unix`.
  - Control syntax means:
    - on success: skip next rule (`success=1`)
    - otherwise: ignore failure here and continue (`default=ignore`)
- `password requisite pam_deny.so`
  - Hard-fail fallback if no earlier module has produced a successful path.
- `password required pam_permit.so`
  - Ensures a positive stack result exists when control flow jumps; prevents “no success code set” style failure.
- Comments indicate this file is typically managed by `pam-auth-update`, with “Primary” and “Additional” blocks.

### Dependencies
- PAM framework include mechanism from service-specific files.
- PAM modules:
  - `pam_unix.so`
  - `pam_deny.so`
  - `pam_permit.so`
- Operational behavior depends on module availability and PAM control-flag semantics.

### Integration role
Acts as a shared include target for password changes across services. In the `shadow/tests/passwd/...` context, it is part of the controlled PAM environment for testing root-driven password changes for another user.

### Risks / gotchas
- Security posture is highly order-dependent; moving `pam_permit.so` or `pam_deny.so` can weaken or break enforcement.
- `default=ignore` on `pam_unix` means non-success does not immediately fail; relies on downstream `pam_deny.so`.
- Comments discuss `sha512`, but active config does **not** pass `sha512`; effective hash behavior depends on `pam_unix` defaults in test/runtime environment.
- If this fixture diverges from host distro PAM defaults, test outcomes may not mirror production policy.

### Study notes
- Review PAM control flag behavior (`[success=1 default=ignore]`, `requisite`, `required`) to understand exact branch flow.
- Compare with corresponding `common-auth`/service PAM files in the same test tree to see full stack behavior.
- Treat this as a policy-critical file: minor edits can invert allow/deny outcomes.

