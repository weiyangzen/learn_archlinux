# Research: sources/security/openssl/demos/encode/rsa_encode.c

Source group: `group-026951-720c83e2e661`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/demos/encode/Makefile`
- Purpose: Minimal standalone build/run harness for OpenSSL encode demos (`ec_encode`, `rsa_encode`) outside the main OpenSSL build system.
- Important symbols/config:
  - `TESTS = ec_encode rsa_encode` drives targets.
  - `CFLAGS = -I../../include -g -Wall` uses local OpenSSL headers with debug/warnings.
  - `LDFLAGS = -L../..`, `LDLIBS = -lcrypto` link against in-tree `libcrypto`.
  - `test` target is intentionally non-functional (`skipped`).
- Dependencies: Requires a built `libcrypto` in `../..`; runtime needs loader path setup (`LD_LIBRARY_PATH=../..`) when shared libs are used.
- Integration role: Developer/demo-only build path, parallel to OpenSSL’s unified build metadata (`build.info`), useful for quick manual compilation.
- Risks:
  - Runtime failure if library path is not exported.
  - No automated verification despite `test` target name.
  - Hardcoded relative paths can break if invoked from unexpected working dirs.
- Study notes: Good reference for manual linking flags when reproducing encoder/decoder demos outside OpenSSL’s full build.

### `sources/security/openssl/demos/encode/build.info`
- Purpose: OpenSSL unified-build description for the same two demo binaries.
- Important symbols/config:
  - `PROGRAMS{noinst}` marks demo executables not meant for installation.
  - Per-program entries define `INCLUDE`, `SOURCE`, `DEPEND` on `../../libcrypto`.
- Dependencies: OpenSSL build system parser + built `libcrypto`; source files `ec_encode.c`, `rsa_encode.c`.
- Integration role: Canonical build integration for demos within OpenSSL’s normal `Configure`/`make` flow.
- Risks:
  - Keeps duplication with Makefile; drift is possible if one is edited without the other.
- Study notes: Shows OpenSSL’s declarative build pattern (`PROGRAMS{noinst}`, `SOURCE[]`, `DEPEND[]`).

### `sources/security/openssl/demos/encode/ec_encode.c`
- Purpose: Demonstrates EVP/OSSL decoder+encoder flow for EC keys via stdin/stdout, including optional PEM decryption/encryption with passphrases.
- Important symbols/config:
  - `propq` (global property query) is `NULL` (default provider/implementation selection).
  - `load_key(...)`: `OSSL_DECODER_CTX_new_for_pkey(..., "PEM", ..., "EC", selection=0, ...)` accepts either EC public/private key; optional `OSSL_DECODER_CTX_set_passphrase`.
  - `store_key(...)`: selection is `EVP_PKEY_KEYPAIR` when output passphrase exists, else `EVP_PKEY_PUBLIC_KEY`.
  - Encryption path sets cipher `"AES-256-CBC"` + passphrase before `OSSL_ENCODER_to_fp`.
- Dependencies: OpenSSL 3 encoder/decoder APIs (`<openssl/decoder.h>`, `<openssl/encoder.h>`, `<openssl/evp.h>`), standard I/O streams.
- Integration role: Example code for applications migrating to provider-based OpenSSL 3 key serialization APIs.
- Risks:
  - Passphrase from argv is exposure-prone (process list/history).
  - `libctx` is always `NULL`; no custom provider/FIPS scoping demonstrated.
  - The comment “more quantum resistant” for AES-256-CBC is not a robust security rationale and may mislead readers.
  - Defaults to public-key-only export when no passphrase is provided, which may surprise users expecting private-key round-trip.
- Study notes: Key learning point is separation of `selection`, `format` (`PEM` vs `DER`), and encryption requirements (must set both cipher and passphrase).

### `sources/security/openssl/demos/encode/rsa_encode.c`
- Purpose: Same demo pattern as EC file, specialized for RSA key decode/re-encode.
- Important symbols/config:
  - `load_key(...)` uses key type `"RSA"` with decoder selection `0` (public or private accepted).
  - `store_key(...)` mirrors EC logic for selection; uses `"AES-128-CBC"` when encrypting output.
  - `main(...)` takes optional `<passphrase-in> <passphrase-out>`, reads `stdin`, writes `stdout`.
- Dependencies: Same OpenSSL 3 provider-era APIs and stdio.
- Integration role: Companion sample showing algorithm-agnostic workflow with only key-type/cipher differences.
- Risks:
  - Same argv passphrase handling risk.
  - Same `libctx == NULL` limitation.
  - Cipher choice differs from EC sample (`AES-128-CBC` vs `AES-256-CBC`), which may create inconsistent expectations in comparative study.
- Study notes: Useful for side-by-side comparison with EC sample to identify what changes per algorithm (`"RSA"` vs `"EC"`) and what stays identical in API shape.



