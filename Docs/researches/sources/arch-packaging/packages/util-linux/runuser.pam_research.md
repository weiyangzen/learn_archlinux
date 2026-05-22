# Research: sources/arch-packaging/packages/util-linux/runuser.pam

## Purpose
PAM policy for `runuser`/`runuser-l` service entries.

## Important Symbols / Config
- `auth sufficient pam_rootok.so` permits root-authenticated fast path.
- `session include system-login` delegates session setup to shared login stack.

## Dependencies
- Depends on `pam_rootok.so` and `/etc/pam.d/system-login`.
- Installed twice by `PKGBUILD`: `/etc/pam.d/runuser` and `/etc/pam.d/runuser-l`.

## Integration Role
Implements minimal auth/session policy for privileged user-switch operations.

## Risks
- Minimal module set relies heavily on caller context; policy changes should be validated against expected `runuser` semantics.

## Study Notes
- This is intentionally compact compared with `su.pam`, emphasizing root-mediated usage pattern.
