# Research: sources/security/openssl/providers/implementations/rands/seed_src_jitter.inc.in

Source group: `group-027055-82f59471316b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/providers/implementations/rands/build.info`
- **Purpose:** Build wiring for RAND provider implementations and seed sources.
- **Important symbols/configuration:**  
  - `$RANDS_GOAL=../../libdefault.a ../../libfips.a`  
  - Core DRBG sources (`drbg.c`, `drbg_ctr.c`, `drbg_hash.c`, `drbg_hmac.c`, `test_rng.c`) go to both libs via `$RANDS_GOAL`.  
  - `seed_src.c` and `seed_src_jitter.c` are default-provider sources.  
  - `fips_crng_test.c` always in FIPS lib; `seed_src_jitter.c` added to FIPS only when `fips-jitter` is enabled.
- **Dependencies:** OpenSSL build system conditionals (`IF[{- !$disabled{'fips-jitter'} -}]`).
- **Integration role:** Defines which RNG components are present in default vs FIPS provider binaries.
- **Risks:** Mis-set `fips-jitter` build flag changes FIPS entropy-source composition.
- **Study notes:** This file is the fastest map of RNG implementation-to-provider linkage.

## FILE: `sources/security/openssl/providers/implementations/rands/drbg.c`
- **Purpose:** Shared DRBG framework (lifecycle, reseed policy, parent chaining, locking, provider API glue) for SP 800-90A DRBGs.
- **Important symbols/configuration:**  
  - Lifecycle: `ossl_prov_drbg_instantiate`, `ossl_prov_drbg_reseed`, `ossl_prov_drbg_generate`, `ossl_prov_drbg_uninstantiate`.  
  - Entropy plumbing: `get_entropy`, `cleanup_entropy`, `ossl_drbg_get_seed`, `ossl_drbg_clear_seed`.  
  - Parent integration: `parent_get_seed`, `parent_nonce`, `parent_get_ctx_params`, `get_parent_strength`, `get_parent_reseed_count`.  
  - Reseed policy fields: `reseed_interval`, `reseed_time_interval`, `reseed_counter`, fork detection (`openssl_get_fork_id`).  
  - FIPS digest policy: `ossl_drbg_verify_digest()` with FIPS allow-list.
- **Dependencies:** Provider core (`OSSL_DISPATCH`, `OSSL_PARAM`), entropy upcalls (`ossl_prov_get_entropy`), threading/locks, rand pool, FIPS indicator helpers.
- **Integration role:** Base engine used by CTR/HASH/HMAC DRBG-specific files; centralizes safety checks and state transitions.
- **Risks:**  
  - Parent/child lock ordering is subtle; incorrect extensions can deadlock.  
  - Error-state recovery (`rand_drbg_restart`) may mask underlying entropy-source instability if not monitored.  
  - Strength mismatch with parent fails hard.
- **Study notes:** Read this before per-algorithm files; it explains most provider RAND contract behavior.

## FILE: `sources/security/openssl/providers/implementations/rands/drbg_ctr.c`
- **Purpose:** CTR_DRBG implementation (AES-CTR based) and provider dispatch wrappers.
- **Important symbols/configuration:**  
  - State struct `PROV_DRBG_CTR` (`K`, `V`, `ctx_ecb`, `ctx_ctr`, `ctx_df`, `use_df`).  
  - Core algorithm helpers: `ctr_df`, `ctr_update`, `drbg_ctr_instantiate/reseed/generate`.  
  - Limits: `max_request = 2^16 bytes`; seed sizing depends on key length and `use_df`.  
  - Configurable params via set/get ctx params: cipher name, DF enable, reseed intervals.
- **Dependencies:** EVP cipher APIs, provider fetch (`evp_cipher_fetch_from_prov`, `EVP_CIPHER_fetch`), shared DRBG core in `drbg.c`.
- **Integration role:** Concrete DRBG implementation exposed as `ossl_drbg_ctr_functions`.
- **Risks:**  
  - Cipher name must end with `CTR`; code derives `ECB` sibling by string rewrite.  
  - Large output requests are chunked due to `int` EVP limits; custom modifications must preserve overflow logic.  
  - Incorrect DF toggling changes entropy/nonce requirements.
- **Study notes:** The `ctr_df` path implements SP 800-90A derivation-function mode; compare with no-DF mode constraints.

## FILE: `sources/security/openssl/providers/implementations/rands/drbg_ctr.inc.in`
- **Purpose:** Template generating parameter decoders for CTR_DRBG set/get parameter handling.
- **Important symbols/configuration:**  
  - `produce_param_decoder('drbg_ctr_get_ctx_params', ...)` includes cipher, DF flag, limits, reseed counters/time, FIPS indicator.  
  - `produce_param_decoder('drbg_ctr_set_ctx_params', ...)` includes properties, cipher, DF flag, provider name, reseed controls.
- **Dependencies:** Perl build helper `OpenSSL::paramnames`.
- **Integration role:** Generates `drbg_ctr.inc` consumed by `drbg_ctr.c` decoder calls.
- **Risks:** Param-name/schema drift here can silently break runtime config parsing.
- **Study notes:** This is metadata-to-code generation; not runtime logic, but essential ABI/config surface.

## FILE: `sources/security/openssl/providers/implementations/rands/drbg_hash.c`
- **Purpose:** Hash_DRBG implementation per SP 800-90A with configurable digest.
- **Important symbols/configuration:**  
  - State struct `PROV_DRBG_HASH` (`digest`, `ctx`, `V`, `C`, `vtmp`).  
  - Core routines: `hash_df`, `hash_gen`, `drbg_hash_instantiate/reseed/generate`.  
  - Seed-length policy: `HASH_PRNG_SMALL_SEEDLEN` vs `HASH_PRNG_MAX_SEEDLEN` based on digest block/output size.  
  - Strength computed from digest size, capped at 256 bits.
- **Dependencies:** EVP digest APIs, provider digest loading/fetch, shared DRBG core.
- **Integration role:** Concrete RAND implementation `ossl_drbg_hash_functions`.
- **Risks:**  
  - Digest selection affects strength/seedlen/nonce requirements; invalid digest transitions can fail instantiate.  
  - Arithmetic over `V/C` is manual (`add_bytes`); extension work must preserve big-endian carry semantics.
- **Study notes:** Good reference for SP 800-90A hash-mode step mapping; comments are closely aligned to spec steps.

## FILE: `sources/security/openssl/providers/implementations/rands/drbg_hash.inc.in`
- **Purpose:** Template for Hash_DRBG set/get parameter decoder generation.
- **Important symbols/configuration:**  
  - Get params include digest name, state/strength/limits, reseed controls, FIPS approved indicator.  
  - Set params include digest/properties/provider plus FIPS digest-check control (`OSSL_KDF_PARAM_FIPS_DIGEST_CHECK`).
- **Dependencies:** `OpenSSL::paramnames` generator.
- **Integration role:** Produces `drbg_hash.inc` used by `drbg_hash.c`.
- **Risks:** Incorrect field typing (e.g., `uint64` vs `uint`) causes runtime decode failures.
- **Study notes:** Defines the external parameter contract for hash DRBG configuration.

## FILE: `sources/security/openssl/providers/implementations/rands/drbg_hmac.c`
- **Purpose:** HMAC_DRBG implementation per SP 800-90A, with configurable digest/MAC context.
- **Important symbols/configuration:**  
  - Uses `PROV_DRBG_HMAC` (from `prov/hmac_drbg.h`) with `K`, `V`, digest and `EVP_MAC_CTX`.  
  - Core routines: `do_hmac`, `drbg_hmac_update`, `ossl_drbg_hmac_init`, `ossl_drbg_hmac_generate`.  
  - Strength/seedlen derived from digest output size; capped to 256-bit security strength.
- **Dependencies:** EVP MAC + digest APIs, provider fetch helpers, shared DRBG framework.
- **Integration role:** Exposed as `ossl_drbg_ossl_hmac_functions` dispatch table.
- **Risks:**  
  - Digest/MAC fetch path has provider-first then fallback semantics; partial configuration can leave unusable state.  
  - HMAC state update is order-sensitive; edits must preserve SP 800-90A step ordering.
- **Study notes:** Similar lifecycle wrapper pattern as CTR/HASH; algorithm core is cleaner due to MAC abstraction.

## FILE: `sources/security/openssl/providers/implementations/rands/drbg_hmac.inc.in`
- **Purpose:** Generator template for HMAC_DRBG parameter decoders.
- **Important symbols/configuration:**  
  - Get params: digest, state/strength/limits, reseed info, FIPS indicator.  
  - Set params: digest/properties/provider/reseed controls + FIPS digest check flag.
- **Dependencies:** Perl `produce_param_decoder`.
- **Integration role:** Generates `drbg_hmac.inc` used by `drbg_hmac.c`.
- **Risks:** Decoder schema mismatch will break `test_rng_set_ctx_params_decoder`-style flows at runtime.
- **Study notes:** Mirrors hash DRBG parameter surface almost exactly.

## FILE: `sources/security/openssl/providers/implementations/rands/fips_crng_test.c`
- **Purpose:** FIPS continuous entropy health-test RAND wrapper implementing SP 800-90B RCT and APT.
- **Important symbols/configuration:**  
  - `CRNG_TEST` state includes RCT/APT counters and parent RAND hooks.  
  - Tests: `RCT_test()` and `APT_test()` with critical values indexed by `ENTROPY_H`.  
  - Window size config `ENTROPY_APT_W` (default 512).  
  - Seed path: `crng_test_get_seed()` pulls from parent/upcall then validates every byte.
- **Dependencies:** Parent RAND dispatch integration, provider entropy upcalls, FIPS/self-test error signaling.
- **Integration role:** Sits between entropy source and consumer DRBG in FIPS mode to enforce continuous tests.
- **Risks:**  
  - Threshold arrays are compile-time assumptions tied to `ENTROPY_H`; wrong build-time entropy estimate changes false-positive/false-negative profile.  
  - On failure transitions to error state and raises provider error; recovery behavior must be handled upstream.
- **Study notes:** This is health monitoring, not a DRBG itself; generate simply proxies tested entropy bytes.

## FILE: `sources/security/openssl/providers/implementations/rands/fips_crng_test.inc.in`
- **Purpose:** Generates decoder for CRNG test `get_ctx_params`.
- **Important symbols/configuration:** exposes state, strength, max_request, FIPS approved indicator.
- **Dependencies:** `OpenSSL::paramnames`.
- **Integration role:** Provides typed parsing for `crng_test_get_ctx_params()`.
- **Risks:** Minimal logic, but this defines observable provider RAND metadata.
- **Study notes:** Small but required for consistent RAND param decoding infrastructure.

## FILE: `sources/security/openssl/providers/implementations/rands/seed_src.c`
- **Purpose:** Default entropy seed source RAND implementation based on system entropy polling.
- **Important symbols/configuration:**  
  - `PROV_SEED_SRC` with only provider context + state.  
  - `seed_src_generate()` and `seed_get_seed()` use `RAND_POOL` + `ossl_pool_acquire_entropy()`.  
  - Mixes optional additional input via `ossl_rand_pool_adin_mix_in()`.
- **Dependencies:** rand pool internals, provider RAND dispatch API.
- **Integration role:** Root entropy provider (no parent allowed) feeding DRBGs.
- **Risks:**  
  - If entropy acquisition is weak/fails, operations fail with provider errors.  
  - Reported strength/maxreq values are fixed metadata (1024, 128) and may be misunderstood as hard cryptographic guarantees.
- **Study notes:** Baseline non-jitter seed source; compare with jitter variant for alternate entropy backend.

## FILE: `sources/security/openssl/providers/implementations/rands/seed_src.inc.in`
- **Purpose:** Decoder template for seed source `get_ctx_params`.
- **Important symbols/configuration:** state, strength, max_request fields only.
- **Dependencies:** Perl param decoder generator.
- **Integration role:** Generates `seed_src.inc` used by `seed_src_get_ctx_params()`.
- **Risks:** Very low; mostly schema declaration.
- **Study notes:** Simple provider metadata surface for entropy source object.

## FILE: `sources/security/openssl/providers/implementations/rands/seed_src_jitter.c`
- **Purpose:** Alternative seed source using `jitterentropy` library as entropy backend.
- **Important symbols/configuration:**  
  - Compiled only when `OPENSSL_NO_JITTER` is not defined.  
  - Uses `jent_entropy_init_ex(..., JENT_FORCE_FIPS)` and `jent_read_entropy()`.  
  - Retry policy: `JITTER_MAX_NUM_TRIES` (3).  
  - On permanent/intermittent failure threshold, sets RAND error state and self-test error marker.
- **Dependencies:** External `jitterentropy.h` library, rand pool APIs, provider common/self-test hooks.
- **Integration role:** Drop-in entropy source dispatch (`ossl_jitter_functions`) for default and optionally FIPS builds.
- **Risks:**  
  - External library behavior/errors are critical path; platform issues can push provider into error state.  
  - Build-time availability/flags (`OPENSSL_NO_JITTER`, `fips-jitter`) materially alter runtime entropy source.
- **Study notes:** Failure-handling is stricter than plain seed source due to explicit CRNG/self-test error signaling.

## FILE: `sources/security/openssl/providers/implementations/rands/seed_src_jitter.inc.in`
- **Purpose:** Generates jitter source `get_ctx_params` decoder.
- **Important symbols/configuration:** state, strength, max_request.
- **Dependencies:** `OpenSSL::paramnames`.
- **Integration role:** Produces `seed_src_jitter.inc` consumed by `jitter_get_ctx_params()`.
- **Risks:** Low; schema-only.
- **Study notes:** Mirrors `seed_src.inc.in` structure.

## FILE: `sources/security/openssl/providers/implementations/rands/test_rng.c`
- **Purpose:** Deterministic/configurable test RNG provider for testing DRBG/provider paths.
- **Important symbols/configuration:**  
  - `PROV_TEST_RNG` can output from fixed entropy buffers or internal xorshift PRNG (`generate` flag).  
  - Configurable params: test entropy, nonce, strength, max request, generate mode.  
  - `test_rng_nonce()` supports deterministic nonce behavior for DRBG test vectors.
- **Dependencies:** OSSL parameter decode infrastructure, provider RAND dispatch, thread lock helpers.
- **Integration role:** Test-only RAND implementation (`ossl_test_rng_functions`) used by provider/DRBG tests.
- **Risks:**  
  - Not cryptographically secure in generate mode (xorshift), must never be used outside testing.  
  - `test_rng_get_seed()` returns internal entropy pointer directly, so callers must treat ownership/lifetime carefully.
- **Study notes:** Useful harness for reproducible instantiate/reseed/generate scenarios and edge-condition testing.

## FILE: `sources/security/openssl/providers/implementations/rands/test_rng.inc.in`
- **Purpose:** Generates get/set param decoders for test RNG.
- **Important symbols/configuration:**  
  - Get params include state/strength/max_request/generate and optional FIPS indicator.  
  - Set params include `OSSL_RAND_PARAM_TEST_ENTROPY`, `OSSL_RAND_PARAM_TEST_NONCE`, strength/maxreq/generate.
- **Dependencies:** `OpenSSL::paramnames`.
- **Integration role:** Produces `test_rng.inc` used by runtime param parsing in `test_rng.c`.
- **Risks:** As test API surface, incorrect decoder mapping can invalidate test coverage fidelity.
- **Study notes:** Central to injecting known entropy/nonce vectors into provider-level RAND tests.

