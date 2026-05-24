# Research: sources/security/openssl/providers/common/der/der_digests_gen.c.in

Source group: `group-027034-d0df8518774d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/providers/common/der/DIGESTS.asn1`
- Purpose/role: Declares digest-related ASN.1 OIDs used for DER `AlgorithmIdentifier` encoding across providers.
- Key symbols/config + dependencies: Defines `id-sha1`, `id-md2`, `id-md5`, SHA-2/SHA-3/SHAKE/KMAC OIDs; references `hashAlgs` arc (resolved via `NIST.asn1` when processed together).
- Risks + study notes: Includes legacy digests (MD2/MD5) with RFC caveat; correctness depends on pairing with `NIST.asn1` in generation inputs.

### `sources/security/openssl/providers/common/der/DSA.asn1`
- Purpose/role: OID catalog for DSA key/signature identifiers.
- Key symbols/config + dependencies: Defines `id-dsa`, `id-dsa-with-sha1`, and NIST `sigAlgs`-based SHA-2/SHA-3 DSA signature OIDs.
- Risks + study notes: DSA is legacy/deprecated in many profiles; verify runtime policy allows only approved digests where required.

### `sources/security/openssl/providers/common/der/EC.asn1`
- Purpose/role: EC/ECDSA ASN.1 OIDs for public keys, curves, and signature-with-hash identifiers.
- Key symbols/config + dependencies: Defines `id-ecPublicKey`, many X9.62 named curves, ECDSA+SHA1/SHA2 plus SHA3 OIDs under `sigAlgs`.
- Risks + study notes: Contains older binary-field curves likely unused in modern TLS/PKI; ensure generated constants match actual accepted curve policy elsewhere.

### `sources/security/openssl/providers/common/der/ECX.asn1`
- Purpose/role: OIDs for modern Edwards/Montgomery algorithms.
- Key symbols/config + dependencies: `id-X25519`, `id-X448`, `id-Ed25519`, `id-Ed448` under `{1 3 101}`.
- Risks + study notes: Small, low-risk mapping file; critical for SPKI/AlgorithmIdentifier interoperability.

### `sources/security/openssl/providers/common/der/HKDF.asn1`
- Purpose/role: Declares S/MIME HKDF algorithm OIDs.
- Key symbols/config + dependencies: Defines `id-alg-hkdf-with-sha256/384/512` under `id-smime/id-alg`.
- Risks + study notes: Newer (2025 copyright) and narrow in scope; confirm consumers actually reference these constants.

### `sources/security/openssl/providers/common/der/ML_DSA.asn1`
- Purpose/role: OID registry fragment for ML-DSA parameter sets.
- Key symbols/config + dependencies: `id-ml-dsa-44/65/87` under NIST `sigAlgs`.
- Risks + study notes: PQC namespace is evolving; check alignment with object/NID registration tables outside this directory.

### `sources/security/openssl/providers/common/der/NIST.asn1`
- Purpose/role: Shared base arcs (`csor`, `nistAlgorithms`, `hashAlgs`, `sigAlgs`) for other ASN.1 files.
- Key symbols/config + dependencies: Central dependency for digest/signature OID composition in `DIGESTS.asn1` and `RSA.asn1` generation paths.
- Risks + study notes: Any change here fans out widely to generated OID constants.

### `sources/security/openssl/providers/common/der/RSA.asn1`
- Purpose/role: RSA PKCS#1 OID definitions for key types, PSS/OAEP helpers, and signature schemes.
- Key symbols/config + dependencies: Defines `rsaEncryption`, `id-RSASSA-PSS`, `id-mgf1`, classic `*WithRSAEncryption`, SHA-3 PKCS#1 v1.5 OIDs under `sigAlgs`, plus legacy md4/ripemd160/mdc2 entries.
- Risks + study notes: Mixes normative and legacy/deprecation-candidate OIDs; comment flags potential future cleanup.

### `sources/security/openssl/providers/common/der/SLH_DSA.asn1`
- Purpose/role: OIDs for SLH-DSA variants.
- Key symbols/config + dependencies: Defines 12 OIDs (SHA2/SHAKE, `128/192/256`, `s/f`) under `sigAlgs`.
- Risks + study notes: Large variant matrix; easy place for omission/mismatch bugs with NID/type mappings.

### `sources/security/openssl/providers/common/der/SM2.asn1`
- Purpose/role: OIDs for SM2 signature scheme and curve arc.
- Key symbols/config + dependencies: Defines `sm2-with-SM3` and `curveSM2` under `oscca/sm-scheme`.
- Risks + study notes: Region/profile-specific algorithms; ensure build/runtime gating matches compliance needs.

### `sources/security/openssl/providers/common/der/build.info`
- Purpose/role: Build orchestration for generating DER OID C/header artifacts and compiling helper writers.
- Key symbols/config + dependencies: `GENERATE` + `DEPEND` rules invoke `oids_to_c.pm` over `.asn1`; feature gates (`dsa`, `ec`, `ecx`, `sm2`, `ml-dsa`, `slh-dsa`); library placement in `libcommon.a`, `libfips.a`, `libdefault.a`.
- Risks + study notes: Dependency wiring is critical (e.g., files needing `NIST.asn1`); feature-conditional omissions can create link/runtime surprises if callers assume symbols always exist.

### `sources/security/openssl/providers/common/der/der_digests_gen.c.in`
- Purpose/role: Template to emit C definitions for digest OID byte arrays.
- Key symbols/config + dependencies: Includes `prov/der_digests.h`; calls `oids_to_c::process_leaves` on `NIST.asn1` + `DIGESTS.asn1` with `filter_to_C`.
- Risks + study notes: Output correctness entirely depends on parser/generator behavior and leaf detection.

### `sources/security/openssl/providers/common/der/der_dsa_gen.c.in`
- Purpose/role: Template generating DSA OID constants.
- Key symbols/config + dependencies: Includes deprecated internal header and `prov/der_dsa.h`; processes `DSA.asn1`.
- Risks + study notes: DSA deprecation noted; keep internal-only usage assumptions in mind.

### `sources/security/openssl/providers/common/der/der_dsa_key.c`
- Purpose/role: Writes DER `AlgorithmIdentifier` for DSA keys.
- Key symbols/config + dependencies: `ossl_DER_w_algorithmIdentifier_DSA` emits SEQUENCE with `ossl_der_oid_id_dsa`; uses `WPACKET` and `prov/der_dsa.h`.
- Risks + study notes: `dsa` argument is unused in body; no parameters are encoded (“No parameters (yet?)”), so compatibility relies on this assumption.

### `sources/security/openssl/providers/common/der/der_dsa_sig.c`
- Purpose/role: Writes DER `AlgorithmIdentifier` for DSA+digest signatures.
- Key symbols/config + dependencies: `ossl_DER_w_algorithmIdentifier_DSA_with_MD`; `MD_CASE` maps `NID_*` to precompiled OIDs including SHA1/SHA2/SHA3.
- Risks + study notes: Unsupported digest NID returns `0`; callers must handle failure path distinctly from encoding success.

### `sources/security/openssl/providers/common/der/der_ec_gen.c.in`
- Purpose/role: Template generating EC/ECDSA/curve OID constants.
- Key symbols/config + dependencies: Includes `prov/der_ec.h`; processes `EC.asn1`.
- Risks + study notes: Large OID set increases blast radius of parser bugs or symbol naming mismatches.

### `sources/security/openssl/providers/common/der/der_ec_key.c`
- Purpose/role: Writes DER `AlgorithmIdentifier` for EC public keys.
- Key symbols/config + dependencies: `ossl_DER_w_algorithmIdentifier_EC` emits `id_ecPublicKey` only; uses `WPACKET`.
- Risks + study notes: Parameters omitted here; curve identification is expected elsewhere in key structure handling.

### `sources/security/openssl/providers/common/der/der_ec_sig.c`
- Purpose/role: Writes DER `AlgorithmIdentifier` for ECDSA with selected digest.
- Key symbols/config + dependencies: Alias macros normalize naming (`ecdsa_with_SHA*` vs `id_ecdsa_with_*`); maps SHA1/SHA2/SHA3 NIDs.
- Risks + study notes: Naming alias layer is fragile to header symbol changes; unsupported digest returns `0`.

### `sources/security/openssl/providers/common/der/der_ecx_gen.c.in`
- Purpose/role: Template generating ECX/EdDSA OID constants.
- Key symbols/config + dependencies: Includes `prov/der_ecx.h`; processes `ECX.asn1`.
- Risks + study notes: Straightforward generation path, low complexity.

### `sources/security/openssl/providers/common/der/der_ecx_key.c`
- Purpose/role: Provides per-algorithm writers for X25519/X448/Ed25519/Ed448 `AlgorithmIdentifier`.
- Key symbols/config + dependencies: Four functions call common sequence/precompiled-OID write pattern with no parameters.
- Risks + study notes: Repetitive pattern is easy to audit; ensure each key type route calls matching writer.

### `sources/security/openssl/providers/common/der/der_hkdf_gen.c.in`
- Purpose/role: Template generating HKDF OID constants.
- Key symbols/config + dependencies: Includes `prov/der_hkdf.h`; processes `HKDF.asn1`.
- Risks + study notes: New algorithm family support; verify downstream usage exists to avoid dead generated symbols.

### `sources/security/openssl/providers/common/der/der_ml_dsa_gen.c.in`
- Purpose/role: Template generating ML-DSA OID constants.
- Key symbols/config + dependencies: Includes `prov/der_ml_dsa.h`; processes `ML_DSA.asn1`.
- Risks + study notes: PQC integration depends on synchronized OID/NID/object registration outside this template.

### `sources/security/openssl/providers/common/der/der_ml_dsa_key.c`
- Purpose/role: Encodes ML-DSA `AlgorithmIdentifier` and maps prehash digest names to digest OIDs/sizes for PQ-DSA paths.
- Key symbols/config + dependencies: `ossl_DER_w_algorithmIdentifier_ML_DSA`; `ossl_der_oid_pq_dsa_prehash_digest`; relies on `prov/der_ml_dsa.h`, `prov/der_pq_dsa.h`, `prov/der_digests.h`, key name from `ossl_ml_dsa_key_get_name`.
- Risks + study notes: String-based algorithm/digest matching is case-insensitive but exact-name dependent; unsupported names return `0`; size mapping must stay aligned with digest semantics.

### `sources/security/openssl/providers/common/der/der_rsa_gen.c.in`
- Purpose/role: Template generating RSA-related OID constants.
- Key symbols/config + dependencies: Includes `prov/der_rsa.h`; processes `NIST.asn1` + `RSA.asn1`.
- Risks + study notes: Needs both files so `sigAlgs`-based SHA3 RSA OIDs resolve.

### `sources/security/openssl/providers/common/der/der_rsa_key.c`
- Purpose/role: Implements complex DER encoding for RSA `AlgorithmIdentifier` and RSASSA-PSS parameter structures.
- Key symbols/config + dependencies: Static precompiled `AlgorithmIdentifier` blobs for digests/MGF1; `DER_w_MaskGenAlgorithm`; `ossl_DER_w_RSASSA_PSS_params`; `ossl_DER_w_algorithmIdentifier_RSA_PSS`; depends on RSA PSS helper APIs and digest OID macros.
- Risks + study notes: High-sensitivity logic (defaults, optional field omission, trailer/salt validation); unsupported NIDs fail hard (`0`), and behavior depends on restricted vs unrestricted PSS params.

### `sources/security/openssl/providers/common/der/der_rsa_sig.c`
- Purpose/role: Encodes `AlgorithmIdentifier` for `mdWithRSAEncryption` signatures.
- Key symbols/config + dependencies: `ossl_DER_w_algorithmIdentifier_MDWithRSAEncryption`; maps many digest NIDs to OIDs (legacy non-FIPS entries under `#ifndef FIPS_MODULE`); writes explicit NULL params.
- Risks + study notes: Unknown digest returns `-1` (not `0`), which is a notable API contract difference for callers.

### `sources/security/openssl/providers/common/der/der_slh_dsa_gen.c.in`
- Purpose/role: Template generating SLH-DSA OID constants.
- Key symbols/config + dependencies: Includes `prov/der_slh_dsa.h`; processes `SLH_DSA.asn1`.
- Risks + study notes: Variant-rich file; keep generation and key-type dispatch synchronized.

### `sources/security/openssl/providers/common/der/der_slh_dsa_key.c`
- Purpose/role: Encodes SLH-DSA `AlgorithmIdentifier` from key type NID.
- Key symbols/config + dependencies: `ossl_DER_w_algorithmIdentifier_SLH_DSA`; `CASE_OID` macro maps each `NID_SLH_DSA_*` to generated OID bytes.
- Risks + study notes: Exhaustive switch is clear but brittle to future variant additions; default failure on unknown NID.

### `sources/security/openssl/providers/common/der/der_sm2_gen.c.in`
- Purpose/role: Template generating SM2 OID constants.
- Key symbols/config + dependencies: Includes `prov/der_sm2.h`; processes `SM2.asn1`.
- Risks + study notes: Minimal surface; correctness tied to ASN.1 names and parser.

### `sources/security/openssl/providers/common/der/der_sm2_key.c`
- Purpose/role: Writes SM2 key `AlgorithmIdentifier`.
- Key symbols/config + dependencies: `ossl_DER_w_algorithmIdentifier_SM2` emits `id_ecPublicKey` OID (not a dedicated SM2 key OID), includes both `der_ec.h` and `der_sm2.h`.
- Risks + study notes: Comment notes this equivalence explicitly; behavior depends on curve/params elsewhere to distinguish SM2 context.

### `sources/security/openssl/providers/common/der/der_sm2_sig.c`
- Purpose/role: Writes SM2 signature `AlgorithmIdentifier`.
- Key symbols/config + dependencies: Alias `ossl_der_oid_id_sm2_with_sm3`; only supports `NID_sm3` in switch.
- Risks + study notes: Intentionally strict mapping; any alternate digest use with SM2 will fail encoding.

### `sources/security/openssl/providers/common/der/der_wrap_gen.c.in`
- Purpose/role: Template generating key-wrap algorithm OID constants.
- Key symbols/config + dependencies: Includes `prov/der_wrap.h`; processes `wrap.asn1`.
- Risks + study notes: Simple generation stage; downstream selection logic lives elsewhere.

### `sources/security/openssl/providers/common/der/oids_to_c.pm`
- Purpose/role: Perl generator module parsing ASN.1 OID definitions and emitting C/H fragments.
- Key symbols/config + dependencies: Regex-based extraction of `OBJECT IDENTIFIER ::= { ... }`; uses `OpenSSL::OID` (`register_oid`, `encode_oid`, `registered_oid_leaves`); `filter_to_H` and `filter_to_C`; `process_leaves` preserves input order and emits only leaves.
- Risks + study notes: Parser is regex-driven (not full ASN.1 parser), so formatting deviations may break extraction; enforces OID size <=127 bytes in C output.

### `sources/security/openssl/providers/common/der/wrap.asn1`
- Purpose/role: OID definitions for key wrap algorithms (CMS 3DES wrap and AES key wrap).
- Key symbols/config + dependencies: Defines `id-alg-CMS3DESwrap`, base `aes` arc, and `id-aes128/192/256-wrap`.
- Risks + study notes: Mixed RFC references in comments; verify naming/spec linkage when auditing interoperability.

