# Research: sources/base-system/shadow/tests/newusers/01_create_user/config/etc/pam.d/common-password

Source group: `group-006600-b90ebb063a0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/01_create_user/config/etc/pam.d/common-password`

### Purpose
Test fixture for PAM password stack used by `newusers`/`chpasswd` path in this scenario. It models a Debian-style `common-password` include file so password-setting behavior is deterministic during the test.

### Important symbols / configuration
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module.
  - Control syntax means: on success, skip next rule (`success=1`); otherwise ignore and continue.
  - `obscure` enables stricter password quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard fail fallback if no prior module succeeded.
- `password required pam_permit.so`
  - Forces a non-error success state in stack-finalization flow when needed (as comments note).

### Dependencies
- PAM framework and parser (`pam.d` semantics).
- `pam_unix.so`, `pam_deny.so`, `pam_permit.so` modules present in runtime image.
- Included by service-specific PAM files (here: `newusers` fixture).

### Integration role
Acts as the shared password policy backend for the `newusers` PAM service fixture. The `newusers` config delegates all password-change logic to this file.

### Risks
- `obscure` can reject weak/generated test passwords, causing brittle tests if fixtures use low-complexity values.
- Behavior is distro/PAM-version sensitive (control-flag interpretation and module availability).
- If module files are missing in test environment, failures may look like auth logic bugs.

### Study notes
- Key control-flow pattern: `pam_unix` success jumps over `pam_deny`; otherwise deny triggers.
- This is intentionally minimal; comments mirror Debian defaults but only active lines matter for test outcomes.

---

## FILE: `sources/base-system/shadow/tests/newusers/01_create_user/config/etc/pam.d/newusers`

### Purpose
Service-specific PAM config for Shadow’s `chpasswd`/`newusers` operation in this test case.

### Important symbols / configuration
- `@include common-password`
  - Imports the full password stack from sibling PAM config instead of defining local rules.

### Dependencies
- Relies entirely on `common-password` file content and PAM include resolution.
- Implicit dependency on Shadow tool invoking PAM service name mapped to this file.

### Integration role
Thin adapter layer: binds `newusers` service to shared password policy stack, ensuring test exercises include-chain behavior rather than standalone module rules.

### Risks
- Include path/name mismatch breaks password updates.
- Any upstream changes to `common-password` immediately alter `newusers` behavior (tight coupling).

### Study notes
- This file contains no direct auth logic; debugging failures requires inspecting included `common-password` first.
- Good indicator that test is validating integration with distro-like PAM layout, not custom per-service policy.

