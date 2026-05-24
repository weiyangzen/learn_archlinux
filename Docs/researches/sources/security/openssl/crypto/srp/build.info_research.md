# Research: sources/security/openssl/crypto/srp/build.info

Source group: `group-026929-5460a944f3f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/srp/build.info`
- **Purpose**: Build metadata wiring SRP sources into `libcrypto`.
- **Important symbols/config**:
  - `LIBS=../../libcrypto`
  - `SOURCE[../../libcrypto]=srp_lib.c srp_vfy.c`
- **Dependencies**: OpenSSL unified build system (`build.info` conventions).
- **Integration role**: Ensures SRP core math (`srp_lib.c`) and verifier/database utilities (`srp_vfy.c`) are compiled into `libcrypto`.
- **Risks**:
  - SRP files are compiled only when source-level guards allow it (`OPENSSL_NO_SRP` in C files), so build inclusion does not guarantee runtime availability.
- **Study notes**:
  - This file is minimal and declarative; behavior is fully in the two listed C files.

## `sources/security/openssl/crypto/srp/srp_lib.c`
- **Purpose**: Implements core SRP arithmetic and parameter helpers (all APIs marked deprecated).
- **Important symbols/config**:
  - Compile guard: `#ifndef OPENSSL_NO_SRP`.
  - Deprecation marker: `#define OPENSSL_SUPPRESS_DEPRECATED`.
  - Hash primitive is SHA-1 via provider fetch (`EVP_MD_fetch(..., "SHA1", propq)`).
  - Core functions:
    - `SRP_Calc_u_ex`, `SRP_Calc_u`
    - `SRP_Calc_B_ex`, `SRP_Calc_B`
    - `SRP_Calc_x_ex`, `SRP_Calc_x`
    - `SRP_Calc_A`
    - `SRP_Calc_server_key`
    - `SRP_Calc_client_key_ex`, `SRP_Calc_client_key`
    - `SRP_Verify_A_mod_N`, `SRP_Verify_B_mod_N`
    - `SRP_check_known_gN_param`, `SRP_get_default_gN`
  - Static known RFC5054 groups in `knowngN[]` (1024..8192 ids).
- **Dependencies**:
  - Big number ops (`BN_*`, `BN_CTX_*`), provider-based digest API (`EVP_*`), constants from `crypto/bn_srp.h`.
- **Integration role**:
  - Provides low-level SRP math used by verifier-generation and SRP user database logic in `srp_vfy.c`.
  - Supports provider/libctx plumbing through `_ex` variants.
- **Risks**:
  - Cryptographic aging: SHA-1 is hardcoded for SRP formulas (protocol-defined, but legacy).
  - Deprecated API surface suggests long-term removal risk.
  - Input validation is partial; caller must ensure safe SRP parameter selection and protocol checks.
  - Side-channel hardening is selective (`BN_FLG_CONSTTIME` on some paths, not universal).
- **Study notes**:
  - Distinguish `_ex` functions (libctx/propq-aware) from legacy wrappers.
  - `srp_Calc_xy()` enforces padded hashing against modulus byte length; central to RFC5054 compatibility.

## `sources/security/openssl/crypto/srp/srp_vfy.c`
- **Purpose**: Manages SRP verifier encoding/decoding, user records, verifier-file loading, and verifier creation.
- **Important symbols/config**:
  - Compile guard + deprecation suppression identical to `srp_lib.c`.
  - Constants: `SRP_RANDOM_SALT_LEN=20`, `MAX_LEN=2500`.
  - SRP-specific base64 helpers:
    - `t_fromb64()` and `t_tob64()` use `EVP_ENCODE_CTX_USE_SRP_ALPHABET`, no `=` padding, front-padding semantics.
  - User/object lifecycle:
    - `SRP_user_pwd_new/free`, setters (`set_gN`, `set1_ids`, `set0_sv`), dup helper.
    - `SRP_VBASE_new/free/init/add0_user/get1_by_user`.
  - Verifier generation:
    - `SRP_create_verifier_ex` / `SRP_create_verifier`
    - `SRP_create_verifier_BN_ex` / `SRP_create_verifier_BN`
- **Dependencies**:
  - EVP encode/decode and digest, RAND, TXT_DB parser, BIO file IO, ERR, BIGNUM, SRP math from `srp_lib.c`.
- **Integration role**:
  - Bridges storage format (SRP verifier files and SRP-base64) with in-memory SRP credentials.
  - Supplies server-side user lookup path and optional seeded fake-user behavior for unknown usernames.
- **Risks**:
  - Legacy/deprecated SRP API footprint.
  - Uses SHA-1 in unknown-user seeded path and verifier derivation flow (protocol legacy).
  - `MAX_LEN`-bounded decode buffers require trusted input sizing; malformed large fields fail.
  - Unknown-user fallback (`seed_key`) changes behavior/security properties and must be intentionally configured.
- **Study notes**:
  - File format parser accepts two record types: `I` (group params) and `V` (user verifier entries).
  - `get1_by_user` returns owned copies; deprecated `get_by_user` returns internal pointer (ownership hazard if misused).


