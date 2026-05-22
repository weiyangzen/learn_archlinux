# Research: sources/arch-packaging/packages/gnupg/0008-gpg-default-El-Gamal-to-3072-bit-keys.patch

## Purpose
Increase fallback ElGamal key size default from 2048 to 3072 bits when invalid size requested.

## Important Symbols/Config
- One-line change in `g10/keygen.c:gen_elg` (`nbits = 3072`).

## Dependencies
- Key generation size validation path.

## Integration Role
Strengthens legacy algorithm defaults to higher security margin.

## Risks
- Larger keys increase computational cost and key material size.

## Study Notes
- Security posture patch despite upstream warning that ElGamal itself may be undesirable.
