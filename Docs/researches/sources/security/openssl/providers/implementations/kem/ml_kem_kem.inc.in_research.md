# Research: sources/security/openssl/providers/implementations/kem/ml_kem_kem.inc.in

Source group: `group-027051-e96fc2d8a583`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/providers/implementations/kem/build.info`
- **Purpose:** Build wiring for provider KEM implementations, with per-algorithm GOAL targets so each KEM can be routed to specific provider libs.
- **Important symbols/config:** `$RSA_KEM_GOAL`, `$EC_KEM_GOAL`, `$ML_KEM_GOAL`, `$TLS_ML_KEM_HYBRID_GOAL`, `$TEMPLATE_KEM_GOAL`; conditional inclusion via `disabled{ec}`, `disabled{ecx}`, `disabled{'ml-kem'}`.
- **Dependencies:** OpenSSL build system conditionals and provider static libs (`libdefault.a`, `libfips.a`, `libtemplate.a`).
- **Integration role:** Controls which KEM C files are compiled into default/FIPS/template providers; gates ECX and MLX hybrid support by feature flags.
- **Risks:** Misconfigured disable flags can silently drop KEM implementations; provider target mapping affects FIPS availability/compliance surface.
- **Study notes:** Start here to understand why a KEM appears (or not) in a provider at runtime.

## `sources/security/openssl/providers/implementations/kem/ec_kem.c`
- **Purpose:** RFC 9180 DHKEM over classic EC curves (P-256/P-384/P-521), including authenticated modes.
- **Important symbols/config:** `PROV_EC_CTX`; `eckem_*` init/encap/decap APIs; `ossl_ec_dhkem_derive_private`; mode mapping via `ossl_eckem_modename2id`; `OSSL_KEM_PARAM_IKME` seed override and `OSSL_KEM_PARAM_OPERATION`.
- **Dependencies:** EC low-level APIs, HPKE helpers (`ossl_hpke_labeled_extract/expand`), KDF (`HKDF`), RAND, provider core dispatch.
- **Integration role:** Exposes `ossl_ec_asym_kem_functions` for provider KEM dispatch; shared util flow with generated param decoder from `ec_kem.inc`.
- **Risks:** Mixed return conventions (`0` fail vs `-2` unsupported/mode issues); sensitive material handling relies on explicit cleanse paths; strict curve/public-key validation is critical to avoid invalid-curve/subgroup issues.
- **Study notes:** Trace `eckem_init -> dhkem_encap/decap -> derive_secret` to understand exact HPKE context construction (`kemctx`) and auth-mode second-DH behavior.

## `sources/security/openssl/providers/implementations/kem/ec_kem.inc.in`
- **Purpose:** Template to generate decoder helpers for EC KEM context params.
- **Important symbols/config:** `produce_param_decoder('eckem_set_ctx_params', ...)` for `OSSL_KEM_PARAM_OPERATION` and `OSSL_KEM_PARAM_IKME`.
- **Dependencies:** OpenSSL Perl build tooling (`OpenSSL::paramnames`).
- **Integration role:** Produces `ec_kem.inc` consumed by `ec_kem.c` for structured OSSL_PARAM parsing.
- **Risks:** Decoder schema drift vs C expectations can break param handling subtly.
- **Study notes:** Useful when adding/removing KEM params; update here and C handler together.

## `sources/security/openssl/providers/implementations/kem/ecx_kem.c`
- **Purpose:** RFC 9180 DHKEM over ECX (X25519/X448), including authenticated variants.
- **Important symbols/config:** `PROV_ECX_CTX`; `get_kem_info`; `ossl_ecx_dhkem_derive_private`; `ecxkem_*` dispatch handlers; mode parsing via `ossl_eckem_modename2id`.
- **Dependencies:** Internal ECX key APIs (`ossl_ecx_*`), HPKE/KDF helpers, RAND, provider dispatch.
- **Integration role:** Registers `ossl_ecx_asym_kem_functions`; parallel implementation to `ec_kem.c` but with ECX key material formats/derivation.
- **Risks:** Direct struct-field usage (`ecx->type`, `keylen`, `pubkey`) couples tightly to internal ECX layout; output placement and shared-secret concat ordering must stay exactly consistent with peer side.
- **Study notes:** Compare `derive_secret` and `dhkem_*` flows with EC version to understand what is shared semantics vs ECX-specific mechanics.

## `sources/security/openssl/providers/implementations/kem/ecx_kem.inc.in`
- **Purpose:** Param-decoder template for ECX KEM context setup.
- **Important symbols/config:** `produce_param_decoder('ecxkem_set_ctx_params', ...)` for operation mode and `ikmE`.
- **Dependencies:** OpenSSL paramname codegen tooling.
- **Integration role:** Generates `ecx_kem.inc` used by `ecx_kem_set_ctx_params`.
- **Risks:** Any mismatch with runtime expectations can make mode/seed settings no-op or fail.
- **Study notes:** Mirrors EC template; review both together when changing shared KEM param interface.

## `sources/security/openssl/providers/implementations/kem/kem_util.c`
- **Purpose:** Small utility mapping KEM operation string names to internal mode IDs.
- **Important symbols/config:** `eckem_modename_id_map`; `ossl_eckem_modename2id`; currently only `KEM_MODE_DHKEM`.
- **Dependencies:** `OSSL_KEM_PARAM_OPERATION_DHKEM` constant and `OPENSSL_strcasecmp`.
- **Integration role:** Shared by EC and ECX KEM implementations for textual operation parameter parsing.
- **Risks:** Single-mode map means unknown/future names resolve to `KEM_MODE_UNDEFINED`; callers must treat that as error (they do).
- **Study notes:** Extension point for future KEM operation modes.

## `sources/security/openssl/providers/implementations/kem/ml_kem_kem.c`
- **Purpose:** Provider-side ML-KEM encapsulation/decapsulation wrapper (post-quantum KEM), with optional deterministic encapsulation seed input.
- **Important symbols/config:** `PROV_ML_KEM_CTX`; `ml_kem_set_ctx_params` handling `OSSL_KEM_PARAM_IKME`; one-shot entropy semantics; FIPS deferred self-test hook under `FIPS_MODULE`.
- **Dependencies:** `crypto/ml_kem.h` primitives (`ossl_ml_kem_encap_rand/seed`, `ossl_ml_kem_decap`), provider runtime checks, generated `ml_kem_kem.inc`.
- **Integration role:** Exposes `ossl_ml_kem_asym_kem_functions` to default/FIPS providers per `build.info`.
- **Risks:** Context holds raw `key` pointer without refcount in this layer (lifetime assumed external); seed length must exactly match `ML_KEM_RANDOM_BYTES`; cleanup correctness is security-sensitive.
- **Study notes:** Important behavioral detail: explicit `ikmE` is consumed once and then cleared to avoid accidental reuse across multiple encapsulations.

## `sources/security/openssl/providers/implementations/kem/ml_kem_kem.inc.in`
- **Purpose:** Param-decoder template for ML-KEM context params.
- **Important symbols/config:** Decoder exposes only `OSSL_KEM_PARAM_IKME`.
- **Dependencies:** Perl param decoder generator.
- **Integration role:** Generates include consumed by `ml_kem_set_ctx_params`.
- **Risks:** Minimal schema means operation selection is not configurable here; only entropy injection path is parameterized.
- **Study notes:** Good reference for smallest possible KEM param surface.

## `sources/security/openssl/providers/implementations/kem/mlx_kem.c`
- **Purpose:** Hybrid TLS-oriented KEM combining ML-KEM with ECDHE-style component (`MLX_KEY` abstraction).
- **Important symbols/config:** `PROV_MLX_KEM_CTX`; `mlx_kem_encapsulate/decapsulate`; `ml_kem_slot` controls packing order of ML-KEM vs ECDHE fragments in ciphertext/shared-secret buffers.
- **Dependencies:** EVP high-level APIs (`encapsulate`, `decapsulate`, `keygen`, `derive`), `prov/mlx_kem.h`, provider context.
- **Integration role:** Exposes `ossl_mlx_kem_asym_kem_functions`; built only when both ML-KEM and EC support are enabled.
- **Risks:** Buffer slicing/index arithmetic is easy to get wrong; relies on strict size invariants and matching slot logic on both sides; currently ignores settable params (`mlx_kem_set_ctx_params` no-op).
- **Study notes:** Read alongside `prov/mlx_kem.h` to understand key composition and why ciphertext/shared-secret are concatenated in slot-dependent order.

## `sources/security/openssl/providers/implementations/kem/rsa_kem.c`
- **Purpose:** RSA KEM provider implementation for RSASVE (SP800-56B rev2 generate/recover operations).
- **Important symbols/config:** `PROV_RSA_CTX`; operation map (`KEM_OP_RSASVE`); `rsasve_generate` and `rsasve_recover`; FIPS indicator get/set params via generated decoder.
- **Dependencies:** Low-level RSA APIs (`RSA_public_encrypt`, `RSA_private_decrypt`, `RSA_size`), BN secure random range generation, FIPS indicator/security-check helpers.
- **Integration role:** Dispatch table `ossl_rsa_asym_kem_functions` integrates RSA KEM into provider KEM framework, including dup/get/set ctx param hooks.
- **Risks:** Uses deprecated low-level RSA internals (intentional internal use); no-padding RSA operations require exact invariant handling; secret buffer handling assumes caller-provided validity/size.
- **Study notes:** The random `z` generation logic (`2 + rand[0,n-3)`) is key to matching RSASVE range requirement `1 < z < n-1`.

## `sources/security/openssl/providers/implementations/kem/rsa_kem.inc.in`
- **Purpose:** Param-decoder template for RSA KEM get/set context parameters.
- **Important symbols/config:** Get decoder for `OSSL_KEM_PARAM_FIPS_APPROVED_INDICATOR`; set decoder for `OSSL_KEM_PARAM_OPERATION` and `OSSL_KEM_PARAM_FIPS_KEY_CHECK`.
- **Dependencies:** Paramname codegen tooling, FIPS-aware decoder flags.
- **Integration role:** Generates `rsa_kem.inc` used by `rsakem_get_ctx_params`/`rsakem_set_ctx_params`.
- **Risks:** FIPS indicator wiring errors would affect compliance reporting/controls.
- **Study notes:** Primary place to inspect if RSA KEM parameter exposure changes.

## `sources/security/openssl/providers/implementations/kem/template_kem.c`
- **Purpose:** Skeleton/example KEM provider implementation for new algorithm bring-up.
- **Important symbols/config:** `PROV_TEMPLATE_CTX`; stubbed `template_*` init/encap/decap/set-param paths; optional debug logging via `TEMPLATEKEM` env var.
- **Dependencies:** Provider core interfaces only; no real crypto primitive integration.
- **Integration role:** Compiled into `libtemplate.a` as instructional scaffold, not production KEM logic.
- **Risks:** Stub behavior reports success with zero lengths and no cryptographic checks; unsafe if mistaken for real implementation.
- **Study notes:** Use as API-shape reference for dispatch and lifecycle wiring, then replace placeholders with strict key/size/crypto logic.

