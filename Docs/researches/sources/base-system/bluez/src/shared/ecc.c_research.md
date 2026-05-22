# Research: sources/base-system/bluez/src/shared/ecc.c

## Purpose
Provides standalone P-256 ECC arithmetic and ECDH/keygen routines used by Bluetooth security flows.

## Important Symbols and Config
- Curve constants: `curve_p`, `curve_g`, `curve_n`, `curve_b` (NIST P-256 domain).
- Big integer helpers (`vli_*`) for add/sub/shift/mult/square/mod inverse.
- Point arithmetic: Jacobian/co-Z ladder (`ecc_point_double_jacobian`, `xycz_add[_c]`, `ecc_point_mult`).
- Public entry points: `ecc_make_public_key`, `ecc_make_key`, `ecc_valid_public_key`, `ecdh_shared_secret`.
- Randomness from `/dev/urandom` with `/dev/random` fallback and `MAX_TRIES` for keygen loop.

## Dependencies
- Local header `ecc.h`, libc/syscalls for entropy source.
- No OpenSSL dependency; pure software arithmetic implementation.

## Integration Role
Cryptographic primitive backend for LE Secure Connections style ECDH/key validation where BlueZ prefers embedded implementation.

## Risks
- Complex arithmetic code is security-sensitive; maintenance errors can create subtle vulnerabilities.
- Entropy read failure causes hard failure paths; no alternate RNG injection API.
- Constant-time behavior is partial (e.g., explicit constant-time compare exists, but not every operation is masked).

## Study Notes
- Internal byte/native conversion treats external keys as little-endian byte arrays.
- Scalar multiplication uses Montgomery ladder pattern to reduce side-channel leakage relative to naive methods.
