# Research: sources/security/openssl/apps/fipsinstall.c

Source group: `group-026793-ff8fecdee703`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/apps/dsa-ca.pem`
- **Purpose**: Test/demo DSA material bundle containing a DSA private key, CSR, and certificate for a `CA` subject.
- **Important data/config**: PEM blocks are plaintext and include private key + cert request + signed cert; uses legacy DSA key/cert flow.
- **Dependencies/Integration**: Consumable by OpenSSL app commands (`dsa`, `x509`, `req`) during fixture/testing.
- **Risks**: Embedded private key must be treated as non-production fixture only; DSA is legacy in many modern deployments.
- **Study notes**: Subject/issuer fields indicate demo identity data, useful for understanding app-level key/cert parsing paths.

## `sources/security/openssl/apps/dsa-pca.pem`
- **Purpose**: Another DSA fixture bundle (private key + CSR + cert), for `PCA` identity.
- **Important data/config**: Same style as `dsa-ca.pem`, but distinct keypair/cert content.
- **Dependencies/Integration**: Supports reproducible tests/examples around DSA key loading/encoding.
- **Risks**: Private key in repo; should never be reused outside tests. DSA usage may trigger policy restrictions.
- **Study notes**: Useful pair with `dsa-ca.pem` to test multi-entity cert/key processing.

## `sources/security/openssl/apps/dsa.c`
- **Purpose**: Implements `openssl dsa` CLI command for reading, printing, and writing DSA keys.
- **Important symbols/config**:
  - `dsa_options[]`, `OPTION_CHOICE` define CLI switches.
  - Supports `-inform/-outform`, `-pubin/-pubout`, `-text`, `-modulus`, `-noout`, `-passin/-passout`.
  - PVK encryption level handling via `OPT_PVK_*` and `"encrypt-level"` OSSL param.
  - Encoding path uses `OSSL_ENCODER_CTX_new_for_pkey()` with `selection` and `output_structure`.
- **Dependencies**: Apps framework (`apps.h`, `progs.h`), EVP keymgmt/encoder APIs, BIO/error stack, provider options.
- **Integration role**: Bridge from generic EVP key objects to specific output structures (`PEM/DER/PVK/MSBLOB`) for DSA.
- **Risks**:
  - Legacy/interop formats (PVK/MSBLOB) increase complexity.
  - DSA-only type check (`EVP_PKEY_is_a(..., "DSA")`) hard-fails mixed inputs.
- **Study notes**: Good reference for provider-era key export patterns and passphrase setup with encoders.

## `sources/security/openssl/apps/dsa1024.pem`
- **Purpose**: Fixture with DSA domain parameters (1024-bit style).
- **Important data/config**: PEM `DSA PARAMETERS` block only (no private/public key).
- **Dependencies/Integration**: Used by `dsaparam`, `gendsa`, or `genpkey` parameter-based key generation flows.
- **Risks**: Legacy parameter sizes may be weak by current security standards.
- **Study notes**: Useful to trace parameter-loading paths in `load_keyparams()`.

## `sources/security/openssl/apps/dsa512.pem`
- **Purpose**: Smaller DSA parameter fixture.
- **Important data/config**: `DSA PARAMETERS` with short modulus size.
- **Dependencies/Integration**: Test vector for accepting/loading historical parameter sizes.
- **Risks**: 512-bit DSA parameters are insecure; should remain test-only.
- **Study notes**: Helpful for boundary behavior and warning paths.

## `sources/security/openssl/apps/dsap.pem`
- **Purpose**: Additional DSA parameter fixture.
- **Important data/config**: PEM parameter block only.
- **Dependencies/Integration**: Alternative input corpus for DSA parameter parsing/generation commands.
- **Risks**: Legacy-strength parameters.
- **Study notes**: Compare against `dsa512.pem`/`dsa1024.pem` for format handling consistency.

## `sources/security/openssl/apps/dsaparam.c`
- **Purpose**: Implements `openssl dsaparam` for DSA parameter generation, display, and optional key generation.
- **Important symbols/config**:
  - `dsaparam_options[]`: `-genkey`, `-text`, `-noout`, `-verbose/-quiet`, numeric args `[numbits] [numqbits]`.
  - Uses `EVP_PKEY_CTX_set_dsa_paramgen_bits()` and optional `_q_bits()`.
  - Writes params via `i2d_KeyParams_bio` (DER) or `PEM_write_bio_Parameters`.
- **Dependencies**: EVP paramgen/keygen APIs, RNG init (`app_RAND_load`), provider/rand options.
- **Integration role**: Parameter lifecycle command feeding into DSA key generation tooling.
- **Risks**:
  - Allows oversized DSA moduli with warning only.
  - Output suppression logic differs for DER+`-genkey` (`noout` forced).
- **Study notes**: Clear example of two-stage flow: params generation/load then keygen from params.

## `sources/security/openssl/apps/ec.c`
- **Purpose**: Implements `openssl ec` for EC key read/transform/check/write operations.
- **Important symbols/config**:
  - Options include `-param_enc`, `-conv_form`, `-param_out`, `-no_public`, `-check`, `-pubin/-pubout`.
  - Mutates key params via `EVP_PKEY_set_utf8_string_param` and `EVP_PKEY_set_int_param`.
  - Uses encoder selection flags for params/public/full key export.
- **Dependencies**: EVP PKEY, encoder/decoder headers, `ec_common.h` option tables, provider machinery.
- **Integration role**: Main EC key conversion utility in apps suite.
- **Risks**:
  - Behavior matrix (`param_out`/`pubin`/`pubout`/`text`) is subtle.
  - `-check` prints validity but still continues unless other failures occur.
- **Study notes**: Good for understanding modern EC serialization controls in provider model.

## `sources/security/openssl/apps/ech.c`
- **Purpose**: Implements `openssl ech` for ECHConfig generation, read/merge/downselect, and text display.
- **Important symbols/config**:
  - Modes: keygen (`OSSL_ECH_KEYGEN_MODE`) vs select/print (`OSSL_ECH_SELPRINT_MODE`).
  - Input cap `OSSL_ECH_MAXINFILES` (5 files).
  - Supports `-public_name`, `-suite`, `-ech_version`, `-max_name_len`, `-select`, `-text`.
- **Dependencies**: `OSSL_ECHSTORE_*`, HPKE suite parser, BIO I/O, SSL headers; gated by `#ifndef OPENSSL_NO_ECH`.
- **Integration role**: CLI surface for emerging ECH operational workflows.
- **Risks**:
  - Newer feature area; version handling is strict (RFC9849/13 only).
  - Multi-file merge/select logic can fail mid-batch on malformed input.
- **Study notes**: Useful entrypoint for ECH store APIs and HPKE suite string format handling.

## `sources/security/openssl/apps/ecparam.c`
- **Purpose**: Implements `openssl ecparam` for curve listing, parameter generation/load/check, and optional keygen.
- **Important symbols/config**:
  - Options: `-list_curves`, `-name`, `-check`, `-check_named`, `-no_seed`, `-param_enc`, `-conv_form`, `-genkey`.
  - `list_builtin_curves()` uses legacy EC builtin curve list APIs.
  - Uses provider-keygen path with `OSSL_PKEY_PARAM_GROUP_NAME` etc.
- **Dependencies**: EVP keymgmt/encoder, `ec_common.h`, rand/provider app helpers.
- **Integration role**: Primary EC parameter command and key bootstrapping path.
- **Risks**:
  - Mixes legacy naming aliases (`secp256r1` -> `prime256v1`) and provider params.
  - If curve params are explicit/custom, compatibility and validation behavior varies.
- **Study notes**: Demonstrates both named-curve generation and parameter-file-based operations.

## `sources/security/openssl/apps/enc.c`
- **Purpose**: Implements `openssl enc` (and aliases like `base64`, `zlib`, `brotli`, `zstd`) for symmetric encrypt/decrypt and related transforms.
- **Important symbols/config**:
  - Core options include `-e/-d`, `-a/-base64`, `-salt/-nosalt`, `-pbkdf2`, `-iter`, `-K/-iv/-S`, `-nopad`, `-none`.
  - KDF handling: PBKDF2 (`PKCS5_PBKDF2_HMAC`) vs deprecated `EVP_BytesToKey`.
  - Supports opaque symmetric keys via `skeyopt/skeymgmt/skeyuri`.
  - Salt framing uses `"Salted__"` magic.
- **Dependencies**: EVP cipher/MD/KDF-like flows, BIO filter chains (cipher/base64/compression), provider/rand/store helpers.
- **Integration role**: Swiss-army knife data path utility; heavily used in scripting and compatibility workflows.
- **Risks**:
  - Legacy defaults can be unsafe if users omit `-pbkdf2`.
  - Many mode combinations; easy user misconfiguration (`iv undefined`, streamability/wrap constraints).
  - Prints sensitive key/iv with `-p/-P`.
- **Study notes**: Central file for OpenSSL CLI crypto UX tradeoffs and backward compatibility behavior.

## `sources/security/openssl/apps/errstr.c`
- **Purpose**: Implements `openssl errstr` to decode numeric OpenSSL error codes.
- **Important symbols/config**: Parses hex-ish `errnum` args via `sscanf("%lx")`; loads SSL+crypto error strings explicitly.
- **Dependencies**: `ERR_error_string_n`, `OPENSSL_init_ssl(...)`.
- **Integration role**: Diagnostic helper command for scripts and troubleshooting.
- **Risks**: Minimal; invalid inputs just increment return status.
- **Study notes**: Simple utility showing explicit string-table initialization outside full SSL app context.

## `sources/security/openssl/apps/fipsinstall.c`
- **Purpose**: Implements `openssl fipsinstall` for generating/verifying FIPS provider config + integrity metadata and self-test behavior controls.
- **Important symbols/config**:
  - `FIPS_OPTS` bitfield captures runtime enforcement toggles.
  - `pedantic_opts` vs default `fips_opts`.
  - MAC workflow via `EVP_MAC` over module binary and install status marker.
  - Config writers: `write_config_header()`, `write_config_fips_section()`.
  - Verification path checks stored MACs/version/status in config.
- **Dependencies**: Provider APIs, self-test callback APIs, CONF loader/modules, MAC framework, app param parser.
- **Integration role**: Critical install-time trust anchor setup for FIPS module deployment.
- **Risks**:
  - Security posture depends on option selection; non-pedantic toggles can weaken enforcement.
  - Backward-compat logic for 3.0.x (FIPS 140-2) vs newer behavior is nuanced.
- **Study notes**: High-value file for compliance mode semantics and provider self-test lifecycle.

## `sources/security/openssl/apps/gendsa.c`
- **Purpose**: Implements `openssl gendsa` to generate DSA private keys from existing DSA parameter files.
- **Important symbols/config**:
  - Inputs one `dsaparam-file`; optional output cipher/passphrase.
  - Warns when modulus exceeds `OPENSSL_DSA_MAX_MODULUS_BITS`.
  - Uses `app_keygen(ctx, "DSA", nbits, verbose)`.
- **Dependencies**: Parameter loader (`load_keyparams`), EVP keygen context from params, PEM private key writer.
- **Integration role**: Legacy convenience command complementing `dsaparam`.
- **Risks**: DSA legacy algorithm; key security depends entirely on input parameter quality.
- **Study notes**: Focused wrapper around param-driven EVP keygen.

## `sources/security/openssl/apps/genpkey.c`
- **Purpose**: Implements generic `openssl genpkey` for parameter/key generation across algorithms.
- **Important symbols/config**:
  - Init paths: `-paramfile` (`init_keygen_file`) or `-algorithm` (`init_gen_str`).
  - Algorithm tuning via repeated `-pkeyopt opt:value`.
  - Optional `-genparam`, `-outpubkey`, `-encopt`, `-cipher`, `-text`.
  - `show_gen_pkeyopt()` introspects settable options on `-help`.
- **Dependencies**: EVP_PKEY_CTX generic keygen/paramgen, app option-to-param helpers, PEM/DER encoders.
- **Integration role**: Primary modern keygen frontend replacing many algorithm-specific commands.
- **Risks**:
  - Option ordering matters (explicitly documented), can cause confusing failures.
  - Accepts algorithm-specific options dynamically; validation errors surface at runtime.
- **Study notes**: Key file for understanding OpenSSL’s provider-agnostic keygen CLI design.

## `sources/security/openssl/apps/genrsa.c`
- **Purpose**: Implements `openssl genrsa` for RSA private key generation.
- **Important symbols/config**:
  - Defaults: `DEFBITS=2048`, `DEFPRIMES=2`, exponent default `RSA_F4`.
  - Options for exponent (`-F4`, deprecated `-3`), `-primes`, `-traditional`, encryption/passphrase.
  - Uses `EVP_PKEY_CTX_set_rsa_keygen_bits/pubexp/primes`.
- **Dependencies**: EVP RSA keygen path, BN for exponent, PEM writers.
- **Integration role**: Legacy RSA-focused frontend; overlaps with `genpkey`.
- **Risks**:
  - Deprecated usage patterns still present for compatibility.
  - Multi-prime RSA and weak parameters can be user-selected.
- **Study notes**: Good contrast between legacy command surface and EVP-based backend.

## `sources/security/openssl/apps/info.c`
- **Purpose**: Implements `openssl info` for build/runtime path/config metadata output.
- **Important symbols/config**: One-of options (`-configdir`, `-modulesdir`, `-dsoext`, `-dirnamesep`, `-listsep`, `-seeds`, `-cpusettings`, `-windowscontext`).
- **Dependencies**: `OPENSSL_info()` constants.
- **Integration role**: Environment introspection utility for packaging/deployment diagnostics.
- **Risks**: Very low; rejects zero or multiple item selection.
- **Study notes**: Minimal but useful for scripts that need OpenSSL installation metadata.

## `sources/security/openssl/apps/insta.ca.crt`
- **Purpose**: Binary/DER-like certificate fixture (`Insta Demo CA`).
- **Important data/config**: Not PEM wrapped; appears as raw certificate bytes with embedded subject strings.
- **Dependencies/Integration**: Likely test input for cert-parsing or sequence utilities.
- **Risks**: Binary fixture may be misread as text; ensure correct format mode in tools.
- **Study notes**: Pair with PEM fixtures to validate format auto-detection vs explicit format handling.

## `sources/security/openssl/apps/kdf.c`
- **Purpose**: Implements `openssl kdf` for deriving key material via provider KDFs.
- **Important symbols/config**:
  - Requires `kdf_name` positional arg and mandatory `-keylen`.
  - Controls via repeated `-kdfopt n:v`; convenience `-cipher/-digest/-mac` add normalized options.
  - Output can be hex (default) or binary.
- **Dependencies**: EVP_KDF fetch/context APIs, app param builder.
- **Integration role**: Direct CLI bridge to provider KDF implementations.
- **Risks**:
  - Caller must supply complete required KDF params; otherwise derive fails at runtime.
  - Binary output can leak into terminals/files unexpectedly.
- **Study notes**: Compact reference for dynamic OSSL_PARAM plumbing with KDFs.

## `sources/security/openssl/apps/list.c`
- **Purpose**: Implements `openssl list` for commands, algorithms, providers, objects, disabled features, and TLS groups/signatures.
- **Important symbols/config**:
  - Large option matrix in `list_options[]` and `todo` bitfield dispatch.
  - `IS_FETCHABLE` macro family verifies algorithm availability under current provider/property query.
  - Per-type collectors/sorters for ciphers/digests/KDF/MAC/RAND/encoders/decoders/keymgmt/etc.
  - Supports filtering by `-select` and verbose parameter introspection.
- **Dependencies**: Broad EVP/provider/SSL/store APIs, app name/param helpers.
- **Integration role**: Discovery/introspection hub for provider-era OpenSSL capabilities.
- **Risks**:
  - Complexity and wide API surface make regression risk high.
  - Output depends on active providers/property query, so behavior can vary by environment.
- **Study notes**: Core map of how OpenSSL CLI reflects provider-registered capabilities.

## `sources/security/openssl/apps/mac.c`
- **Purpose**: Implements `openssl mac` to compute message authentication codes over input data.
- **Important symbols/config**:
  - Positional `mac_name`; tunable via `-macopt`, plus helper `-cipher/-digest`.
  - Reads stream input, computes MAC via `EVP_MAC_init/update/final`.
  - Output hex by default, optional binary.
- **Dependencies**: EVP_MAC framework, app option-to-OSSL_PARAM conversion.
- **Integration role**: Generic provider-based MAC command (HMAC, CMAC, KMAC, etc.).
- **Risks**:
  - Key material passed via options may be exposed in shell history/process lists.
  - Parameter mismatches fail at runtime with provider errors.
- **Study notes**: Useful example of MAC option normalization (`process_additional_mac_key_arguments`).

## `sources/security/openssl/apps/nseq.c`
- **Purpose**: Implements `openssl nseq` to convert between PEM cert lists and Netscape certificate sequence format.
- **Important symbols/config**:
  - `-toseq` builds `NETSCAPE_CERT_SEQUENCE` from multiple PEM X509 entries.
  - Without `-toseq`, reads sequence and emits each cert (text + PEM).
- **Dependencies**: X509/PEM sequence APIs, app output helper `dump_cert_text`.
- **Integration role**: Legacy interoperability tool for old Netscape sequence format.
- **Risks**:
  - Legacy format; modern tooling may not consume it.
  - Partial/bad input sequences fail during read loop.
- **Study notes**: Small but helpful for understanding multi-cert container conversions.

