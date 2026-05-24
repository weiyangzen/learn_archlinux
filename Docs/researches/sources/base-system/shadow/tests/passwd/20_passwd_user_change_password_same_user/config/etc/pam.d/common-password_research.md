# Research: sources/base-system/shadow/tests/passwd/20_passwd_user_change_password_same_user/config/etc/pam.d/common-password

Source group: `group-006897-4622475abe33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/passwd/20_passwd_user_change_password_same_user/config/etc/pam.d/common-password`

### Purpose
Defines the shared PAM password-change stack (`common-password`) used by service-specific PAM files. In this test fixture, it controls how `passwd` handles a same-user password change path.

### Important symbols / configuration
- `password [success=1 default=ignore] pam_unix.so obscure sha512`
  - Primary password module.
  - `sha512`: use salted SHA-512 hashing.
  - `obscure`: enable password quality/complexity checks in `pam_unix`.
  - Control flags:
    - `success=1`: on success, skip next rule.
    - `default=ignore`: non-success paths are ignored for dispatch purposes.
- `password requisite pam_deny.so`
  - Hard fail fallback when no prior module produced success.
- `password required pam_permit.so`
  - Ensures stack can still return a positive status if dispatch jumps bypass explicit success-setting paths.

### Dependencies
- PAM framework and `password` stack semantics.
- `pam_unix.so`, `pam_deny.so`, `pam_permit.so` modules.
- Upstream management tool expectation: `pam-auth-update` owns/maintains this block.

### Integration role
Acts as an include target for service PAM configs (e.g., `passwd` service config). For the shadow test scenario, this file is the core policy layer deciding whether a user can change their own password and which module outcome drives final result.

### Risks / edge cases
- Dispatch logic is subtle: mis-editing `[success=1 default=ignore]` can invert behavior.
- `pam_permit.so` is safe here only in intended control-flow context; misplaced ordering could weaken enforcement.
- Uses `sha512`; modern distributions may default to stronger/updated schemes (e.g., yescrypt), so behavior may differ from current host defaults.
- `obscure` checks are limited compared to dedicated quality modules (`pam_pwquality`), if those are absent.

### Study notes
- Read this as a PAM control-flow example, not just a module list.
- To reason about outcomes, trace three paths:
  1. `pam_unix` success -> skip deny -> permit -> overall success.
  2. `pam_unix` ignore/default -> hit `pam_deny` -> fail.
  3. Any future additional modules inserted by `pam-auth-update` can alter jump/fail behavior; ordering is critical.

