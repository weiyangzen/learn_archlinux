# Research: sources/security/openssl/demos/mac/cmac-aes256.c

Source group: `group-026957-22185bbe5e31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/demos/mac/Makefile`
- **Purpose**: Standalone demo build/run harness for MAC examples using `libcrypto`.
- **Important symbols/config**:
  - `TESTS = gmac hmac-sha512 cmac-aes256 poly1305`
  - `CFLAGS = -I../../include -g -Wall`, `LDFLAGS = -L../..`, `LDLIBS = -lcrypto`
  - `test` target runs each binary with `LD_LIBRARY_PATH=../..`.
- **Dependencies**: Local OpenSSL headers and shared/static `libcrypto` from repo build tree.
- **Integration role**: Developer convenience path outside OpenSSL’s unified build system.
- **Risks**:
  - Runtime linker dependency on `LD_LIBRARY_PATH`; easy to fail if env not set.
  - `siphash.c` is present in directory but not included in `TESTS`.
- **Study notes**: Compare with `build.info` to understand what is wired into official OpenSSL build vs ad-hoc `make`.

### `sources/security/openssl/demos/mac/build.info`
- **Purpose**: OpenSSL build-system metadata for non-installed demo programs.
- **Important symbols/config**:
  - `PROGRAMS{noinst} = gmac hmac-sha512 cmac-aes256 poly1305`
  - Per-program `INCLUDE`, `SOURCE`, `DEPEND` entries targeting `../../libcrypto`.
- **Dependencies**: OpenSSL build framework (`Configure`/`build.info` parser) and `libcrypto`.
- **Integration role**: Canonical registration of these demos in OpenSSL’s internal build pipeline.
- **Risks**:
  - `siphash.c` is not declared; won’t be built via official demo list.
  - Drift risk vs `Makefile` if one list changes and the other does not.
- **Study notes**: Good reference for minimal `build.info` syntax for demo executables.

### `sources/security/openssl/demos/mac/cmac-aes256.c`
- **Purpose**: Demonstrates CMAC generation via provider-based `EVP_MAC` API with AES-256-CBC backend.
- **Important symbols/config**:
  - `EVP_MAC_fetch(..., "CMAC", propq)`
  - `OSSL_MAC_PARAM_CIPHER = "AES-256-CBC"`
  - Two-step finalization (`EVP_MAC_final(...NULL...)` for length, then output allocation/final).
  - Validates against `expected_output` using `CRYPTO_memcmp`.
- **Dependencies**: `OSSL_LIB_CTX`, `EVP_MAC`, `OSSL_PARAM`, OpenSSL allocator/error APIs.
- **Integration role**: Pattern example for modern MAC usage and parameterized algorithm selection.
- **Risks**:
  - Hard-coded key/data are demo-only and insecure in real systems.
  - Uses `sizeof(data)` on string literal buffer (includes trailing NUL); expected vector is tied to that exact byte set.
- **Study notes**: Useful template for dynamic output-length MACs and explicit library context management.

### `sources/security/openssl/demos/mac/gmac.c`
- **Purpose**: GMAC example (GCM-authentication-only mode) using `EVP_MAC`.
- **Important symbols/config**:
  - `EVP_MAC_fetch(..., "GMAC", propq)`
  - Required `OSSL_MAC_PARAM_CIPHER = "AES-128-GCM"`
  - IV via `OSSL_CIPHER_PARAM_IV`
  - Optional `OSSL_MAC_PARAM_PROPERTIES` passthrough.
- **Dependencies**: Same EVP/provider stack; test vector style fixed key/IV/data.
- **Integration role**: Shows GMAC-specific parameter requirements and fixed-size tag finalization.
- **Risks**:
  - IV reuse warning applies strongly to GMAC integrity guarantees.
  - `argc/argv` unused; indicates pure demo scaffold.
- **Study notes**: Good reference for MACs that require cipher-specific params (not just digest name).

### `sources/security/openssl/demos/mac/hmac-sha512.c`
- **Purpose**: HMAC demo using SHA3-512 through generic `EVP_MAC`.
- **Important symbols/config**:
  - `EVP_MAC_fetch(..., "HMAC", propq)`
  - `OSSL_MAC_PARAM_DIGEST = "SHA3-512"`
  - Two-pass finalization with dynamic output allocation.
  - Compares to known vector via `CRYPTO_memcmp`.
- **Dependencies**: `OSSL_LIB_CTX`, `EVP_MAC`, `OSSL_PARAM`, OpenSSL memory/error APIs.
- **Integration role**: Shows digest-configured MAC via provider parameters rather than legacy HMAC API.
- **Risks**:
  - `EVP_MD_CTX *digest_context` is allocated variable but never used (dead code smell).
  - Same hard-coded secret/material caveat as other demos.
  - `sizeof(data)` includes trailing NUL, so vector depends on C-string storage semantics.
- **Study notes**: Good migration example from algorithm-specific APIs to `EVP_MAC`.

### `sources/security/openssl/demos/mac/poly1305.c`
- **Purpose**: Demonstrates safe construction of Poly1305-AES with OpenSSL EVP APIs.
- **Important symbols/config**:
  - Fetches `POLY1305` MAC and `AES-128-ECB` cipher.
  - Computes `AES_k(n)` then builds 32-byte composite key as `[r || AES_k(n)]`.
  - Disables padding on AES context (`EVP_CIPHER_CTX_set_padding(..., 0)`).
- **Dependencies**: `EVP_CIPHER(_CTX)` + `EVP_MAC(_CTX)` + lib context/error stack.
- **Integration role**: Educational bridge from Poly1305 paper definition to provider API expectations.
- **Risks**:
  - Correct nonce handling is critical; demo hard-codes nonce only for reproducibility.
  - Composite-key construction is easy to misuse in production if lifecycle/uniqueness constraints are ignored.
- **Study notes**: Most security-sensitive example in this set; comments are part of the “API contract” understanding.

### `sources/security/openssl/demos/mac/siphash.c`
- **Purpose**: SipHash MAC demo with configurable digest size and round counts.
- **Important symbols/config**:
  - `EVP_MAC_fetch(..., "SIPHASH", propq)`
  - Params: `OSSL_MAC_PARAM_SIZE`, `OSSL_MAC_PARAM_C_ROUNDS`, `OSSL_MAC_PARAM_D_ROUNDS`
  - Uses defaults (2,4) but demonstrates override mechanism.
- **Dependencies**: Provider-based `EVP_MAC`, `OSSL_PARAM`, lib context.
- **Integration role**: Shows parameterized MAC tuning and short-input PRF test-vector verification.
- **Risks**:
  - Not referenced in `Makefile` or `build.info`, so likely excluded from normal demo build/test flow.
  - Hard-coded key/data are non-production patterns.
- **Study notes**: Useful for understanding algorithm-specific tuning knobs in `EVP_MAC_init` parameter packs.

