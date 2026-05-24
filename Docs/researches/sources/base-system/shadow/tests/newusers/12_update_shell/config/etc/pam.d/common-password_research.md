# Research: sources/base-system/shadow/tests/newusers/12_update_shell/config/etc/pam.d/common-password

Source group: `group-006644-8427e8959378`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/12_update_shell/config/etc/pam.d/common-password`

### Purpose
Shared PAM password stack used by services that change passwords. In this test fixture, it defines how `newusers`/`chpasswd` password updates are authenticated and finalized.

### Important Symbols / Configuration
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module.
  - Control flag jumps over next rule on success (`success=1`), otherwise ignore and continue.
  - `obscure` enables stricter password-quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard fail fallback if prior modules did not produce success.
- `password required pam_permit.so`
  - Ensures a positive stack state exists to avoid “no success code set” style failures in this control-flow pattern.
- Comments indicate this layout matches `pam-auth-update` managed “Primary/Additional” block style.

### Dependencies
- PAM framework (`libpam`) and module loader.
- `pam_unix.so`, `pam_deny.so`, `pam_permit.so` modules available in system PAM module path.
- Service files (like `pam.d/newusers`) that include this common stack.

### Integration Role
Acts as a reusable policy fragment; service-specific PAM files include it rather than duplicating password module chains. Here it governs behavior of Shadow test scenarios around password/shell update workflows.

### Risks
- `obscure` policy can reject test passwords unexpectedly if fixtures use weak values.
- Missing PAM modules in test environment will cause service failure.
- Control-flow (`success=1`) is subtle; edits can easily invert accept/deny behavior.
- Fixture may diverge from distro defaults if host PAM policy evolves.

### Study Notes
- Validate expected control-flow by tracing return codes through the three rules.
- Compare with target distro’s real `common-password` when reproducing failures.
- If tests fail intermittently, check password complexity and module presence first.

---

## FILE: `sources/base-system/shadow/tests/newusers/12_update_shell/config/etc/pam.d/newusers`

### Purpose
Service-specific PAM config for Shadow’s `chpasswd`/`newusers` password update path in this test case.

### Important Symbols / Configuration
- `@include common-password`
  - Delegates all password handling to the shared stack in `common-password`.

### Dependencies
- Relative include resolution in PAM (`common-password` file must exist in same PAM config tree).
- Behavior fully depends on modules/rules defined in included file.

### Integration Role
Thin entrypoint that binds the `newusers` service name to shared password policy. Keeps test fixture modular and aligned with Debian/Ubuntu-style PAM composition.

### Risks
- Any change in `common-password` immediately affects `newusers` behavior.
- If include resolution differs across environments, service may fail to load PAM config.

### Study Notes
- Treat this file as a wiring layer, not policy logic.
- Debug `newusers` PAM issues primarily in included `common-password`, then confirm include path correctness.

