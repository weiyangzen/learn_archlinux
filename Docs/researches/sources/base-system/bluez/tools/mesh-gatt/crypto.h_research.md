# Research: sources/base-system/bluez/tools/mesh-gatt/crypto.h

## Purpose
Declares Bluetooth Mesh cryptographic primitives: CCM, CMAC, key derivation (`k1`/`k2`/`k3`/`k4`), nonce generation, packet encode/decode, and identity/beacon helpers.

## Important Symbols / Config
- High-traffic APIs: `mesh_crypto_packet_encode/decode`, `mesh_crypto_application_encrypt/decrypt`, `mesh_crypto_network_encrypt/decrypt`.
- Provisioning derivations: `mesh_crypto_session_key`, `mesh_crypto_device_key`, `mesh_crypto_prov_conf_key`, `mesh_crypto_prov_prov_salt`.

## Dependencies
- Implemented with Linux `AF_ALG` and `/dev/urandom` in `crypto.c`.

## Integration Role
Cryptographic backbone for provisioning, transport security, beacon validation, and key derivation.

## Risks
- Heavy reliance on platform crypto interfaces; portability and runtime availability are critical.

## Study Notes
Read alongside `net.c` and `prov.c` to map each nonce/key derivation to protocol layer transitions.
