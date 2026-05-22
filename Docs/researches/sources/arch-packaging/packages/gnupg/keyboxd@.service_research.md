# Research: sources/arch-packaging/packages/gnupg/keyboxd@.service

## Purpose
Templated supervised keyboxd service bound to explicit gnupg homedir.

## Important Symbols/Config
- `ExecStart=/usr/lib/gnupg/keyboxd --homedir %f --supervised`
- `ExecReload=/usr/bin/gpgconf --homedir %f --reload keyboxd`
- `Requires=keyboxd@%i.socket`

## Dependencies
- Template socket and writable homedir path.

## Integration Role
Supports parallel keyboxd instances for segmented key stores.

## Risks
- Homedir parameter mistakes can point database operations at wrong profile.

## Study Notes
- Fully aligned with templated service design used by dirmngr/gpg-agent.
