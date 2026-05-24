# Research: sources/security/openssl/crypto/provider_predefined.c

Source group: `group-026805-3474f80670c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/provider_core.c`
- **Purpose:** Core implementation of OpenSSL provider lifecycle and registry: create/load/init, activate/deactivate, enumerate, teardown, and expose core upcalls to providers.
- **Key symbols/config:** `struct ossl_provider_st`, `struct provider_store_st`, `OSSL_PROVIDER_CHILD_CB`; `ossl_provider_new`, `ossl_provider_add_to_store`, `ossl_provider_activate/deactivate`, `provider_activate_fallbacks`, `ossl_provider_doall_activated`; compile-time gates `FIPS_MODULE`, `OPENSSL_NO_AUTOLOAD_CONFIG`, `OPENSSL_NO_ERR`.
- **Dependencies/integration:** Integrates with DSO loader, libctx object store, method caches (`evp`, encoder/decoder/store loader), RAND provider checks, self-test/indicator callbacks, and provider<->core dispatch (`core_dispatch_`).
- **Risks:** Complex lock choreography (`store->lock`, `flag_lock`, `activatecnt_lock`) and strict “no upcalls under locks” rule are deadlock-sensitive; race handling around duplicate provider insertion is intentional and subtle; fallback init is done under store lock (accepted only for trusted built-ins).
- **Study notes:** This file is the provider “control plane”; follow activation count transitions and cache flush/remove paths to understand algorithm visibility semantics.

## `sources/security/openssl/crypto/provider_local.h`
- **Purpose:** Internal shared definitions for provider metadata used by provider core/predefined modules.
- **Key symbols/config:** `INFOPAIR`, `OSSL_PROVIDER_INFO`, `ossl_predefined_providers[]`, helpers for clearing/adding provider info and parameters.
- **Dependencies/integration:** Included by provider registry and predefined-provider table source files.
- **Risks / study notes:** Small but foundational ABI contract for internal provider registration; changes affect config/default-provider wiring.

## `sources/security/openssl/crypto/provider_predefined.c`
- **Purpose:** Defines compile-time built-in providers list.
- **Key symbols/config:** `ossl_predefined_providers[]`; entries vary by `FIPS_MODULE` and `STATIC_LEGACY`.
- **Dependencies/integration:** Consumed by provider-core fallback activation and built-in provider resolution.
- **Risks / study notes:** Build flags directly change default provider availability and fallback behavior.

## `sources/security/openssl/crypto/punycode.c`
- **Purpose:** Implements punycode decode and A-label (`xn--`) to U-label conversion helper (`ossl_a2ulabel`).
- **Key symbols/config:** Bootstring constants (`base`, `tmin`, `tmax`, etc.), `adapt()`, `digit_decoded()`, `ossl_punycode_decode()`, `codepoint2utf8()`, `LABEL_BUF_SIZE`.
- **Dependencies/integration:** Uses `WPACKET` for bounded output assembly and `HAS_PREFIX` for label detection.
- **Risks:** Carefully checks integer overflows in decode path; conversion is not full IDNA policy enforcement (just decoding/conversion); fixed label buffer (`512`) bounds decoded code points.
- **Study notes:** Good reference for defensive parser arithmetic and in-place insertion logic (`memmove` into decoded array).

## `sources/security/openssl/crypto/quic_vlint.c`
- **Purpose:** QUIC variable-length integer encode/decode utilities.
- **Key symbols/config:** `ossl_quic_vlint_encode_n`, `ossl_quic_vlint_encode`, `ossl_quic_vlint_decode_unchecked`, `ossl_quic_vlint_decode`; enabled when `!OPENSSL_NO_QUIC`.
- **Dependencies/integration:** Relies on helpers from `internal/quic_vlint.h` (`encode_len`, `decode_len`) and used by QUIC packet/frame code.
- **Risks / study notes:** `decode_unchecked` assumes caller validated length; checked wrapper returns decoded length (`1/2/4/8`) or `0` on insufficient input.

## `sources/security/openssl/crypto/rcu_internal.h`
- **Purpose:** Internal RCU callback node definition.
- **Key symbols/config:** `struct rcu_cb_item { fn, data, next }`; forward declaration `struct rcu_qp`.
- **Dependencies/integration:** Used by RCU implementations (notably no-thread fallback).
- **Risks / study notes:** Minimal header; list semantics and callback ownership are implemented elsewhere.

## `sources/security/openssl/crypto/riscv32cpuid.pl`
- **Purpose:** Perl generator for RISC-V 32-bit assembly primitives.
- **Key symbols/config:** Emits `CRYPTO_memcmp`, `OPENSSL_cleanse`, `riscv_vlen_asm`.
- **Dependencies/integration:** Generated assembly is linked into low-level crypto/runtime capability paths.
- **Risks / study notes:** Handwritten constant-time-ish loops and cleansing logic must remain compiler-independent; emits CSR `vlenb` read for vector width.

## `sources/security/openssl/crypto/riscv64cpuid.pl`
- **Purpose:** Perl generator for RISC-V 64-bit assembly primitives.
- **Key symbols/config:** Same functions as 32-bit variant, with 64-bit alignment/store width adjustments.
- **Dependencies/integration:** Companion to `riscvcap.c` and architecture dispatch.
- **Risks / study notes:** Differences from 32-bit are mainly pointer alignment and `sd` path for cleanse.

## `sources/security/openssl/crypto/riscvcap.c`
- **Purpose:** Runtime RISC-V capability setup and vector length detection.
- **Key symbols/config:** `OPENSSL_cpuid_setup` (constructor), `OPENSSL_riscvcap_P`, optional `OPENSSL_riscv_hwcap_P`, `parse_env("OPENSSL_riscvcap")`, `riscv_vlen()`.
- **Dependencies/integration:** Consumes capability tables/macros from `arch/riscv_arch.h`; optional Linux `hwprobe`/`getauxval` path; uses `riscv_vlen_asm()`.
- **Risks:** Env parsing is simple extension-substring matching; capability mask correctness depends on `RISCV_capabilities` table and dependency macros; timing instrumentation APIs are stubbed (`0`) here.
- **Study notes:** Good example of layered capability discovery: env override first, then OS probe.

## `sources/security/openssl/crypto/s390xcap.c`
- **Purpose:** Runtime capability detection/control for IBM s390x, including optional crypto-card (`/dev/z90crypt`) handling.
- **Key symbols/config:** `OPENSSL_s390xcap_P`, `OPENSSL_cpuid_setup`, large `parse_env` token grammar (`stfle`, query masks, CPU aliases `z900..z17`, `nocex`).
- **Dependencies/integration:** Works with asm probes (`OPENSSL_s390x_facilities/functions`, optional `OPENSSL_vx_probe`), `getauxval` fast path or signal-trap probing fallback.
- **Risks:** Complex parser/probe logic is fragile; signal-based probing can be platform-sensitive; env overrides can mask features and alter dispatch significantly.
- **Study notes:** Central file for understanding s390x feature gating and operator overrides for debugging/perf tuning.

## `sources/security/openssl/crypto/s390xcpuid.pl`
- **Purpose:** Perl generator for s390x assembly capability probes and crypto instruction wrappers.
- **Key symbols/config:** Emits facility/function discovery, `OPENSSL_rdtsc`, atomics, cleanse/memcmp, bus instrumentation, and wrappers (`kimd`, `klmd`, `km*`, `pcc`, `kdsa`).
- **Dependencies/integration:** Called by `s390xcap.c` and arch-optimized crypto implementations; `.init` section calls `OPENSSL_cpuid_setup`.
- **Risks / study notes:** Generated asm encodes privileged/feature instructions directly; correctness tied to calling conventions and partial-completion loops.

## `sources/security/openssl/crypto/self_test_core.c`
- **Purpose:** Core self-test callback plumbing and event reporting (start/pass/fail/corrupt).
- **Key symbols/config:** `OSSL_SELF_TEST` state struct; `OSSL_SELF_TEST_onbegin/onend/oncorrupt_byte`; libctx callback setters/getters (non-FIPS).
- **Dependencies/integration:** Uses `OSSL_PARAM` with keys from `core_names.h`; provider and application self-test hooks consume these events.
- **Risks / study notes:** `oncorrupt_byte` intentionally mutates data when callback requests fault injection; callback storage is libctx-scoped outside FIPS module.

## `sources/security/openssl/crypto/sleep.c`
- **Purpose:** Portable implementation of `OSSL_sleep(uint64_t millis)`.
- **Key symbols/config:** Platform branches for `usleep`, `nanosleep`, Windows `Sleep`, and busy-loop fallback; optional `USE_SLEEP_SECS` long-sleep chunking.
- **Dependencies/integration:** Uses internal time API (`ossl_time_now/add/subtract/ms`).
- **Risks:** Fallback busy-wait can burn CPU; looping logic mitigates interruption/oversleep drift by recomputing remaining time.
- **Study notes:** Useful portability pattern balancing API availability and long-duration safety.

## `sources/security/openssl/crypto/sparccpuid.S`
- **Purpose:** SPARC assembly for atomics, capability probes, timing/instrumentation, cleanse/memcmp, and low-level crypto helpers.
- **Key symbols/config:** `OPENSSL_atomic_add`, probe funcs (`_sparcv9_*`), `OPENSSL_cleanse`, `CRYPTO_memcmp`, bus instrumentation funcs; `.init` calls `OPENSSL_cpuid_setup`.
- **Dependencies/integration:** Backing implementation for `sparcv9cap.c` runtime detection and SPARC-optimized code paths.
- **Risks / study notes:** Heavy architecture-specific behavior (trap/probe semantics, ABI32/64 split); correctness depends on exact instruction encodings.

## `sources/security/openssl/crypto/sparcv9cap.c`
- **Purpose:** Runtime SPARC capability discovery and flag population.
- **Key symbols/config:** Global `OPENSSL_sparcv9cap_P[2]`; env override `OPENSSL_sparcv9cap`; Solaris `getisax` path; signal-probing fallback for VIS/FMADD/etc.
- **Dependencies/integration:** Calls probe/instrument functions from `sparccpuid.S`; influences algorithm dispatch and timing helpers.
- **Risks:** Signal-based probing is inherently brittle; heuristics (e.g., VIS1 instrument thresholds) trade precision for practical CPU classification.
- **Study notes:** Combines explicit OS feature APIs with fault-based probing for portability across SPARC environments.

## `sources/security/openssl/crypto/sparse_array.c`
- **Purpose:** Sparse indexed container implemented as a multi-level pointer tree.
- **Key symbols/config:** `OPENSSL_SA_BLOCK_BITS` (fanout/depth tradeoff), `SA_BLOCK_MAX`, `ossl_sa_set/get/doall/free`.
- **Dependencies/integration:** Used as a generic internal structure; also underpins thread-local extended mapping (`threads_common.c` macros).
- **Risks:** Not internally synchronized; callers must provide thread safety. Allocation failure during set returns error without transactional rollback of already-created intermediate nodes.
- **Study notes:** Read `sa_doall` traversal to understand level/index packing and cleanup iteration.

## `sources/security/openssl/crypto/ssl_err.c`
- **Purpose:** Generated SSL reason-code string table and loader.
- **Key symbols/config:** `SSL_str_reasons[]`, `ossl_err_load_SSL_strings()`.
- **Dependencies/integration:** Hooks into OpenSSL ERR subsystem; compiled out with `OPENSSL_NO_ERR`.
- **Risks / study notes:** Generated file (`mkerr.pl`); manual edits are overwritten.

## `sources/security/openssl/crypto/sslerr.h`
- **Purpose:** Internal declaration header for SSL error-string loader.
- **Key symbols/config:** `int ossl_err_load_SSL_strings(void);`
- **Dependencies/integration:** Included where SSL error strings are initialized.
- **Risks / study notes:** Generated companion header; very low complexity.

## `sources/security/openssl/crypto/threads_common.c`
- **Purpose:** Extended thread-local storage API keyed by `(thread-local key id, OSSL_LIB_CTX*)`.
- **Key symbols/config:** `CRYPTO_THREAD_get_local_ex`, `CRYPTO_THREAD_set_local_ex`, `CRYPTO_THREAD_clean_local`; `MASTER_KEY_ENTRY` with per-key sparse arrays; one-time init via `CRYPTO_THREAD_run_once`.
- **Dependencies/integration:** Uses core TLS primitives and sparse-array wrappers (`DEFINE_SPARSE_ARRAY_OF(CTX_TABLE_ENTRY)`); converts abstract libctx via `ossl_lib_ctx_get_concrete`.
- **Risks:** Stores context entries indexed by casted pointer value (`uintptr_t`), so correctness assumes stable unique libctx addresses; metadata cleanup is separate from payload cleanup (payload expected via thread start/stop handlers).
- **Study notes:** Important for understanding per-thread/per-libctx caches introduced after basic TLS APIs.

## `sources/security/openssl/crypto/threads_lib.c`
- **Purpose:** Compatibility stubs for deprecated fork hooks on Unix.
- **Key symbols/config:** `OPENSSL_fork_prepare/parent/child` no-op implementations under `!OPENSSL_NO_DEPRECATED_3_0`.
- **Dependencies/integration:** Placeholder symbols for legacy API compatibility.
- **Risks / study notes:** Intentionally does nothing; behavior comes from newer threading/fork handling elsewhere.

## `sources/security/openssl/crypto/threads_none.c`
- **Purpose:** No-thread (or debug) fallback implementation of threading, TLS, atomics, and RCU interfaces.
- **Key symbols/config:** Stub `CRYPTO_RWLOCK`, trivial `CRYPTO_THREAD_*`, process-global TLS table, non-atomic `CRYPTO_atomic_*`, simple queued RCU callbacks executed in `ossl_synchronize_rcu`.
- **Dependencies/integration:** Enabled when `!OPENSSL_THREADS || CRYPTO_TDEBUG`; includes `rcu_internal.h`.
- **Risks:** Not thread-safe by design; “thread-local” storage is a global array in this mode; cleanup callback passed to `CRYPTO_THREAD_init_local` is ignored in this implementation.
- **Study notes:** This file explains behavior assumptions in single-thread builds and why higher layers must not expect real concurrency guarantees here.

