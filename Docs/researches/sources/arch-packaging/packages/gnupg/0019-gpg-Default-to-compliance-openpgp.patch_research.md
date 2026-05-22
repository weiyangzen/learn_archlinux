# Research: sources/arch-packaging/packages/gnupg/0019-gpg-Default-to-compliance-openpgp.patch

## Purpose
Change default compliance mode from `gnupg` to `openpgp` to avoid emitting LibrePGP material unless explicitly requested.

## Important Symbols/Config
- `g10/gpg.c:main` now calls `set_compliance_option(oOpenPGP)`.
- `tests/openpgp/encrypt.scm` adds explicit `--compliance=gnupg` for OCB-related test path.
- Docs in `doc/gpg.texi` updated so `--openpgp` described as default.

## Dependencies
- Prior compliance split (`0016`) and LibrePGP gating (`0017`).

## Integration Role
Policy pivot: interoperability-first defaults with opt-in LibrePGP behavior.

## Risks
- Behavior change for existing users expecting prior `gnupg` default output characteristics.

## Study Notes
- Strategic default shift with ecosystem compatibility motivation.
