# Research: sources/arch-packaging/packages/util-linux/common.pam

## Purpose
Shared PAM policy template used for util-linux account-management commands (`chfn`, `chsh`).

## Important Symbols / Config
- `pam_rootok.so` as `auth sufficient` allows root bypass.
- `pam_unix.so` for `auth`, `account`, `session` as required controls.
- `password required pam_permit.so` permits password stage unconditionally.

## Dependencies
- Requires PAM modules: `pam_rootok`, `pam_unix`, `pam_permit`.
- Installed into `/etc/pam.d/chfn` and `/etc/pam.d/chsh` by `PKGBUILD`.

## Integration Role
Defines local auth/account/session behavior for identity-field modification commands shipped by util-linux.

## Risks
- `pam_permit.so` in password stack is permissive by design; policy assumptions must match tool behavior.
- PAM misconfiguration can lock out legitimate operations or weaken controls.

## Study Notes
- This file is reused rather than duplicated, simplifying maintenance across two PAM service entries.
