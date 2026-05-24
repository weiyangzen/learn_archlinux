# Research: sources/security/openssl/providers/implementations/keymgmt/mac_legacy_kmgmt.inc.in

Source group: `group-027052-cfe4ce44995c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/providers/implementations/keymgmt/build.info`
- **Purpose:** Build wiring for keymgmt implementations across default/FIPS/template provider libraries.
- **Important symbols/config:** Per-algorithm `*_GOAL` targets (`DH_GOAL`, `ECX_GOAL`, `ML_KEM_GOAL`, etc.) make provider routing granular; `IF[{- !$disabled{...} -}]` gates compile by config options.
- **Dependencies:** Binds source files (e.g., `dh_kmgmt.c`, `ml_kem_kmgmt.c`) to `../../libdefault.a` and `../../libfips.a`; `ml_kem_kmgmt.o` depends on `prov/der_hkdf.h`.
- **Integration role:** Central manifest controlling which keymgmt modules are built and where they land.
- **Risks:** Mis-gated options or wrong goal assignment can silently drop algorithms from one provider or break FIPS/default parity.
- **Study notes:** Note `ECX` optional `S390X_EC_ASM` define path and PQC additions (`ml-dsa`, `ml-kem`, `slh-dsa`, hybrid TLS ML-KEM).

## FILE: `sources/security/openssl/providers/implementations/keymgmt/dh_kmgmt.c`
- **Purpose:** Provider keymgmt for DH and DHX: create/load/free, import/export, params, validation, generation, dispatch tables.
- **Important symbols/config:** `DH_POSSIBLE_SELECTIONS`, `struct dh_gen_ctx`, dual init paths (`dh_gen_init` vs `dhx_gen_init`), FIPS-dependent defaults in `dh_gen_type_name2id_w_default`.
- **Dependencies:** Heavy use of internal DH/FFC helpers (`ossl_dh_*`, `ossl_ffc_*`), provider runtime guard `ossl_prov_is_running()`, generated decoder include `dh_kmgmt.inc`.
- **Integration role:** EVP/provider bridge for DH key material lifecycle and param negotiation via `OSSL_PARAM`.
- **Risks:** Legacy-object cross-boundary path (default provider only) is sensitive; selection semantics are strict (domain params required for meaningful import/export); FIPS/non-FIPS generation behavior differs.
- **Study notes:** Follow `dh_gen()` branch logic (named group vs generated params) and pairwise checks (`ossl_dh_check_pairwise`, FIPS self-test state transitions).

## FILE: `sources/security/openssl/providers/implementations/keymgmt/dh_kmgmt.inc.in`
- **Purpose:** Template generating OSSL_PARAM decoder structs/functions for DH keymgmt.
- **Important symbols/config:** `produce_param_decoder(...)` calls for `dh_get_params`, `dh_set_params`, `dhx_gen_set_params`, `dh_gen_set_params`; explicit `"invalid param"` entries enforce mode-specific parameter rejection.
- **Dependencies:** Perl template engine + `OpenSSL::paramnames`.
- **Integration role:** Produces `dh_kmgmt.inc` consumed by `dh_kmgmt.c` for typed parameter extraction.
- **Risks:** Decoder schema drift from C structs/lists can cause subtle runtime param handling bugs.
- **Study notes:** DH vs DHX generator parameter policy is encoded here (e.g., DHX accepts `qbits/digest`; DH does not).

## FILE: `sources/security/openssl/providers/implementations/keymgmt/dsa_kmgmt.c`
- **Purpose:** DSA keymgmt implementation: key create/import/export/validate/generate and provider dispatch.
- **Important symbols/config:** `DSA_POSSIBLE_SELECTIONS`, `struct dsa_gen_ctx`, `dsatype2id` mapping of generation types, FIPS indicator plumbing (`OSSL_FIPS_IND_*`).
- **Dependencies:** `ossl_dsa_*`, `ossl_ffc_*`, generated `dsa_kmgmt.inc`, provider common + securitycheck helpers.
- **Integration role:** Exposes DSA key lifecycle and generation controls to EVP/provider framework.
- **Risks:** FIPS constraints (DSA signing unapproved) alter keygen path; legacy-object adoption only in default provider; generation type bounds are critical.
- **Study notes:** Compare `dsa_gen_set_params` with DH equivalent; DSA includes gen get/set FIPS indicator params not present in DH.

## FILE: `sources/security/openssl/providers/implementations/keymgmt/dsa_kmgmt.inc.in`
- **Purpose:** Generates DSA parameter decoders for get/gen-set/gen-get flows.
- **Important symbols/config:** Decoders for `dsa_get_params`, `dsa_gen_set_params`, and FIPS indicator readback `dsa_gen_get_params`.
- **Dependencies:** `produce_param_decoder` template mechanism.
- **Integration role:** Type-safe OSSL_PARAM decoding used by `dsa_kmgmt.c`.
- **Risks:** Incorrect fips-tagged field definitions could break indicator behavior or compliance signaling.
- **Study notes:** Useful map of accepted generation knobs (`type`, `pbits`, `qbits`, `digest`, seed/index params).

## FILE: `sources/security/openssl/providers/implementations/keymgmt/ec_kmgmt.c`
- **Purpose:** Core EC/SM2 keymgmt: import/export/get/set/validate/generate/dup for ECDH/ECDSA and SM2 variants.
- **Important symbols/config:** `EC_POSSIBLE_SELECTIONS`, `SM2_DEFAULT_MD`, operation routing (`ec_query_operation_name`, SM2-specific query names), `struct ec_gen_ctx` with full explicit-curve parameter support.
- **Dependencies:** EC internals (`ossl_ec_*`, `EC_KEY_*`, `EC_GROUP_*`), generated `ec_kmgmt_imexport.inc`, provider/FIPS/securitycheck helpers, optional SM2 + EC2M compile gates.
- **Integration role:** Primary EVP-provider key management layer for classical EC and SM2 algorithms.
- **Risks:** Strict selection rules (domain params mandatory for import/export combos), many mutable params (encoding/point format/group checks), and explicit-curve handling increase complexity; FIPS key checks/pairwise tests alter behavior.
- **Study notes:** Key paths to trace: `common_import`, `ec_export`, `common_get_params`, `ec_gen_set_group_from_params`, and SM2-only validation differences.

## FILE: `sources/security/openssl/providers/implementations/keymgmt/ec_kmgmt_imexport.inc`
- **Purpose:** Pre-generated lookup table of all EC import/export parameter-set combinations.
- **Important symbols/config:** `ec_types[]` indexed by bitmask-like selector assembled in `ec_imexport_types()`.
- **Dependencies:** Macros from `ec_kmgmt.c` (`EC_IMEXPORTABLE_*`).
- **Integration role:** Avoids runtime conditional array building; provides deterministic param schemas for each selection combination.
- **Risks:** Any mismatch between selector math and table ordering breaks import/export type advertisement.
- **Study notes:** Index bits correspond to private/public/domain/other params flags.

## FILE: `sources/security/openssl/providers/implementations/keymgmt/ecx_kmgmt.c`
- **Purpose:** Keymgmt for X25519/X448/Ed25519/Ed448, including generation, import/export, validation, and optional s390x accelerated keygen.
- **Important symbols/config:** `struct ecx_gen_ctx`, `ECX_POSSIBLE_SELECTIONS`, `ecx_gen_set_params` (`group`, `kdfpropq`, `DHKEM_IKM`), FIPS pairwise test logic for EdDSA.
- **Dependencies:** `crypto/ecx.h`, provider ECX helpers (`ossl_ecx_*`, `ossl_ed*`, `ossl_x*`), generated decoder include `ecx_kmgmt.inc`, optional `S390X_EC_ASM`.
- **Integration role:** EVP-provider bridge for modern Curve25519/448 key exchange and EdDSA signing key types.
- **Risks:** Algorithm/keylen mismatch checks are critical; FIPS/non-FIPS validation differs; `set_params` for encoded public key clears private key (intentional mutation behavior).
- **Study notes:** Distinguish generic `ecx_gen()` from s390x specialized branches and from EdDSA FIPS PCT wrapper behavior.

## FILE: `sources/security/openssl/providers/implementations/keymgmt/ecx_kmgmt.inc.in`
- **Purpose:** Template for ECX/ED parameter decoders (import/export/get/set/gen-set).
- **Important symbols/config:** Separate decoders for ECX (`encpub`, FIPS indicator) vs ED (`mandatory digest`), plus gen params (`group`, `properties`, `ikm`).
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Supplies typed decode helpers used throughout `ecx_kmgmt.c`.
- **Risks:** Wrong octet/string typing would corrupt raw-key handling paths.
- **Study notes:** Shows that only X25519/X448 meaningfully accept group-name checks during gen-set.

## FILE: `sources/security/openssl/providers/implementations/keymgmt/kdf_legacy_kmgmt.c`
- **Purpose:** Dummy keymgmt wrapper for legacy EVP_PKEY-based KDF workflows.
- **Important symbols/config:** `KDF_DATA` refcounted object (`ossl_kdf_data_new/free/up_ref`), minimal dispatch (`NEW`, `FREE`, `HAS`).
- **Dependencies:** Provider runtime checks, `prov/kdfexchange.h`.
- **Integration role:** Compatibility shim for old KDF derive flow where no real key material exists.
- **Risks:** Easy to misuse as “real key manager”; intentionally does almost nothing.
- **Study notes:** `kdf_has()` always returns 1; lifecycle correctness is mostly refcount/state guarding.

## FILE: `sources/security/openssl/providers/implementations/keymgmt/lms_kmgmt.c`
- **Purpose:** LMS public-key oriented keymgmt: new/free/has/match/validate/import/export/get params/load.
- **Important symbols/config:** `LMS_POSSIBLE_SELECTIONS` only public key; decoder include `lms_kmgmt.inc`; empty mandatory digest string in get-params for legacy digest-sign API compatibility.
- **Dependencies:** `crypto/lms.h` helpers (`ossl_lms_key_*`), provider common.
- **Integration role:** Integrates LMS key objects with provider OSSL_PARAM interfaces.
- **Risks:** Limited selection model may surprise callers expecting private-key paths; correctness depends on encoded public key parse/length validity.
- **Study notes:** Focus on `ossl_lms_pubkey_from_params` and `ossl_lms_key_valid` boundaries.

## FILE: `sources/security/openssl/providers/implementations/keymgmt/lms_kmgmt.inc.in`
- **Purpose:** Generates LMS decoders for import and get-params.
- **Important symbols/config:** Supports `PUB_KEY` import and gettable `BITS/SECURITY_BITS/MAX_SIZE/MANDATORY_DIGEST/PUB_KEY`.
- **Dependencies:** Paramname template generator.
- **Integration role:** Typed OSSL_PARAM decode layer for LMS module.
- **Risks:** Small schema, but type mismatch would directly break public key ingestion.
- **Study notes:** Confirms LMS module is intentionally public-key centric.

## FILE: `sources/security/openssl/providers/implementations/keymgmt/mac_legacy_kmgmt.c`
- **Purpose:** Legacy MAC/CMAC keymgmt supporting old EVP_PKEY-style MAC signature flows.
- **Important symbols/config:** `MAC_KEY` refcounted object, `struct mac_gen_ctx`, dual variants (generic MAC vs CMAC with cipher requirement), generated include `mac_legacy_kmgmt.inc`.
- **Dependencies:** `prov/macsignature.h`, cipher loader helpers (`ossl_prov_cipher_*`), secure heap usage for key bytes.
- **Integration role:** Backward-compatibility key container and pseudo-generation path for MAC keys.
- **Risks:** “Generation” is key copy from ctx (not random keygen); sensitive memory lifecycle must stay secure-clear; CMAC requires valid cipher+properties.
- **Study notes:** `mac_gen()` comment explains compatibility hack; track import/set/gen param differences between MAC and CMAC.

## FILE: `sources/security/openssl/providers/implementations/keymgmt/mac_legacy_kmgmt.inc.in`
- **Purpose:** Produces decoders for MAC/CMAC import/get/set/gen-set parameters.
- **Important symbols/config:** MAC handles `PRIV_KEY` + optional `PROPERTIES`; CMAC adds required `CIPHER`.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Shared typed parameter parsing backend for `mac_legacy_kmgmt.c`.
- **Risks:** Decoder mismatch could let CMAC run without proper cipher metadata.
- **Study notes:** Useful quick matrix of accepted params across operation types.

## FILE: `sources/security/openssl/providers/implementations/keymgmt/ml_dsa_kmgmt.c`
- **Purpose:** ML-DSA (44/65/87) keymgmt: create/dup/import/export/get params/validate/gen with FIPS pairwise tests.
- **Important symbols/config:** `ossl_prov_ml_dsa_new`, `struct ml_dsa_gen_ctx`, key flags `RETAIN_SEED`/`PREFER_SEED`, non-FIPS `load` behavior for deferred key material completion.
- **Dependencies:** `crypto/ml_dsa.h`, provider `prov/ml_dsa.h`, self-test/fips APIs, generated decoders via `ml_dsa_kmgmt.inc`.
- **Integration role:** PQ signature key manager exposing multiple ML-DSA parameter sets via macro-generated dispatch tables.
- **Risks:** Seed/private/public precedence logic is nuanced; explicit pubkey mismatch with derived private material triggers reset; FIPS import/gen PCT failures force error state.
- **Study notes:** Study `ml_dsa_key_fromdata()` decision tree and `MAKE_KEYMGMT_FUNCTIONS(44/65/87)` variant wiring.

## FILE: `sources/security/openssl/providers/implementations/keymgmt/ml_dsa_kmgmt.inc.in`
- **Purpose:** Generates ML-DSA decoders for import/export/get/gen-set parameters.
- **Important symbols/config:** Supports seed/pub/priv/properties on import; exposes mandatory digest + security metrics in get-params.
- **Dependencies:** Template generation.
- **Integration role:** Parameter schema contract for ML-DSA keymgmt APIs.
- **Risks:** Length/type validation in C relies on these decoded fields being accurate.
- **Study notes:** Clear map of what can be externally transported (`seed`, `privkey`, `pubkey`).

## FILE: `sources/security/openssl/providers/implementations/keymgmt/ml_kem_kmgmt.c`
- **Purpose:** ML-KEM (512/768/1024) keymgmt including keygen, import/export, get/set params, validation, and FIPS/non-FIPS load behavior.
- **Important symbols/config:** `PROV_ML_KEM_GEN_CTX`, `minimal_selection`, provider flags (`RETAIN_SEED`, `PREFER_SEED`, `RANDOM_PCT`/`FIXED_PCT`), `ml_kem_pairwise_test`, macro `DECLARE_VARIANT(bits)`.
- **Dependencies:** `crypto/ml_kem.h`, DER HKDF/CMS helpers (`prov/der_hkdf.h`, `prov/der_wrap.h`), self-test/FIPS hooks, generated `ml_kem_kmgmt.inc`.
- **Integration role:** PQ KEM key manager and metadata surface (including CMS KEMRI KDF algorithm encoding).
- **Risks:** Seed/private/public reconciliation logic is complex; key mutation intentionally restricted in `set_params`; pairwise tests and provider flags materially affect acceptance of imported keys.
- **Study notes:** Follow `ml_kem_key_fromdata()` and non-FIPS `ml_kem_load()` for deferred key completion and consistency checks (`check_seed`, `check_prvenc`).

## FILE: `sources/security/openssl/providers/implementations/keymgmt/ml_kem_kmgmt.inc.in`
- **Purpose:** Template for ML-KEM parameter decoders.
- **Important symbols/config:** Decoders for import/export/get/set/gen-set, including CMS fields (`CMS_RI_TYPE`, `CMS_KEMRI_KDF_ALGORITHM`) and encoded public key setter.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Declares accepted OSSL_PARAM interface surface for ML-KEM module.
- **Risks:** Any decoder schema mismatch would destabilize strict key-length/type validation paths.
- **Study notes:** Confirms all transport forms used by C logic: seed, raw private/public, encoded public, property query.

