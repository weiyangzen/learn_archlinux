# Research: sources/arch-packaging/packages/gnupg/dirmngr@.service

## Purpose
Templated service for supervised `dirmngr` bound to custom homedir instance.

## Important Symbols/Config
- Uses `%f` homedir parameter:
  - `ExecStart=/usr/bin/dirmngr --homedir %f --supervised`
  - reload via `gpgconf --homedir %f --reload dirmngr`
- Requires matching `dirmngr@%i.socket`.

## Dependencies
- Template socket instance and valid writable homedir path.

## Integration Role
Supports multi-homedir/user-specific gnupg daemon isolation via systemd instances.

## Risks
- Mis-specified `%f` path can fail startup or point to wrong key home.

## Study Notes
- Useful for sandbox/testing or multi-profile deployments.
