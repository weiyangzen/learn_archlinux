# Research: sources/base-system/bluez/mesh/crypto.h

## Purpose
Declares cryptographic primitives used across provisioning, network transport, key derivation, and packet encode/decode.

## Important symbols/config
- AES-CCM/CMAC APIs and KDFs: `k1/k2/k3/k4/s1`, identity/beacon/private/device helpers.
- Transport helpers: packet build/parse/encode/decode, payload encrypt/decrypt, FCS compute/check.
- Availability probe: `mesh_crypto_check_avail`.

## Dependencies
- Implemented with ELL crypto APIs and mesh constant layout.

## Integration role
Single crypto interface layer consumed by agent/provision/net/model logic.

## Risks
- API misuse (wrong nonce/aad/phase/key type) can break interoperability or security.

## Study notes
For behavior details, inspect `crypto.c` nonce composition and MIC verification paths.
