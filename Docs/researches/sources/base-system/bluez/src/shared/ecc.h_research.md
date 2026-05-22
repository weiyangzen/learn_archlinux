# Research: sources/base-system/bluez/src/shared/ecc.h

## Purpose
Defines public API for ECC key generation, public key validation, and ECDH shared secret derivation on 256-bit keys.

## Important Symbols and Config
- `ecc_make_public_key(private[32], public[64])`
- `ecc_make_key(public[64], private[32])`
- `ecc_valid_public_key(public[64])`
- `ecdh_shared_secret(public[64], private[32], secret[32])`
- Documentation comments clarify LSB-first key representation expectations.

## Dependencies
- Standard bool/uint types.
- Implemented by `ecc.c`.

## Integration Role
Simple cryptographic contract consumed by higher Bluetooth pairing/security modules.

## Risks
- API leaves key storage/lifecycle hygiene to caller; no secure-memory erase helpers.

## Study Notes
- Header clearly states endian convention, critical when interoperating with external crypto libraries.
