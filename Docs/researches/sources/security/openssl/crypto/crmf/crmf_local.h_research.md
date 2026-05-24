# Research: sources/security/openssl/crypto/crmf/crmf_local.h

Source group: `group-026849-1ef1f29ad513`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/crmf/build.info`
- **Purpose**: Build manifest for the CRMF crypto submodule; wires CRMF sources into `libcrypto`.
- **Important configuration**:
  - `LIBS=../../libcrypto`
  - `SOURCE[../../libcrypto]=crmf_asn.c crmf_err.c crmf_lib.c crmf_pbm.c`
- **Dependencies**: OpenSSL build system (`build.info` parsing) and `libcrypto` target layout.
- **Integration role**: Declares the CRMF implementation units that become part of OpenSSL’s core crypto library.
- **Risks**: Missing/incorrect source list would silently drop CRMF features or error handling at link time.
- **Study notes**: This file defines module boundaries; functionality is split into ASN.1 schema, runtime logic, PBM crypto, and error strings.

### `sources/security/openssl/crypto/crmf/crmf_asn.c`
- **Purpose**: Defines ASN.1 templates and generated encode/decode/new/free/dup functions for CRMF message structures.
- **Important symbols/configuration**:
  - Extensive `ASN1_SEQUENCE`, `ASN1_CHOICE`, `ASN1_ADB` definitions for `OSSL_CRMF_*` types.
  - `IMPLEMENT_ASN1_FUNCTIONS(...)` across core objects (`CERTREQUEST`, `MSG`, `MSGS`, `ENCRYPTEDKEY`, etc.).
  - Conditional CMS integration in `OSSL_CRMF_ENCRYPTEDKEY` (`#ifndef OPENSSL_NO_CMS`).
  - Attribute dispatch table (`OSSL_CRMF_ATTRIBUTETYPEANDVALUE`) keyed by NIDs (`id-regCtrl-*`, `id-regInfo-*`).
- **Dependencies**: `<openssl/asn1t.h>`, CRMF internal type declarations in `crmf_local.h`, X509/CMS ASN.1 item definitions.
- **Integration role**: Serialization/deserialization backbone used by higher-level CRMF logic in `crmf_lib.c` and PBM handling.
- **Risks**:
  - ASN.1 tagging/choice mismatches are compatibility-critical.
  - Fallback `ASN1_ANY` for unknown attribute types trades strictness for extensibility.
  - Feature variance when CMS is disabled changes wire-format support surface.
- **Study notes**: Start from `OSSL_CRMF_MSG(S)` and `OSSL_CRMF_CERTREQUEST`; then track PoP (`OSSL_CRMF_POPO*`) and encrypted key branches.

### `sources/security/openssl/crypto/crmf/crmf_err.c`
- **Purpose**: Registers CRMF-specific reason strings into OpenSSL’s error subsystem.
- **Important symbols/configuration**:
  - `CRMF_str_reasons[]` maps `CRMF_R_*` codes to text.
  - `ossl_err_load_CRMF_strings()` lazy-loads strings when not already present.
  - Entire unit gated by `OPENSSL_NO_CRMF`; string table gated by `OPENSSL_NO_ERR`.
- **Dependencies**: `<openssl/err.h>`, generated/public CRMF error headers.
- **Integration role**: Ensures CRMF API failures from `crmf_lib.c`/`crmf_pbm.c` have human-readable diagnostics.
- **Risks**:
  - Generated file; manual edits would be lost.
  - Build flags can remove diagnostics (`OPENSSL_NO_ERR`) while keeping functional behavior.
- **Study notes**: Useful index of expected failure modes (PoP inconsistencies, unsupported methods, PBM bounds, decrypt/verify failures).

### `sources/security/openssl/crypto/crmf/crmf_lib.c`
- **Purpose**: Implements operational CRMF logic: control/regInfo setters/getters, cert template manipulation, PoP creation/verification, encrypted key/cert decryption.
- **Important symbols/configuration**:
  - Macro-generated control helpers: `IMPLEMENT_CRMF_CTRL_FUNC(...)` for regCtrl/regInfo NID-backed attributes.
  - PoP:
    - `OSSL_CRMF_MSG_create_popo(...)`
    - `OSSL_CRMF_MSGS_verify_popo(...)`
    - internal `create_popo_signature(...)`
  - Central keygen consistency check: `OSSL_CRMF_MSG_centralkeygen_requested(...)`.
  - Decryption paths:
    - `OSSL_CRMF_ENCRYPTEDVALUE_decrypt(...)`
    - `OSSL_CRMF_ENCRYPTEDKEY_get1_pkey(...)`
    - `OSSL_CRMF_ENCRYPTEDKEY_get1_encCert(...)`
  - CMS-dependent enveloped-data handling guarded by `OPENSSL_NO_CMS`.
- **Dependencies**: CRMF internal headers/types, ASN.1/X509/EVP/CMS APIs, constant-time helpers, X509 purpose/verification APIs.
- **Integration role**: Main behavioral layer above ASN.1 object model; used by CMP/CRMF workflows for request generation, PoP checking, and key recovery.
- **Risks**:
  - Multiple partially implemented RFC paths (notably POPOSKINPUT authInfo checks and keyEnc/keyAgree PoP verification comments/TODOs).
  - Security-sensitive decryption/signature code; algorithm and parameter validation must remain strict.
  - Purpose override in `X509_STORE` is temporary and restored; failure paths must keep state consistent.
  - Ownership-heavy API (`set0`/`set1`) can cause misuse outside this module.
- **Study notes**:
  - Follow `set0` vs `set1` semantics carefully (commented at top).
  - Map errors raised here to `crmf_err.c` for troubleshooting.
  - CMS and non-CMS branches have materially different trust/decryption flows.

### `sources/security/openssl/crypto/crmf/crmf_local.h`
- **Purpose**: Internal CRMF type definitions, constants, and ASN.1 function declarations shared within the CRMF implementation.
- **Important symbols/configuration**:
  - Struct definitions for `OSSL_CRMF_ENCRYPTEDVALUE`, `ENCRYPTEDKEY`, `CERTTEMPLATE`, `CERTREQUEST`, `MSG`, `POPO*`, `PBMPARAMETER`, etc.
  - `OSSL_CRMF_ENCRYPTEDKEY_ENVELOPEDDATA` discriminator.
  - PBM safety bound: `OSSL_CRMF_PBM_MAX_ITERATION_COUNT 100000`.
  - CMS-conditional fields in unions and feature comments for currently unsupported substitutions.
- **Dependencies**: `internal/crmf.h`, OpenSSL ASN.1/X509/CMS types.
- **Integration role**: Canonical in-module schema tying ASN.1 templates (`crmf_asn.c`) to runtime logic (`crmf_lib.c`, `crmf_pbm.c`).
- **Risks**:
  - Internal-only ABI; structural changes require synchronized ASN.1 template/runtime updates.
  - Some comments encode RFC constraints that runtime may not fully enforce everywhere.
- **Study notes**: Use this header as the type map when reading any CRMF C file; it documents intended semantics and deprecated branches.

### `sources/security/openssl/crypto/crmf/crmf_pbm.c`
- **Purpose**: Implements CRMF PBMParameter creation and PBM MAC computation (password-based MAC flow per CRMF/CMP usage).
- **Important symbols/configuration**:
  - `OSSL_CRMF_pbmp_new(...)`: builds PBMParameter with random salt, OWF alg, iteration count bounds, MAC alg.
  - `OSSL_CRMF_pbm_new(...)`: derives base key via iterative digest over secret+salt, then computes HMAC over message.
  - Enforces iteration range `[100, OSSL_CRMF_PBM_MAX_ITERATION_COUNT]`.
- **Dependencies**: RAND, EVP digest/MAC APIs, ASN.1 integer conversion, PBE mapping (`EVP_PBE_find`), CRMF errors.
- **Integration role**: Supplies cryptographic PBM primitives for CRMF/CMP authentication material.
- **Risks**:
  - Algorithm availability/provider selection (`EVP_MD_fetch`, `EVP_Q_mac`) can fail depending on runtime providers/properties.
  - Iteration misconfiguration rejected hard; upper bound protects against DoS.
  - Sensitive data handling depends on cleanse/free paths (`OPENSSL_cleanse`, `OPENSSL_free`).
- **Study notes**:
  - `pbm_new` currently assumes HMAC after PRF resolution; non-HMAC extension is explicitly noted as possible future generalization.
  - Error path appends MAC algorithm OID text when available, useful for diagnostics.

