# Research: sources/security/openssl/providers/implementations/keymgmt/template_kmgmt.inc.in

Source group: `group-027053-18995b110754`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/providers/implementations/keymgmt/mlx_kmgmt.c`
- **Purpose:** Implements provider-side `OSSL_KEYMGMT` for hybrid ML-KEM + classical key pairs (EC P-256/P-384, X25519/X448, optional SM2), including new/free, gen, import/export, params, match, dup.
- **Important symbols/configuration:** `hybrid_vtable[]` defines per-variant algorithm pairing, key lengths, slot placement, and ML-KEM variant; `minimal_selection` requires domain params + private key for generation paths; `DECLARE_DISPATCH(...)` emits per-variant dispatch tables.
- **Dependencies:** Uses EVP provider APIs (`EVP_PKEY_fromdata`, `EVP_PKEY_export`, `EVP_PKEY_Q_keygen`, `EVP_PKEY_dup`), MLX helpers from `prov/mlx_kem.h`, and generated decoders from `mlx_kmgmt.inc`.
- **Integration role:** Bridges OpenSSL keymgmt selection/param model to two underlying component keys (`mkey`, `xkey`), with concatenated hybrid public/private encodings and slot-aware split/merge logic (`load_slot`, `export_sub`).
- **Risks/edge cases:** Offset/length arithmetic is subtle; wrong slot math would corrupt imported/exported composite keys. Partial dup is intentionally unsupported. Key mutation is rejected after material exists. Selection gating is strict and can fail unexpectedly if callers request only unsupported subsets.
- **Study notes:** Good reference for composing multiple EVP subkeys under one keymgmt object, secure-heap handling of private export, and selection-driven behavior in provider APIs.

## `sources/security/openssl/providers/implementations/keymgmt/mlx_kmgmt.inc.in`
- **Purpose:** Template that generates decoder structs/helpers for MLX keymgmt parameter parsing.
- **Important symbols/configuration:** `produce_param_decoder(...)` emits decoders for:
  - `ml_kem_import_export` (`PUB_KEY`, `PRIV_KEY`)
  - `mlx_get_params` (`BITS`, `SECURITY_BITS`, `MAX_SIZE`, `SECURITY_CATEGORY`, encoded pub, priv)
  - `mlx_set_params` (encoded pub, properties)
  - `mlx_gen_set_params` (properties)
- **Dependencies:** Perl-side `OpenSSL::paramnames` codegen pipeline.
- **Integration role:** Keeps C code cleaner and type-safe by centralizing param locate/type checks.
- **Risks:** Decoder schema drift vs C expectations causes runtime param parse failures.
- **Study notes:** This `.inc.in` pattern is reused widely in provider keymgmt sources.

## `sources/security/openssl/providers/implementations/keymgmt/rsa_kmgmt.c`
- **Purpose:** Core provider keymgmt for both RSA and RSA-PSS key types: lifecycle, import/export, generation, validation, params, load/dup.
- **Important symbols/configuration:** `RSA_POSSIBLE_SELECTIONS`; `rsa_newdata_ex`/`rsapss_newdata_ex`; `pss_params_fromdata`; generation context `rsa_gen_ctx` with `nbits`, `primes`, `pub_exp`, optional PSS restrictions, optional ACVP params (FIPS builds).
- **Dependencies:** Internal RSA backends (`ossl_rsa_fromdata`, `ossl_rsa_todata`, validators, keygen), BN/RSA APIs, provider dispatch API, FIPS conditionals.
- **Integration role:** Exposes unified keymgmt surface for two RSA subtypes while enforcing subtype semantics (e.g., PSS restrictions only valid for PSS keys); dispatches separate function tables for RSA vs RSA-PSS.
- **Risks/edge cases:**  
  - Legacy-object import is provider-boundary-sensitive and only allowed in non-FIPS/default-provider context.  
  - Selection semantics in `match`/`dup` can surprise callers (e.g., dup requires keypair selection).  
  - Large parameter surface (multi-prime, PSS attrs) increases misuse risk if callers send inconsistent sets.
- **Study notes:** Strong exemplar of full-featured keymgmt implementation with subtype policy enforcement and FIPS/non-FIPS divergence.

## `sources/security/openssl/providers/implementations/keymgmt/slh_dsa_kmgmt.c`
- **Purpose:** Provider keymgmt for SLH-DSA families (SHA2/SHAKE, 128/192/256, s/f variants), including import/export, generation, validation, params, load/dup.
- **Important symbols/configuration:** `slh_dsa_gen_ctx` (`propq`, optional seed entropy), `slh_dsa_self_check`, FIPS-only `slh_dsa_fips140_pairwise_test`, and `MAKE_KEYMGMT_FUNCTIONS` macro to instantiate per-algorithm dispatch tables.
- **Dependencies:** `crypto/slh_dsa.h` key/hash context APIs, generated param decoders (`slh_dsa_kmgmt.inc`), provider/FIPS self-test plumbing.
- **Integration role:** Adapts SLH-DSA internal key object to keymgmt contract; generation path supports deterministic/test seed input via `OSSL_PKEY_PARAM_SLH_DSA_SEED`; FIPS path performs post-keygen sign/verify pairwise consistency test.
- **Risks/edge cases:** Seed parameter can reduce entropy quality if misused outside test workflows. Private key getter length includes embedded public key (noted in code), so callers must not assume standalone-secret length semantics.
- **Study notes:** Useful reference for PQ signature keymgmt plus FIPS pairwise-test integration via self-test callbacks.

## `sources/security/openssl/providers/implementations/keymgmt/slh_dsa_kmgmt.inc.in`
- **Purpose:** Codegen template for SLH-DSA param decoders.
- **Important symbols/configuration:** Decoders for `slh_dsa_import` (pub/priv), `slh_dsa_get_params` (bits/secbits/maxsize/seccat/mandatory digest/pub/priv), and `slh_dsa_gen_set_params` (properties + seed).
- **Dependencies:** `OpenSSL::paramnames` code generation.
- **Integration role:** Defines the accepted parameter contract used directly by `slh_dsa_kmgmt.c`.
- **Risks:** Any mismatch between decoder schema and caller expectations will break import/gen param handling.
- **Study notes:** Explicitly shows SLH-DSA-specific extension param (`OSSL_PKEY_PARAM_SLH_DSA_SEED`).

## `sources/security/openssl/providers/implementations/keymgmt/template_kmgmt.c`
- **Purpose:** Scaffold/template for implementing a new keymgmt algorithm in providers; includes full dispatch wiring and placeholder logic.
- **Important symbols/configuration:** Stubbed methods for all major keymgmt operations (`new/free/has/match/import/export/get/set/gen/dup`), `template_gen_ctx`, debug helper gated by `NDEBUG`/`OPENSSL_NO_STDIO`.
- **Dependencies:** Generic provider APIs (`OSSL_PARAM_BLD`, dispatch, param decoders from `template_kmgmt.inc`).
- **Integration role:** Educational/boilerplate starting point, not production logic.
- **Risks/edge cases:** As-is, operations are mostly placeholders (e.g., no real key material handling, zeroed metadata), so using it without completing TODOs would be functionally incorrect and potentially unsafe.
- **Study notes:** Good checklist of required keymgmt hooks and selection handling patterns for new algorithm bring-up.

## `sources/security/openssl/providers/implementations/keymgmt/template_kmgmt.inc.in`
- **Purpose:** Template-generated decoder definitions for the scaffold keymgmt file.
- **Important symbols/configuration:** Decoders for key import types (`PUB_KEY`, `PRIV_KEY`), get params (`BITS`, `SECURITY_BITS`, `MAX_SIZE`, `SECURITY_CATEGORY`, encoded public key), set params (encoded public key), and gen set params (`GROUP_NAME`).
- **Dependencies:** `OpenSSL::paramnames` codegen macros.
- **Integration role:** Supplies typed param parsing lists consumed by template stubs.
- **Risks:** Minimal by itself; main risk is downstream template users forgetting to align real logic with decoder contracts.
- **Study notes:** Demonstrates the standard `.inc.in` pattern for defining per-algorithm param ABI before filling implementation logic.

