# Research: sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/config/etc/pam.d/common-password

Source group: `group-005406-234f98b5f684`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/newusers/10_newusers_time_0/config/etc/pam.d/common-password`

### Purpose
Defines the shared PAM password-change stack (`/etc/pam.d/common-password`) used by service-specific PAM configs. In this fixture, it models baseline Unix password update behavior for the `newusers` failure test scenario.

### Important symbols / configuration
- `password [success=1 default=ignore] pam_unix.so obscure sha512`
  - Primary password module.
  - Control flags: on success, skip next rule (`success=1`); otherwise ignore and continue.
  - Options:
    - `obscure`: enables stronger password quality checks in `pam_unix`.
    - `sha512`: hash algorithm selection for stored passwords.
- `password requisite pam_deny.so`
  - Hard fail fallback when prior modules did not produce a usable success path.
- `password required pam_permit.so`
  - Ensures a positive return code exists in stacks with jump-based control flow; avoids “no success code set” style failure.

### Dependencies
- PAM framework and service-level includes of `common-password`.
- PAM modules:
  - `pam_unix.so`
  - `pam_deny.so`
  - `pam_permit.so`
- Operationally tied to Debian/Ubuntu-style `pam-auth-update` management conventions (noted in comments).

### Integration role
This file is an include target from other PAM service files, so it centralizes password-change policy. In the test fixture hierarchy (`.../newusers/.../config/etc/pam.d/...`), it provides controlled auth-stack behavior for reproducing/validating `newusers` failure conditions involving password handling and time-related setup.

### Risks / edge cases
- `success=1` control-flow is easy to misread; changing rule order can silently alter behavior.
- `pam_permit.so` is intentionally permissive and safe only in this structured stack pattern; misuse elsewhere can weaken policy.
- `sha512` here governs hashing in this PAM path, but effective behavior can still depend on broader system auth config and module availability.
- Fixture may diverge from modern distro defaults if upstream PAM policies evolve.

### Study notes
- For analysis, trace how service PAM files include `common-password` to see where this stack is exercised.
- Validate understanding with PAM control-flag semantics (`required`, `requisite`, bracketed jump syntax).
- Compare this fixture file against non-test system defaults when diagnosing test-only vs real-system behavior.

