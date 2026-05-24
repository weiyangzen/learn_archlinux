# Research: sources/security/openssl/demos/signature/EVP_DSA_Signature_demo.c

Source group: `group-026963-452e931fcffa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/demos/signature/EVP_DSA_Signature_demo.c`
- **Purpose**: End-to-end DSA demo using EVP APIs: generate parameters/keypair, export key material as `OSSL_PARAM`, sign message fragments, verify signature.
- **Important symbols/config**:
  - `ALG="DSA"`, `DIGEST="SHA256"`, `NUMBITS=2048`, `PROPQUERY=NULL`.
  - Core helpers: `generate_dsa_params`, `generate_dsa_key`, `extract_public_key`, `extract_keypair`, `demo_sign`, `demo_verify`.
- **Dependencies**: OpenSSL EVP, DSA, decoder, error stack (`<openssl/evp.h>`, `<openssl/dsa.h>`, `<openssl/err.h>`), plus BIO dump/print helpers.
- **Integration role**: Demonstrates provider-friendly “from data/to data” key flow (`EVP_PKEY_todata` + `EVP_PKEY_fromdata`) instead of file-based key IO.
- **Risks / gotchas**:
  - Uses `sizeof(hamlet_1)` / `sizeof(hamlet_2)` where both are `const char *`; this signs pointer-size bytes, not full strings (likely unintended).
  - Debug printing of params/keys is unconditional; if generation fails, behavior depends on whether print helpers tolerate `NULL`.
  - Prints full private key material to stdout (demo-safe, production-unsafe).
- **Study notes**: Good reference for paramgen + keygen + detached public/private reconstruction with `OSSL_PARAM` objects.

### `sources/security/openssl/demos/signature/EVP_EC_Signature_demo.c`
- **Purpose**: EC signature demo with pre-encoded DER keys; signs and verifies two message chunks via digest streaming EVP API.
- **Important symbols/config**:
  - `get_key(...)` decodes DER from `priv_key_der` / `pub_key_der`.
  - `sig_name` (set in `main` to `"SHA3-512"`) is passed to `EVP_DigestSignInit_ex`/`VerifyInit_ex`.
- **Dependencies**: OpenSSL decoder + EVP (`OSSL_DECODER_CTX_new_for_pkey`, `OSSL_DECODER_from_data`, digest sign/verify APIs), plus local header with key blobs.
- **Integration role**: Shows key decoding from in-memory DER and digest+signature composition in one EVP flow.
- **Risks / gotchas**:
  - Hardcoded embedded private key and verbose signature dump; not suitable outside demos/tests.
  - `propq=NULL`, no provider/property pinning.
- **Study notes**: Clean contrast to DSA file: this one uses `strlen(...)` correctly and chunked `Update` calls.

### `sources/security/openssl/demos/signature/EVP_EC_Signature_demo.h`
- **Purpose**: Static test fixture containing DER-encoded EC private/public key byte arrays.
- **Important symbols/config**: `priv_key_der[]`, `pub_key_der[]` consumed by `EVP_EC_Signature_demo.c`.
- **Dependencies**: None runtime; compile-time include-only data.
- **Integration role**: Provides deterministic key material so the demo runs without external files.
- **Risks / gotchas**:
  - Private key is checked into source; acceptable for demo only.
  - Large static arrays in headers can bloat compile units if reused broadly.
- **Study notes**: Useful for understanding expected DER input format for OpenSSL decoder APIs.

### `sources/security/openssl/demos/signature/EVP_ED_Signature_demo.c`
- **Purpose**: ED25519 sign/verify demo emphasizing one-shot EVP interfaces.
- **Important symbols/config**:
  - `create_key` uses `EVP_PKEY_Q_keygen("ED25519")`, extracts pubkey via `OSSL_PKEY_PARAM_PUB_KEY`, rebuilds public `EVP_PKEY`.
  - `demo_sign` / `demo_verify` call `EVP_DigestSignInit_ex` / `EVP_DigestVerifyInit_ex` with **digest name `NULL`** (required for Ed25519).
- **Dependencies**: OpenSSL EVP + core parameter names (`<openssl/core_names.h>`).
- **Integration role**: Demonstrates modern raw-key workflows and EdDSA-specific API behavior.
- **Risks / gotchas**:
  - Uses `sizeof(hamlet)` (includes trailing `\0`), so signed payload includes terminator; verify matches, but protocol portability may differ.
  - No explicit provider/property selection (`NULL` defaults).
- **Study notes**: Good canonical example of Ed25519 one-shot semantics (no streaming `Update` path).

### `sources/security/openssl/demos/signature/Makefile`
- **Purpose**: Standalone build/test harness for demo binaries outside the full OpenSSL build system.
- **Important symbols/config**:
  - `TESTS` list: EC/DSA/ED demos + `rsa_pss_direct` + `rsa_pss_hash`.
  - `CFLAGS=-I../../include -g -Wall`, `LDFLAGS=-L../..`, `LDLIBS=-lcrypto`.
  - `test` target runs each binary with `LD_LIBRARY_PATH=../..`.
- **Dependencies**: Local built `libcrypto` and headers.
- **Integration role**: Developer convenience path to compile and run demos quickly.
- **Risks / gotchas**:
  - Runtime depends on shared library path setup.
  - Minimal hardening flags; intended for demonstration/debug.
- **Study notes**: Mirrors `build.info` program list for consistency between ad-hoc and OpenSSL-native builds.

### `sources/security/openssl/demos/signature/build.info`
- **Purpose**: OpenSSL build-system metadata for demo programs.
- **Important symbols/config**:
  - `PROGRAMS{noinst}` enumerates all signature demos.
  - Per-target `INCLUDE[...]`, `SOURCE[...]`, `DEPEND[...]` entries point to `../../include` and `../../libcrypto`.
- **Dependencies**: OpenSSL unified build infrastructure.
- **Integration role**: Integrates these demos into tree builds without installing binaries.
- **Risks / gotchas**:
  - Must stay aligned with actual source files and Makefile target list.
- **Study notes**: Useful template for adding additional demos to OpenSSL’s build graph.

### `sources/security/openssl/demos/signature/rsa_pss.h`
- **Purpose**: Static DER test vectors for RSA-PSS demos.
- **Important symbols/config**: `rsa_priv_key[]` (4096-bit private key DER), `rsa_pub_key[]` (matching public key DER).
- **Dependencies**: Included by both `rsa_pss_direct.c` and `rsa_pss_hash.c`.
- **Integration role**: Shared key fixture enabling deterministic sign/verify demonstrations.
- **Risks / gotchas**:
  - Embedded private key in source (demo-only practice).
  - Large header payload increases compile size.
- **Study notes**: Handy for experimenting with `d2i_PrivateKey_ex` / `d2i_PublicKey` without filesystem IO.

### `sources/security/openssl/demos/signature/rsa_pss_direct.c`
- **Purpose**: Demonstrates low-level RSA-PSS over a **pre-hashed** digest (`EVP_PKEY_sign` / `EVP_PKEY_verify`).
- **Important symbols/config**:
  - `test_digest[32]` as SHA-256-sized digest input.
  - Configures `RSA_PKCS1_PSS_PADDING` + signature MD via `EVP_PKEY_CTX_set_signature_md`.
  - Loads keys from DER arrays in `rsa_pss.h`.
- **Dependencies**: EVP/RSA/params APIs and embedded key header.
- **Integration role**: Complements hash-level demo by showing explicit “digest already computed” workflow.
- **Risks / gotchas**:
  - `main` never initializes `OSSL_LIB_CTX`; passes `NULL` default context (valid, but no custom provider control).
  - Return checks treat `EVP_PKEY_verify(...) == 0` as failure but ignore `<0` separately (still ends as failure path, but diagnostics are coarse).
- **Study notes**: Good reference for PSS options at `EVP_PKEY_CTX` layer, distinct from `EVP_MD_CTX` digest-sign path.

### `sources/security/openssl/demos/signature/rsa_pss_hash.c`
- **Purpose**: Demonstrates RSA-PSS signing/verifying of raw message data with automatic hashing (`EVP_DigestSign*` / `EVP_DigestVerify*`).
- **Important symbols/config**:
  - `test_message` input.
  - Uses `OSSL_PARAM` to set `OSSL_SIGNATURE_PARAM_PAD_MODE = OSSL_PKEY_RSA_PAD_MODE_PSS`.
  - Digest algorithm fixed to `"SHA256"` in init calls.
- **Dependencies**: EVP digest-sign APIs, RSA params, DER fixtures from `rsa_pss.h`.
- **Integration role**: High-level counterpart to `rsa_pss_direct.c`; better fit when caller has unhashed message bytes.
- **Risks / gotchas**:
  - Same `libctx=NULL` default-context behavior in `main`.
  - Demo does not configure optional PSS knobs (salt length/MGF1 digest), so defaults apply.
- **Study notes**: Clear example of passing signature parameters through `EVP_DigestSignInit_ex`/`EVP_DigestVerifyInit_ex` with `OSSL_PARAM` arrays.

