# Research: sources/base-system/bluez/src/shared/crypto.h

## Purpose
Declares BlueZ crypto utility API covering random bytes, SMP cryptographic functions, ATT signing verification, GATT hash, and CSIP SIRK/RSI helpers.

## Important Symbols and Config
- Opaque context: `struct bt_crypto`.
- Lifecycle: `bt_crypto_new/ref/unref`.
- Core methods: `bt_crypto_e/ah/c1/s1/f4/f5/f6/g2/h6`.
- ATT and GATT helpers: `bt_crypto_sign_att`, `bt_crypto_verify_att_sign`, `bt_crypto_gatt_hash`.
- CSIP-related methods: `bt_crypto_sef`, `bt_crypto_sih`, `bt_crypto_sirk`, `bt_crypto_rsi`.

## Dependencies
- Requires `stdint.h`, `stdbool.h`, `sys/uio.h`.
- Backed by `crypto.c` AF_ALG implementation.

## Integration Role
Shared contract consumed by multiple subsystems (pairing/security, GATT caching, coordinated set identity features).

## Risks
- Header exposes many low-level mutable-array APIs; callers must honor strict buffer sizes and endian expectations.

## Study Notes
- API is intentionally procedural and spec-oriented rather than generic cryptography abstraction.
