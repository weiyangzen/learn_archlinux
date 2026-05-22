# Research: `sources/arch-packaging/pacman/doc/pacman-key.8.asciidoc`

## Purpose
Manual for `pacman-key`, the keyring management wrapper around GnuPG used for package/database signature trust.

## Important Symbols / Config
- Key operations: `--init`, `--populate`, `--add`, `--delete`, `--recv-keys`, `--refresh-keys`, `--verify`, `--lsign-key`
- Trust import/export: `--import`, `--import-trustdb`, `--export`, `--updatedb`
- Keyring location defaults to `{sysconfdir}/pacman.d/gnupg`
- Keyring bundle provisioning model: `foo.gpg`, optional `foo-trusted`, `foo-revoked`

## Dependencies
- Relies on GnuPG semantics and pacman config (`--config`, `--gpgdir`, `--keyserver`).

## Integration Role
Security control plane for establishing trust roots used by pacman signature verification.

## Risks
- Trust/revocation mistakes can either block updates or weaken verification.
- Keyserver dependence can fail in constrained/offline environments.

## Study Notes
- Document explicitly supports direct GnuPG usage for advanced workflows via `--homedir`.
