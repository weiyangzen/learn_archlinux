# Research: sources/security/openssl/providers/fips/fipsparams.inc.in

Source group: `group-027036-9de632f1f379`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/providers/fips/build.info`
- Purpose: Build recipe for assembling FIPS provider objects and generated config parameter code.
- Important symbols/configuration: `SOURCE[../libfips.a]` bundles core FIPS implementation (`fipsprov.c`, self-test files, indicator logic); `SOURCE[../fips]=fips_entry.c` creates explicit provider entry point.
- Dependencies: `fipsparams.inc` is generated from `fipsparams.inc.in` via Perl module `../../util/perl|OpenSSL/fipsparams.pm`.
- Integration role: Connects handwritten provider code with generated parameter-access code so runtime config flags are compiled into `libfips`.
- Risks: Build reproducibility depends on Perl generator availability/path; stale generated `fipsparams.inc` can desync runtime parameter handling from template.

## `sources/security/openssl/providers/fips/fips_entry.c`
- Purpose: Thin exported entry shim for provider loading.
- Important symbols/configuration: `OSSL_provider_init()` forwards to `OSSL_provider_init_int()`.
- Dependencies: `openssl/core.h` provider-init ABI types (`OSSL_provider_init_fn`, dispatch/core handle types).
- Integration role: Satisfies dynamic loader expectation for canonical provider init symbol while real logic stays in `fipsprov.c`.
- Risks: If `OSSL_provider_init_int` signature/visibility changes, this shim silently becomes broken at load time.

## `sources/security/openssl/providers/fips/fipsindicator.c`
- Purpose: Tracks and reports FIPS “approved/unapproved” status per operation context, including tolerant/strict behavior.
- Important symbols/configuration: `OSSL_FIPS_IND` state helpers (`init`, `copy`, `set_approved`, set/get settable flags); `ossl_FIPS_IND_on_unapproved()` flips module context to unapproved and gates behavior via per-context flag + global config (`ossl_fips_config(..., config_id)`); callback bridge `ossl_FIPS_IND_callback()`.
- Dependencies: `openssl/indicator.h`, `openssl/params.h`, `openssl/core_names.h`, internal assert helper, and `fips/fipsindicator.h` definitions.
- Integration role: Used by algorithm implementations to enforce strict mode failures or emit indicator callbacks in tolerant mode, and to expose `OSSL_ALG_PARAM_FIPS_APPROVED_INDICATOR` through context params.
- Risks: Default assumption is strict unless flags are explicitly tolerant; misuse of `id`/state enums is guarded only by asserts (may compile out in some builds). Once `approved` becomes `0`, it is intentionally sticky.

## `sources/security/openssl/providers/fips/fipsparams.inc.in`
- Purpose: Declarative source-of-truth for generated FIPS config parameter plumbing.
- Important symbols/configuration: `produce_fips_params(...)` table defines fields, OSSL param names, C types, defaults, and tags (`indicator` vs `selftest`).
- Dependencies: Perl generator `OpenSSL::fipsparams` emits `FIPS_PARAMS` struct, init/get/return helpers, param-def macro, and indicator accessors.
- Integration role: Feeds provider init/runtime with defaults and core-supplied overrides (security checks, digest/key checks, DSA/TDES/RSA restrictions, self-test module path/MAC/defer controls).
- Risks: Changing defaults here changes compliance behavior globally; template/generator mismatch can break compile-time generated APIs consumed by `fipsprov.c`.

## `sources/security/openssl/providers/fips/fipsprov.c`
- Purpose: Main FIPS provider implementation: init/teardown, dispatch export, algorithm registry, core callback wiring, self-test orchestration hooks.
- Important symbols/configuration:  
  `FIPS_GLOBAL` (core handle, self-test params, generated `FIPS_PARAMS`, deferred-test lock);  
  provider property strings (`provider=fips,fips=yes/no`);  
  dispatch tables (`fips_dispatch_table`, `intern_dispatch_table`);  
  init entrypoints (`OSSL_provider_init_int`, `ossl_fips_intern_provider_init`);  
  query functions (`fips_query`, `fips_query_internal`) and large algorithm tables;  
  wrapper shims for `ERR_*`, `CRYPTO_*`, and callback retrieval.
- Dependencies: heavy linkage to OpenSSL provider/core internals, generated `providers/fips/fipsparams.inc`, self-test APIs, thread-local and lock APIs, RAND/EVP/provider common infrastructure.
- Integration role: Acts as bridge between OpenSSL core and FIPS module runtime: receives core function pointers, creates provider/lib contexts, loads internal fallback provider, imports FIPS params from core, runs POST/deferred test plumbing, exports supported algorithms with FIPS properties.
- Risks:  
  Global static core function pointers assume single consistent libcrypto environment (explicitly checked; failure returns 0).  
  Large duplicated algorithm lists (external/internal) can drift (one table explicitly warns to keep in sync).  
  Deferred self-test path is concurrency-sensitive (thread-local markers + locks); misuse can deadlock or mis-mark test states.  
  Feature macros (`OPENSSL_NO_*`) significantly alter exported surface and approval properties.

## `sources/security/openssl/providers/fips/self_test.c`
- Purpose: Implements FIPS POST/KAT execution, module integrity verification, runtime state machine, and error-state policy.
- Important symbols/configuration: state constants (`FIPS_STATE_INIT/SELFTEST/RUNNING/ERROR`), global state `FIPS_state`, `SELF_TEST_post()`, `verify_integrity()` (HMAC-SHA256 over module using fixed key material), deferred-test state helpers (`ossl_get_self_test_state`, `ossl_set_self_test_state`), conditional error toggle (`SELF_TEST_disable_conditional_error_state`), run gate `ossl_prov_is_running()`.
- Dependencies: EVP MAC/RAND APIs, provider error APIs, thread/atomic helpers, TSAN helpers, `self_test.h` metadata (`st_all_tests`, IDs/states), platform-specific constructor/destructor mechanisms for DEP behavior.
- Integration role: Called from provider init and on-demand self-test path; enforces integrity + KATs, marks deferred tests, transitions module to running/error, and emits provider errors according to policy.
- Risks:  
  Global self-test state is shared across contexts by design (intentional but easy to misunderstand in multi-context scenarios).  
  Failure paths place module into sticky error state for most categories; can disable crypto availability until reload.  
  Deferred/on-demand test interleavings are lock-dependent; incorrect lock use would corrupt test state semantics.

## `sources/security/openssl/providers/fips/self_test.h`
- Purpose: Public internal contract for FIPS self-test subsystem data structures and APIs.
- Important symbols/configuration: `SELF_TEST_POST_PARAMS`, KAT category/state enums, KAT parameter structs (`ST_KAT_*`), master test definition struct `ST_DEFINITION`, global `st_all_tests[ST_ID_MAX]`.
- Dependencies: OpenSSL core dispatch/types/self_test headers plus internal FIPS definitions (`self_test_id_t` etc.).
- Integration role: Shared schema between orchestration (`self_test.c`) and test vectors/executors (`self_test_data.c`, `self_test_kats.c`), plus provider init code that fills POST callbacks/module metadata.
- Risks: State enum semantics are subtle (`IMPLICIT` vs `DEFER` vs `IN_PROGRESS`); misuse can break deferred-test correctness. Header comment notes minor typo (“execute”), suggesting careful review but no functional impact.

