# Research: sources/arch-packaging/packages/util-linux/login.pam

## Purpose
PAM service policy for util-linux `login` command path.

## Important Symbols / Config
- Early gate: `pam_nologin.so` (`auth requisite`) denies non-root logins during maintenance lockouts.
- Delegation pattern: includes `system-local-login` for `auth`, `account`, `session`, `password`.

## Dependencies
- Depends on central PAM stack definition `/etc/pam.d/system-local-login`.
- Installed as `/etc/pam.d/login` from `PKGBUILD`.

## Integration Role
Provides thin service-specific wrapper while centralizing most policy in shared system PAM profile.

## Risks
- Changes to `system-local-login` globally affect login behavior here.
- Incorrect include target would break interactive logins.

## Study Notes
- Design favors consistency with distro-wide local login policy instead of embedding module sequence here.
