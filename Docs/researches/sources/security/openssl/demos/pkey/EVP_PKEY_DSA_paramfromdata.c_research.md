# Research: sources/security/openssl/demos/pkey/EVP_PKEY_DSA_paramfromdata.c

Source group: `group-026959-b4a501f64c35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/demos/pkey/EVP_PKEY_DSA_keygen.c`
- **Purpose**: Demonstrates two-step DSA generation in EVP: first generate DSA parameters, then generate a key pair from those parameters.
- **Important symbols/config**:
  - `dsa_genparams()`: `EVP_PKEY_CTX_new_from_name(..., "DSA", ...)` + `EVP_PKEY_paramgen_init` + `EVP_PKEY_paramgen`.
  - `main()`: `EVP_PKEY_CTX_new_from_pkey` with generated params, then `EVP_PKEY_keygen_init` / `EVP_PKEY_keygen`.
  - `libctx` and `propq` are `NULL` (default provider/context path).
- **Dependencies**:
  - OpenSSL EVP (`<openssl/evp.h>`).
  - Shared helper/data include `dsa.inc` (`dsa_print_key`).
- **Integration role**: Baseline DSA keygen demo for other DSA examples; contrasts with param-from-data and custom paramgen flows.
- **Risks**:
  - Uses provider defaults without explicit policy selection.
  - Prints private key material via shared helper.
  - Error reporting is minimal (`fprintf`) rather than full OpenSSL error stack.
- **Study notes**: Good reference for “params-first” DSA workflow and EVP context lifecycle/cleanup pattern.

## FILE: `sources/security/openssl/demos/pkey/EVP_PKEY_DSA_paramfromdata.c`
- **Purpose**: Shows importing raw DSA domain parameters (`p`, `q`, `g`) into an `EVP_PKEY` using `EVP_PKEY_fromdata`.
- **Important symbols/config**:
  - Converts byte arrays (`dsa_p`, `dsa_q`, `dsa_g`) to `BIGNUM` via `BN_bin2bn`.
  - Uses `OSSL_PARAM_BLD` + `OSSL_PKEY_PARAM_FFC_P/Q/G`.
  - Calls `EVP_PKEY_fromdata(..., EVP_PKEY_KEY_PARAMETERS, params)`.
- **Dependencies**:
  - `<openssl/param_build.h>`, `<openssl/core_names.h>`, `<openssl/evp.h>`.
  - `dsa.inc` for raw constants and print helper.
- **Integration role**: Demonstrates data-driven parameter loading path complementary to generated-parameter demos.
- **Risks**:
  - No explicit parameter validation (`EVP_PKEY_param_check`) after import.
  - Trust boundary is the raw embedded constants.
- **Study notes**: Useful pattern when domain params come from external storage/protocol instead of OpenSSL generation.

## FILE: `sources/security/openssl/demos/pkey/EVP_PKEY_DSA_paramgen.c`
- **Purpose**: Demonstrates DSA FFC parameter generation with explicit FIPS 186-4-related controls.
- **Important symbols/config**:
  - `OSSL_PARAM` array sets:
    - `OSSL_PKEY_PARAM_FFC_TYPE = "fips186_4"`
    - `OSSL_PKEY_PARAM_FFC_PBITS = 2048`
    - `OSSL_PKEY_PARAM_FFC_QBITS = 256`
    - `OSSL_PKEY_PARAM_FFC_GINDEX = 42`
    - `OSSL_PKEY_PARAM_FFC_DIGEST = "SHA384"`
    - `OSSL_PKEY_PARAM_FFC_DIGEST_PROPS = "provider=default"`
- **Dependencies**:
  - EVP + `dsa.inc`.
- **Integration role**: “Advanced paramgen” sample that feeds into validation concepts used by `EVP_PKEY_DSA_paramvalidate.c`.
- **Risks**:
  - Provider/digest property coupling may fail under different provider setups.
  - Hardcoded generation choices are demo-specific, not policy-negotiated at runtime.
- **Study notes**: Clear template for setting FFC generation knobs through `EVP_PKEY_CTX_set_params`.

## FILE: `sources/security/openssl/demos/pkey/EVP_PKEY_DSA_paramvalidate.c`
- **Purpose**: Shows partial vs full DSA parameter validation behavior and how extra FFC metadata affects `EVP_PKEY_param_check`.
- **Important symbols/config**:
  - Embedded `dsapem`, `hexseed`, `gindex`, `pcounter`, `digest`.
  - `create_merged_key()`:
    - `EVP_PKEY_todata(..., EVP_PKEY_KEY_PARAMETERS, ...)`
    - `OSSL_PARAM_merge(...)`
    - Rehydrate via `EVP_PKEY_fromdata(...)`.
  - Two validation passes:
    - `ctx1`: intentionally incomplete metadata (expected fail for full validation).
    - `ctx2`: adds missing digest metadata (expected pass).
- **Dependencies**:
  - `<openssl/pem.h>`, `<openssl/core_names.h>`, EVP, `dsa.inc`.
- **Integration role**: Most complete DSA demo in this set; ties together generation metadata persistence gaps and validation semantics.
- **Risks**:
  - Behavior depends on provider mode (default vs FIPS expectations).
  - Embedded sample parameters can be mistaken for production source-of-truth.
- **Study notes**: Key lesson is that serialized DSA params alone may omit fields needed for strict FIPS-style validation.

## FILE: `sources/security/openssl/demos/pkey/EVP_PKEY_EC_keygen.c`
- **Purpose**: Demonstrates EC key generation and extracting curve/public/private values through provider-param APIs.
- **Important symbols/config**:
  - `do_ec_keygen()` sets:
    - `OSSL_PKEY_PARAM_GROUP_NAME = "P-256"`
    - optional `OSSL_PKEY_PARAM_USE_COFACTOR_ECDH = 1`
  - `get_key_values()` reads:
    - `OSSL_PKEY_PARAM_GROUP_NAME`
    - `OSSL_PKEY_PARAM_PUB_KEY`
    - `OSSL_PKEY_PARAM_PRIV_KEY` (BN -> bytes)
- **Dependencies**:
  - `<openssl/evp.h>`, `<openssl/core_names.h>`, `<openssl/err.h>`.
- **Integration role**: EC analogue to RSA/DSA demos; emphasizes generic EVP param access rather than EC-specific legacy APIs.
- **Risks**:
  - Private key bytes are printed to stdout.
  - Temporary private key byte buffer on stack is not explicitly cleansed.
- **Study notes**: Good sample for provider-era key introspection (`EVP_PKEY_get_*_param` family).

## FILE: `sources/security/openssl/demos/pkey/EVP_PKEY_RSA_keygen.c`
- **Purpose**: Demonstrates RSA key generation via both detailed (`EVP_PKEY_CTX` path) and concise (`EVP_PKEY_Q_keygen`) APIs, then parameter extraction + PEM output.
- **Important symbols/config**:
  - `generate_rsa_key_long()`: sets key bits and prime count (`2`) explicitly.
  - `generate_rsa_key_short()`: `EVP_PKEY_Q_keygen(libctx, propq, "RSA", bits)`.
  - `dump_key()` extracts `n`, `e`, `d`, `p`, `q`, and `bits`; writes public/private PEM.
  - CLI: optional `-s` for short path, optional bit size (warns if `<2048`, rejects `<512`).
- **Dependencies**:
  - EVP, RSA, core names, PEM, ERR modules.
- **Integration role**: Comprehensive RSA EVP demo and comparison point for EC/DSA examples.
- **Risks**:
  - Dumps full private material (`d`, `p`, `q`) and unencrypted private key PEM.
  - Allows weak sizes with warning path.
  - Uses `atoi` parsing (basic validation only).
- **Study notes**: Strong example of modern EVP-based RSA generation and param retrieval; also highlights secure-handling caveats in diagnostics.

## FILE: `sources/security/openssl/demos/pkey/Makefile`
- **Purpose**: Standalone build/run harness for pkey demos outside the OpenSSL unified build.
- **Important symbols/config**:
  - `TESTS` lists six demo binaries.
  - Build flags: `-I../../include -g -Wall`, link `-L../.. -lcrypto`.
  - Explicit object deps on `dsa.inc` for DSA demo objects.
  - `test` target executes all demos with `LD_LIBRARY_PATH=../..`.
- **Dependencies**:
  - System `make`, compiler, local `libcrypto` build artifacts.
- **Integration role**: Developer convenience for quick compile/run during local source study.
- **Risks**:
  - Runtime depends on `LD_LIBRARY_PATH` correctness.
  - Duplicate program list/metadata with `build.info` can drift.
- **Study notes**: Mirrors demo set organization; useful map of expected executables.

## FILE: `sources/security/openssl/demos/pkey/build.info`
- **Purpose**: OpenSSL build-system metadata for these demo programs.
- **Important symbols/config**:
  - `PROGRAMS{noinst}` lists same six demos.
  - Per-program `INCLUDE`, `SOURCE`, `DEPEND` entries point to `../../include` and `../../libcrypto`.
- **Dependencies**:
  - OpenSSL’s internal build framework consuming `build.info`.
- **Integration role**: Enables demos in project-native build pipeline (non-installed binaries).
- **Risks**:
  - Manual per-target entries are repetitive; mismatch risk vs `Makefile`.
- **Study notes**: Canonical dependency declaration for OpenSSL tree builds.

## FILE: `sources/security/openssl/demos/pkey/dsa.inc`
- **Purpose**: Shared DSA demo support file containing raw sample parameters and common print helpers.
- **Important symbols/config**:
  - Raw constants: `dsa_p`, `dsa_q`, `dsa_g`.
  - `print_bn()`: generic `EVP_PKEY_get_bn_param` + hex output.
  - `dsa_print_key()`: prints FFC params/seed/gindex/pcounter; prints either parameters PEM or keypair PEM.
- **Dependencies**:
  - `<openssl/pem.h>`, `<openssl/core_names.h>`.
- **Integration role**: Common include reused by all DSA demo programs for consistent data and output behavior.
- **Risks**:
  - Emits sensitive key material and unencrypted private key in keypair mode.
  - Embedding long raw constants in code can obscure provenance/lifecycle.
- **Study notes**: Central reference for DSA parameter name usage (`OSSL_PKEY_PARAM_FFC_*`) and EVP-to-PEM output paths.

