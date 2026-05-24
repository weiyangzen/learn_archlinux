# Research: sources/security/openssl/demos/keyexch/build.info

Source group: `group-026956-3654a858531c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/demos/keyexch/Makefile`

- **Purpose:** Local demo build/run harness for key exchange examples (`x25519`, `ecdh`) outside the main OpenSSL test framework.
- **Important symbols/config:**
  - `TESTS = x25519 ecdh`
  - `CFLAGS = -I../../include -g -Wall`
  - `LDFLAGS = -L../..`, `LDLIBS = -lcrypto`
  - `test` target runs binaries with `LD_LIBRARY_PATH=../..`.
- **Dependencies:** Requires a built `libcrypto` in `../..` and headers in `../../include`.
- **Integration role:** Developer/demo entrypoint for manual compile + smoke run of key exchange samples.
- **Risks:**
  - Runtime loader coupling to relative `LD_LIBRARY_PATH` is fragile outside this tree layout.
  - `-Wall` only; stricter warnings/sanitizers are not enabled.
- **Study notes:** Compare behavior with `build.info` (which currently only wires `x25519`) to understand which demos are included in OpenSSL’s unified build.

## `sources/security/openssl/demos/keyexch/build.info`

- **Purpose:** OpenSSL unified build metadata for this demo directory.
- **Important symbols/config:**
  - `PROGRAMS{noinst} = x25519`
  - `INCLUDE[x25519]=../../include`
  - `SOURCE[x25519]=x25519.c`
  - `DEPEND[x25519]=../../libcrypto`
- **Dependencies:** Tied to OpenSSL’s build system (`build.info` semantics), links against `libcrypto`.
- **Integration role:** Declares a non-installed demo binary; this is what OpenSSL’s build tooling consumes.
- **Risks:** `ecdh.c` is not listed, so Makefile and unified build are intentionally or accidentally out of sync.
- **Study notes:** Determine whether `ecdh` exclusion is deliberate (e.g., newer/experimental demo) or stale metadata.

## `sources/security/openssl/demos/keyexch/ecdh.c`

- **Purpose:** EVP/provider-style ECDH demo with two peers on curve `P-256`, including public-key extraction and shared-secret derivation.
- **Important symbols/config:**
  - `PEER_DATA` stores peer identity, curve name, keypair/public key, derived secret.
  - `create_peer()` generates EC keypair via `EVP_PKEY_CTX_new_from_name(..., "EC", ...)` and group param.
  - `get_peer_public_key()` exports `OSSL_PKEY_PARAM_PUB_KEY` and rebuilds a public `EVP_PKEY` via `EVP_PKEY_fromdata`.
  - `generate_secret()` performs `EVP_PKEY_derive_*`; comments show optional X9.63 KDF params.
- **Dependencies:** OpenSSL EVP APIs, provider keymgmt/exchange, core param names (`openssl/core_names.h`), error APIs.
- **Integration role:** Educational reference for EC(ECDH) key agreement in modern OpenSSL APIs.
- **Risks:**
  - Resource leak: `EVP_PKEY_CTX *derivectx` is not freed on success path in `generate_secret()`.
  - Secret lifecycle: `destroy_peer()` frees keys but not `peer->secret`; secrets are leaked and not zeroized.
  - Fixed `pubkeydata[256]` may constrain portability to larger/alternate encodings if curve choice changes.
- **Study notes:** Good example of param-driven key construction and peer-public-key handling; pair with `demos/kdf/hkdf.c` as suggested in comments for post-exchange key derivation.

## `sources/security/openssl/demos/keyexch/x25519.c`

- **Purpose:** X25519 key exchange demo covering both deterministic KAT flow and random-key flow.
- **Important symbols/config:**
  - `propq` allows provider/property selection for key ops.
  - KAT vectors: `peer1_privk_data`, `peer2_privk_data`, `expected_result`.
  - `keyexch_x25519_before()` generates/imports private key, exports 32-byte public key.
  - `keyexch_x25519_after()` imports remote pubkey and derives shared secret.
  - `keyexch_x25519()` orchestrates 2-peer handshake, constant-time comparisons via `CRYPTO_memcmp`.
- **Dependencies:** OpenSSL EVP raw key APIs (`EVP_PKEY_new_raw_*_ex`), quick keygen (`EVP_PKEY_Q_keygen`), derive APIs, secure free (`OPENSSL_clear_free`).
- **Integration role:** Canonical modern demo for Curve25519 ECDH-like exchange, including validation against known-answer vector.
- **Risks:**
  - Early `return 0` error paths in `keyexch_x25519()` can bypass cleanup for already-allocated peer state (leak risk in failure scenarios).
  - `use_kat` parameter in `keyexch_x25519_after()` is unused (minor code hygiene issue).
- **Study notes:** Strong example of secure secret handling (clear-on-free) and constant-time comparison practices; useful template for production-style X25519 EVP usage.

