# Research: sources/base-system/shadow/tests/newusers/16_update_existing-home/config/etc/pam.d/common-password

Source group: `group-006660-e23d9d2c94e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/16_update_existing-home/config/etc/pam.d/common-password`

### Purpose
Defines the shared PAM password-change stack used by services that include `common-password`. In this test fixture, it provides the password policy/auth flow that `newusers` (via `chpasswd` PAM service) will use when setting/updating passwords.

### Important Symbols / Configuration
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary module for password updates.
  - Control flag jumps over next rule on success (`success=1`).
  - `obscure` enables stronger password checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard fail fallback if no prior module succeeds.
- `password required pam_permit.so`
  - Ensures a positive stack result path when appropriate, avoiding failure due only to missing success code.
- Comments indicate Debian/Ubuntu-style `pam-auth-update` managed block layout (`Primary` + `Additional` sections).

### Dependencies
- PAM framework and module loading.
- `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Inclusion by service-specific PAM files (e.g., `newusers` file below).

### Integration Role
Acts as reusable password policy/control logic for multiple services. In this test scenario, behavior of `newusers` password operations is indirectly controlled here.

### Risks
- `obscure` policy can reject passwords unexpectedly in tests if inputs are weak.
- Control-flag semantics (`success=1`, `default=ignore`) are subtle; edits can silently change accept/deny behavior.
- Managed-block assumptions (`pam-auth-update`) may differ across distros or minimal test environments.

### Study Notes
- Verify exact `pam_unix` `obscure` checks in target PAM version.
- Trace stack evaluation order to confirm when `pam_deny` is reached vs skipped.
- For portability analysis, compare with non-Debian PAM defaults.

---

## FILE: `sources/base-system/shadow/tests/newusers/16_update_existing-home/config/etc/pam.d/newusers`

### Purpose
Service PAM file for Shadow `chpasswd`/`newusers` password updates. It delegates password policy and module logic to shared config.

### Important Symbols / Configuration
- `@include common-password`
  - Pulls in the full password stack from `common-password`.
  - No local overrides are defined here.

### Dependencies
- Depends directly on presence and correctness of `common-password`.
- Depends on PAM include processing and module availability from included file.

### Integration Role
Thin integration point connecting Shadow `newusers` test execution to the shared PAM password stack. This keeps service config minimal and centralizes policy in one file.

### Risks
- Any breakage or policy change in `common-password` immediately affects `newusers`.
- If include resolution differs by environment, test behavior may diverge.

### Study Notes
- For debugging password-update failures in this test case, inspect `common-password` first.
- Confirm PAM service name mapping (`newusers`/`chpasswd`) in the test harness and runtime PAM logs.

