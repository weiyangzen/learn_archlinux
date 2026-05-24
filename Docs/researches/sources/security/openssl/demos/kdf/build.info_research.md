# Research: sources/security/openssl/demos/kdf/build.info

Source group: `group-026955-fc113edb44f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/demos/kdf/Makefile`
- **Purpose:** Local/demo build and test driver for four KDF sample binaries: `hkdf`, `pbkdf2`, `scrypt`, `argon2`.
- **Important symbols/config:** `TESTS` list controls targets; `CFLAGS=-I../../include -g -Wall`; `LDFLAGS=-L../..`; `LDLIBS=-lcrypto`; `test` target runs each binary with `LD_LIBRARY_PATH=../..`.
- **Dependencies:** C compiler toolchain plus OpenSSL `libcrypto` from the source tree.
- **Integration role:** Standalone developer workflow outside OpenSSL’s main build system; mirrors what `build.info` declares for integrated builds.
- **Risks:** Runtime linker failures if `LD_LIBRARY_PATH` is not set for shared builds; no per-target compile customization; assumes uniform single-object source layout.
- **Study notes:** Good minimal pattern for demo binaries linked against in-tree libraries.

## `sources/security/openssl/demos/kdf/argon2.c`
- **Purpose:** Demonstrates `EVP_KDF` usage for Argon2id with RFC 9106-style test vector verification.
- **Important symbols/config:**  
  - Inputs: `password`, `salt`, optional `secret`, optional `ad`.  
  - Cost params: `memory_cost`, `iteration_cost`, `parallel_cost`.  
  - KDF fetch: `EVP_KDF_fetch(..., "argon2id", ...)`.  
  - Params: `OSSL_KDF_PARAM_PASSWORD`, `SALT`, `ARGON2_AD`, `SECRET`, `ITER`, `THREADS`, `ARGON2_LANES`, `ARGON2_MEMCOST`.
  - Thread handling via `OSSL_set_max_threads`/`OSSL_get_max_threads`.
- **Dependencies:** OpenSSL core KDF APIs (`kdf.h`, `params.h`, `core_names.h`), thread API (`thread.h`), `libcrypto`.
- **Integration role:** Validates Argon2 provider implementation and shows how app code should pass full Argon2 parameter set.
- **Risks:** Hardcoded secrets/password/salt are demo-only anti-patterns; thread fallback may change effective runtime behavior; fixed expected vector binds this to specific params/output length.
- **Study notes:** Clear template for provider-based KDF flow: create `OSSL_LIB_CTX` -> fetch algorithm -> build `OSSL_PARAM[]` -> derive -> constant-time compare.

## `sources/security/openssl/demos/kdf/build.info`
- **Purpose:** OpenSSL build-system metadata for compiling the same four KDF demos as non-installed programs.
- **Important symbols/config:** `PROGRAMS{noinst}` plus per-program `INCLUDE`, `SOURCE`, `DEPEND` entries pointing to `../../include` and `../../libcrypto`.
- **Dependencies:** OpenSSL’s `build.info` processing infrastructure.
- **Integration role:** Canonical integration into OpenSSL’s internal build, parallel to the ad hoc `Makefile`.
- **Risks:** Duplication with `Makefile` can drift (target list/options divergence).
- **Study notes:** Shows OpenSSL convention for tiny demo executables and explicit library dependency declaration.

## `sources/security/openssl/demos/kdf/hkdf.c`
- **Purpose:** HKDF demo (`RFC 5869` vector) using EVP KDF API and output verification.
- **Important symbols/config:**  
  - Fetch name `"HKDF"`.  
  - Digest `"SHA256"` via `OSSL_KDF_PARAM_DIGEST`.  
  - Inputs: `OSSL_KDF_PARAM_KEY` (IKM), `INFO`, `SALT`.  
  - Output compared with `CRYPTO_memcmp`.
- **Dependencies:** OpenSSL EVP KDF interfaces and parameter names (`core_names.h`, `kdf.h`, `params.h`).
- **Integration role:** Basic reference for HKDF parameterization in provider-based OpenSSL code.
- **Risks:** Hardcoded test data only; no CLI/user input; no negative/error-path behavioral testing beyond API return checks.
- **Study notes:** Smallest useful pattern for hash-based KDF setup; especially useful for understanding `OSSL_PARAM_construct_*` usage.

## `sources/security/openssl/demos/kdf/pbkdf2.c`
- **Purpose:** PBKDF2 demo with fixed test vector validation.
- **Important symbols/config:**  
  - Fetch name `"PBKDF2"`.  
  - Params: `PASSWORD`, `SALT`, `ITER` (`pbkdf2_iterations=80000`), `DIGEST` (`SHA256`).  
  - 64-byte derived output checked against `expected_output`.
- **Dependencies:** Same EVP/OSSL parameter stack as other demos.
- **Integration role:** Example of password KDF tuning knobs (iterations + digest) in OpenSSL 3-style API.
- **Risks:** Hardcoded iteration count may be outdated for production security; embedded password/salt are intentionally insecure practices for real systems.
- **Study notes:** Useful contrast with `scrypt`/`argon2`: PBKDF2 is simpler API surface but weaker memory-hardness properties.

## `sources/security/openssl/demos/kdf/scrypt.c`
- **Purpose:** scrypt demo with RFC 7914 test vector verification.
- **Important symbols/config:**  
  - Fetch name `"SCRYPT"`.  
  - Params: `PASSWORD`, `SALT`, `SCRYPT_N`, `SCRYPT_R`, `SCRYPT_P` (`1024/8/16`).  
  - 64-byte output compared with constant expected bytes.
- **Dependencies:** OpenSSL KDF provider interfaces and libcrypto.
- **Integration role:** Demonstrates memory-hard KDF configuration in same EVP parameter framework.
- **Risks:** Demo cost values are vector-driven, not production guidance; hardcoded credentials/salt; no runtime bounds checking guidance for expensive parameter combinations.
- **Study notes:** Good side-by-side with PBKDF2 to study parameter schema differences in OpenSSL’s uniform `EVP_KDF_derive` flow.

