# Research: sources/arch-packaging/packages/systemd/systemd-user.pam

## Purpose
PAM policy for `systemd --user` service manager sessions.

## Important symbols/config
- Includes `system-login` for account and `system-auth` for session stack.
- Uses `pam_loginuid`, `pam_keyinit force revoke`, `pam_umask`, `pam_systemd`, and mandatory `pam_env`.

## Dependencies
- Depends on system PAM stack files and listed PAM modules being present.

## Integration role
- Overrides upstream/system default by being installed to `/usr/lib/pam.d/systemd-user` in `PKGBUILD`.

## Risks
- PAM misconfiguration can break user-manager session initialization or environment handling.

## Study notes
- Explicit inclusion-based composition keeps Arch behavior aligned with system-wide PAM policy.
