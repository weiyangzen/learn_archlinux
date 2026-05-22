# Research: sources/base-system/bluez/tools/mesh-gatt/crypto.c

## Purpose
Provides concrete cryptographic implementation for mesh-gatt, built on Linux `AF_ALG` sockets for AES-ECB, AES-CMAC, and mesh-specific CCM/KDF flows.

## Important Symbols / Config
- Kernel crypto setup helpers: `aes_ecb_setup`, `aes_cmac_setup`, `alg_new`, `alg_encrypt`.
- Mesh CCM encrypt/decrypt: `mesh_crypto_aes_ccm_encrypt/decrypt`.
- KDFs: `mesh_crypto_k1/k2/k3/k4`, `mesh_crypto_s1`, `mesh_crypto_nkik/nkbk`.
- Provisioning derivations: session key, nonce, device key, confirmation key/salt.
- Packet privacy/auth: `mesh_crypto_packet_encode/decode`.

## Dependencies
- Linux `PF_ALG`/`if_alg.h`, shared endian helpers, and mesh protocol constants.

## Integration Role
Security-critical provider consumed directly by provisioning and transport code.

## Risks
- Platform dependence on kernel crypto APIs and `/dev/urandom` availability.
- Some fixed-size assumptions and manual block logic increase audit burden.

## Study Notes
When validating interoperability, compare nonce construction and MIC sizes against the exact path in `net.c`/`prov.c`.
