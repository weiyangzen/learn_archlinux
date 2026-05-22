# Research: sources/arch-packaging/packages/util-linux/su.pam

## Purpose
PAM policy for `su` and `su-l` services.

## Important Symbols / Config
- `pam_rootok.so` shortcut for root invocations.
- Optional commented `pam_wheel.so` lines document two admin-hardening modes:
  - trust wheel members
  - require wheel membership
- Required `pam_unix.so` for `auth`, `account`, `session`.
- `password include system-auth` delegates password handling to shared auth policy.

## Dependencies
- Uses PAM modules `pam_rootok`, `pam_unix`, optional `pam_wheel`.
- Depends on `/etc/pam.d/system-auth` include.
- Installed by `PKGBUILD` to `/etc/pam.d/su` and `/etc/pam.d/su-l`.

## Integration Role
Defines baseline privilege-escalation authentication behavior while exposing documented wheel-group policy hooks.

## Risks
- Uncommenting wheel lines changes access control significantly and must match admin intent.
- PAM edits can impact operational break-glass paths.

## Study Notes
- Balance between secure default and operator flexibility is explicit in comments rather than dynamic logic.
