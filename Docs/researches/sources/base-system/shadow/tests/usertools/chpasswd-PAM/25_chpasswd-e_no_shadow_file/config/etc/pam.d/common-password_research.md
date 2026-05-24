# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/25_chpasswd-e_no_shadow_file/config/etc/pam.d/common-password

Source group: `group-007644-df6d235a433d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/25_chpasswd-e_no_shadow_file/config/etc/pam.d/chpasswd`

### Purpose
Service-specific PAM entrypoint for Shadow’s `chpasswd` test fixture. It delegates all password-change policy to shared config.

### Important Symbols / Configuration
- `@include common-password`
  - Pulls in the `common-password` stack instead of defining modules inline.

### Dependencies
- Hard dependency on sibling PAM file: `config/etc/pam.d/common-password`.
- Runtime dependency on PAM include semantics being enabled in the test environment.

### Integration Role
- Minimal wrapper that makes `chpasswd` use the same password module chain as other services in this fixture.
- In this test (`25_chpasswd-e_no_shadow_file`), behavior is effectively determined by `common-password` and filesystem conditions (notably missing shadow file), not by local logic in this file.

### Risks
- If include resolution fails or path/layout differs, `chpasswd` PAM stack may fail to load.
- No local fallback modules here; all resilience depends on included file.

### Study Notes
- This file is intentionally sparse: useful to confirm that test signal comes from shared stack + environment, not service-specific overrides.


## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/25_chpasswd-e_no_shadow_file/config/etc/pam.d/common-password`

### Purpose
Defines the shared PAM password stack used by `chpasswd` in this test fixture; modeled after Debian/Ubuntu-style `common-password`.

### Important Symbols / Configuration
- `password [success=1 default=ignore] pam_unix.so obscure md5`
  - Primary password backend.
  - Control flag jumps over next rule on success (`success=1`).
  - `obscure` enables quality/complexity checks in `pam_unix`.
  - `md5` requests MD5 hashing (legacy).
- `password requisite pam_deny.so`
  - Immediate failure path if no prior module succeeds.
- `password required pam_permit.so`
  - Ensures a positive stack state if control flow reaches here; part of canonical pam-auth-update template.
- Comments indicate intended management by `pam-auth-update`.

### Dependencies
- PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Underlying account/password databases used by `pam_unix` (relevant to this test’s “no shadow file” condition).
- PAM control-flag semantics (`success=1`, `requisite`, `required`).

### Integration Role
- Central behavior source for all services including it (here: `chpasswd`).
- For encrypted password updates (`chpasswd -e` scenario), `pam_unix` interaction with missing shadow data is likely the key exercised behavior.

### Risks
- `md5` is cryptographically weak and deprecated for real systems (acceptable in legacy-oriented tests but risky if reused elsewhere).
- `obscure` policy can introduce non-obvious test failures if input passwords violate checks.
- Control-flow syntax is compact; small edits can change accept/deny behavior materially.

### Study Notes
- To reason about expected outcomes, trace PAM flow in order with control flags.
- In this fixture, prioritize understanding how `pam_unix` behaves when shadow file state is invalid/missing, since surrounding modules are mostly guard rails.

