# Research: sources/base-system/bluez/src/shared/crypto.c

## Purpose
Implements Bluetooth security cryptographic primitives (AES-based SMP/CSIP functions, ATT signature, GATT hash) via Linux AF_ALG plus `/dev/urandom` entropy.

## Important Symbols and Config
- Singleton context: `struct bt_crypto` with `ecb_aes`, `cmac_aes`, `urandom` fds.
- Low-level helpers: `alg_new`, `alg_encrypt`, `swap_buf`, `aes_cmac[_be]`, `u128_xor`.
- Bluetooth primitives: `bt_crypto_e`, `ah`, `c1`, `s1`, `f4/f5/f6/g2/h6`.
- ATT auth: `bt_crypto_sign_att`, `bt_crypto_verify_att_sign`.
- CSIP helpers: `bt_crypto_sef`, `sih`, `rsi`, `sirk`.
- Limits: `CMAC_MSG_MAX` (80 bytes for local CMAC helper path).

## Dependencies
- Linux AF_ALG socket interface (`if_alg`), standard socket syscalls, BlueZ utility endian helpers.
- Used by CSIP/GATT/SMP-related components.

## Integration Role
Central crypto service abstraction for Bluetooth stack logic that needs spec-defined key derivation, signatures, and identity-related hashing.

## Risks
- Hard dependence on kernel crypto interface availability; setup fails if AF_ALG/algorithms unavailable.
- Some helper paths use fixed message size limits (not general-purpose CMAC wrapper).
- Uses process-wide singleton; lifecycle/shared access assumptions must stay consistent.

## Study Notes
- Byte-order conversions are frequent and spec-driven; most APIs consume LE-formatted arrays and internally convert for AES/CMAC operations.
- CSIP SIRK derivation/encryption logic is fully embedded here, not only in CSIP module.
