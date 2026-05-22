# Research: sources/base-system/bluez/mesh/crypto.c

## Purpose
Implements mesh cryptography: key derivation, nonce construction, network obfuscation, packet encryption/decryption, and CRC/FCS checks.

## Important symbols/config
- Core wrappers: `aes_ecb_one`, `aes_cmac_one`, `mesh_crypto_aes_ccm_encrypt/decrypt`.
- KDF family: `mesh_crypto_k1/k2/k3/k4`, `mesh_crypto_s1`, `nkik/nkbk/nkpk`.
- Nonce builders: network/application/device/proxy nonces.
- Packet pipeline:
- Build/parse headers (`mesh_crypto_packet_build/parse`).
- Encrypt payload (`mesh_crypto_payload_encrypt/decrypt`).
- Encrypt network PDU + obfuscate (`packet_encode`), reverse in `packet_decode`.
- Integrity: `mesh_crypto_compute_fcs`, `mesh_crypto_check_fcs`.
- Platform self-test: `mesh_crypto_check_avail` validates expected AES-CCM output.

## Dependencies
- ELL cipher/checksum/AEAD APIs; constants from `mesh-defs.h` and transport header fields from net stack headers.

## Integration role
Security-critical implementation underpinning provisioning and all on-air mesh traffic protection.

## Risks
- Any mismatch in header bitfields/nonce composition causes decrypt/auth failures.
- Reliance on kernel/ELL AEAD implementation quality; known legacy kernel caveats handled only by startup check.

## Study notes
Trace `packet_encode` and `packet_decode` side-by-side to understand privacy transform and MIC verification order.
