# Research: sources/arch-packaging/packages/gnupg/0017-gpg-Emit-LibrePGP-material-only-in-compliance-gnupg.patch

## Purpose
Restrict LibrePGP-specific output (OCB/AEAD features, v5 signaling, v5/448 key creation) to `--compliance=gnupg` mode.

## Important Symbols/Config
- `g10/encrypt.c:use_aead` returns no OCB unless `CO_GNUPG` (or force path).
- `g10/keygen.c`:
  - only advertise AEAD prefs/feature/v5 feature in `CO_GNUPG`
  - reject explicit `v5` or 448 curves outside `CO_GNUPG`.

## Dependencies
- Compliance mode checks across encrypt/keygen flows.

## Integration Role
Improves interoperability by avoiding emission of LibrePGP-only material in openpgp/rfc modes.

## Risks
- Users relying on v5/OCB in non-gnupg modes encounter hard errors/behavior changes.

## Study Notes
- Explicit policy guardrail after introducing separate compliance modes.
