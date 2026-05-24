# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/config/etc/pam.d/common-password

Source group: `group-007604-ac143d376144`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/config/etc/pam.d/chpasswd`

### Purpose
Service-specific PAM entrypoint for `chpasswd` in this test fixture. It delegates password policy/processing to shared config.

### Important symbols/configuration
- `@include common-password`: imports the common password stack instead of defining modules inline.

### Dependencies
- Depends on PAM include semantics and the referenced file:
  - `config/etc/pam.d/common-password`

### Integration role
- Connects Shadow’s `chpasswd` service to the shared password module chain used by this scenario (`14_chpasswd_password_encrypted`).
- Keeps service file minimal while allowing behavior changes via `common-password`.

### Risks
- If include resolution fails or file path/layout differs in test/runtime environment, `chpasswd` PAM handling can fail.
- Any change in shared stack affects this service immediately (tight coupling by include).

### Study notes
- Treat this file as wiring only; real behavior is in `common-password`.
- In debugging, inspect included stack first before suspecting service-level config.

---

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/14_chpasswd_password_encrypted/config/etc/pam.d/common-password`

### Purpose
Defines the shared PAM password stack used by services (including `chpasswd`) in this fixture.

### Important symbols/configuration
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module is `pam_unix.so` with `obscure` checks.
  - Control syntax jumps over next rule on success (`success=1`).
- `password requisite pam_deny.so`
  - Immediate hard failure fallback if no prior success path bypasses it.
- `password required pam_permit.so`
  - Ensures stack can return success code when appropriate; used as stack priming.
- Comments note historical/optional `md5` and pam-auth-update management context.

### Dependencies
- PAM core + module binaries:
  - `pam_unix.so`
  - `pam_deny.so`
  - `pam_permit.so`
- Included by service PAM files such as `chpasswd`.

### Integration role
- Central policy block for password changes in this test setup.
- Implements a classic PAM primary/fallback/permit flow that `chpasswd` consumes through include.

### Risks
- `pam_permit.so` can be dangerous if stack control logic is mis-edited; it must remain in a safe control-flow context.
- Behavior is sensitive to PAM control flags; small ordering/flag changes can invert allow/deny outcomes.
- Fixture comments mention defaults/history that may differ from host PAM versions.

### Study notes
- To reason about outcomes, simulate PAM flow with control flags (`success=1`, `requisite`, `required`) in order.
- For encrypted-password test intent, focus on `pam_unix.so` behavior and options, then verify fallback paths are not accidentally triggered.

