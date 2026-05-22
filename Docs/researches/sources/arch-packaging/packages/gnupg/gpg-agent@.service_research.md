# Research: sources/arch-packaging/packages/gnupg/gpg-agent@.service

## Purpose
Templated supervised gpg-agent service for custom homedir instance.

## Important Symbols/Config
- `ExecStart=/usr/bin/gpg-agent --homedir %f --supervised`
- `ExecReload=/usr/bin/gpgconf --homedir %f --reload gpg-agent`
- `Requires=gpg-agent@%i.socket`

## Dependencies
- `@` socket instance and valid `%f` path.

## Integration Role
Allows parallel isolated agent instances keyed by homedir.

## Risks
- Homedir confusion can leak operations to unintended key store.

## Study Notes
- Mirrors dirmngr/keyboxd template pattern for consistency.
