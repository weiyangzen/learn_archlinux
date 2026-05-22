# Research: sources/arch-packaging/packages/util-linux/remote.pam

## Purpose
PAM policy for remote login style access paths tied to util-linux tooling.

## Important Symbols / Config
- `pam_securetty.so` required for secure TTY enforcement.
- `pam_nologin.so` requisite maintenance lockout check.
- Includes `system-remote-login` for `auth`, `account`, `session`, `password` handling.

## Dependencies
- Depends on `/etc/pam.d/system-remote-login` shared stack.
- Installed as `/etc/pam.d/remote` by `PKGBUILD`.

## Integration Role
Bridges util-linux remote service entrypoint to distro-standard remote auth policy.

## Risks
- Remote policy is security-sensitive; include target drift can alter attack surface.
- Misordered/removed securetty or nologin checks could permit unintended access.

## Study Notes
- Compared with `login.pam`, this profile adds securetty enforcement before shared stack include.
