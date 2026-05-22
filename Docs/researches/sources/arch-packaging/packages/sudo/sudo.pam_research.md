# Research: sources/arch-packaging/packages/sudo/sudo.pam

## Purpose
PAM policy for sudo authentication/account/session handling via system-wide auth stack.

## Important symbols/config
- PAM header: `#%PAM-1.0`
- Three includes:
  - `auth include system-auth`
  - `account include system-auth`
  - `session include system-auth`

## Dependencies
- Depends on distro-provided `/etc/pam.d/system-auth` stack behavior.
- Installed by `PKGBUILD` and marked as backup-preserved config.

## Integration role
Delegates sudo PAM decisions to central system-auth policy for consistent auth behavior across services.

## Risks
- Changes in `system-auth` semantics directly impact sudo login/authorization/session behavior.
- Local admin modifications may diverge from expected defaults.

## Study notes
- No sudo-specific PAM modules are hardcoded; configuration is intentionally thin and policy-inheriting.
