# Research: sources/security/openssl/include/internal/threads_common.h

Source group: `group-027022-aa6a6376fb0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/include/internal/quic_wire.h`
- **Purpose:** Internal QUIC frame and transport-parameter wire codec contract (types, frame IDs, encode/decode APIs).
- **Important symbols/config:** `OSSL_QUIC_FRAME_TYPE_*`, stream flag bit layout, transport param IDs `QUIC_TPARAM_*`, logical frame structs (`OSSL_QUIC_FRAME_ACK/STREAM/CRYPTO/...`), `ossl_quic_frame_type_is_ack_eliciting`.
- **Dependencies:** `internal/time.h`, `internal/quic_types.h`, `internal/packet_quic.h`, gated by `OPENSSL_NO_QUIC`.
- **Integration role:** Shared boundary between QUIC packet/frame parsers, packet builders, ACK processing, flow control, connection ID management.
- **Risks:** Strict invariants (ACK ranges descending/non-empty), packet-buffer lifetime for decoded pointers (`data`, `reason`, token/cid views), frame-length semantics (`has_explicit_len`), potential caller misuse when `nodata=1`.
- **Study notes:** Track which APIs consume type byte vs payload only; map each struct field to RFC frame fields before touching encoder/decoder logic.

### `sources/security/openssl/include/internal/quic_wire_pkt.h`
- **Purpose:** QUIC packet-header model, encode/decode, header protection, PN encoding, retry integrity APIs.
- **Important symbols/config:** Logical packet types `QUIC_PKT_TYPE_*`, version constants, `QUIC_PKT_HDR`, `QUIC_PKT_HDR_PTRS`, `QUIC_HDR_PROTECTOR`, decode fail bits `QUIC_PKT_HDR_DECODE_*`.
- **Dependencies:** `openssl/ssl.h`, `packet_quic.h`, `quic_types.h`, `OPENSSL_NO_QUIC`.
- **Integration role:** Core glue between datagram I/O, TLS-derived keys (header protection), PN-space handling, and retry validation.
- **Risks:** Pointer validity from `WPACKET` reallocation rules, partial decode semantics (`partial` invalidates pn/key_phase), short-header CID length must be context-correct, retry/body interpretation is caller-responsibility.
- **Study notes:** Understand the “decode partial -> remove HP -> decode full” flow and exact sequencing for encode (`encode hdr -> write encrypted payload -> HP encrypt`).

### `sources/security/openssl/include/internal/rcu.h`
- **Purpose:** Internal read-copy-update lock/callback API.
- **Important symbols/config:** `CRYPTO_RCU_LOCK`, `ossl_rcu_read_lock/write_lock`, `ossl_synchronize_rcu`, deferred callback `ossl_rcu_call`, pointer helpers `ossl_rcu_deref/assign_ptr`.
- **Dependencies:** `crypto/context.h` (`OSSL_LIB_CTX`).
- **Integration role:** Enables low-contention read paths with deferred reclamation for shared structures.
- **Risks:** Correct lock pairing and callback item lifecycle are essential; pointer publication must use provided helpers to preserve memory-order assumptions.
- **Study notes:** Check implementation for grace-period semantics and writer scaling (`num_writers`).

### `sources/security/openssl/include/internal/recordmethod.h`
- **Purpose:** Internal vtable for protocol record/packet protection layers (TLS/DTLS/QUIC-adjacent abstraction).
- **Important symbols/config:** `OSSL_RECORD_METHOD`, `OSSL_RECORD_LAYER`, return codes `OSSL_RECORD_RETURN_*`, large function table (`new_record_layer`, `write_records`, `read_record`, retry and state hooks).
- **Dependencies:** `openssl/ssl.h`, EVP/BIO/OSSL_PARAM types.
- **Integration role:** Pluggable transport protection engine selected by `SSL_METHOD`; supports TLS, KTLS, DTLS builtin methods.
- **Risks:** Contract-heavy API (retry discipline, record handle release ordering, buffer ownership, max records/frags assumptions).
- **Study notes:** Read call-order expectations around write retry and `release_record`; many bugs manifest as state machine mismatches, not compile errors.

### `sources/security/openssl/include/internal/refcount.h`
- **Purpose:** Portable internal reference counting primitives with atomic/fallback implementations.
- **Important symbols/config:** `CRYPTO_REF_COUNT`, `CRYPTO_UP_REF/DOWN_REF/GET_REF`, optional `CRYPTO_NEW_REF/FREE_REF`, debug macros `REF_ASSERT_ISNT`, trace macros.
- **Dependencies:** platform/compiler atomics, thread locks fallback, `openssl/trace.h`, `openssl/err.h`.
- **Integration role:** Ubiquitous object lifetime control across libcrypto/libssl internals.
- **Risks:** Memory-order differences by platform path; fallback lock initialization required in non-lockless path; misuse around object destruction can race.
- **Study notes:** Pay attention to the TSAN-specific down-ref ordering and why acquire fence is conditional at zero.

### `sources/security/openssl/include/internal/ring_buf.h`
- **Purpose:** Byte ring buffer with QUIC logical offsets and two-stage consumption/culling behavior.
- **Important symbols/config:** `struct ring_buf`, `head_offset`, `ctail_offset`, `MAX_OFFSET` (2^62), ops `push`, `write_at`, `get_buf_at`, `cpop_range`, `resize`.
- **Dependencies:** `safe_math.h`, OpenSSL alloc/cleanse APIs.
- **Integration role:** Stream send/receive buffering where logical offsets and retransmit/ack culling matter.
- **Risks:** Offset bounds/invariants are subtle; `alloc==0` behavior is special-cased; careless culling can drop unrecoverable data.
- **Study notes:** Model the three regions (culled, retained, future) when reasoning about writes/resizes.

### `sources/security/openssl/include/internal/rio_notifier.h`
- **Purpose:** Pollable wakeup primitive for cross-thread I/O loop interruption.
- **Important symbols/config:** `RIO_NOTIFIER`, method selection macros (`SOCKET` vs `SOCKETPAIR`), `signal/unsignal/as_fd`.
- **Dependencies:** `internal/sockets.h`, platform macros.
- **Integration role:** Lets event loops wake blocked poll/select calls without external traffic.
- **Risks:** Platform-specific notifier backend differences and cleanup correctness.
- **Study notes:** Confirm edge/level-trigger behavior in implementation when integrating with specific pollers.

### `sources/security/openssl/include/internal/safe_math.h`
- **Purpose:** Macro-generated overflow-aware arithmetic helpers across signed/unsigned types.
- **Important symbols/config:** families `safe_add/sub/mul/div/mod/...`, `OSSL_SAFE_MATH_SIGNED/UNSIGNED`, builtin-overflow and fallback paths.
- **Dependencies:** compiler builtins, `ossl_inline`.
- **Integration role:** Defensive numeric operations in parsing, buffer sizing, time math, QUIC offsets.
- **Risks:** Error signaling is via caller-managed `err` bit; return value may saturate or wrap depending helper/path.
- **Study notes:** Always inspect both return value and `err`; behavior differs intentionally between saturating and non-saturating helpers.

### `sources/security/openssl/include/internal/sha3.h`
- **Purpose:** Internal Keccak/SHA3/SHAKE context and method hooks (legacy/provider boundary).
- **Important symbols/config:** `KECCAK1600_CTX`, `PROV_SHA3_METHOD`, XOF states `XOF_STATE_*`, init/absorb/final/squeeze APIs.
- **Dependencies:** basic types; shared with provider-side implementations.
- **Integration role:** Common state machine for SHA3-family digests and XOFs.
- **Risks:** XOF state misuse (absorb/final/squeeze ordering), variable output sizes, pad/bitlen configuration.
- **Study notes:** Verify which call sites use default method funcs vs overridden `meth` operations.

### `sources/security/openssl/include/internal/sizes.h`
- **Purpose:** Central fixed maximum constants for small internal buffers/fields.
- **Important symbols/config:** `OSSL_MAX_NAME_SIZE`, `OSSL_MAX_PROPQUERY_SIZE`, `OSSL_MAX_ALGORITHM_ID_SIZE`, `OSSL_MAX_CODEC_STRUCT_SIZE`.
- **Dependencies:** none significant.
- **Integration role:** Prevents scattered magic numbers for bounded stack/struct allocations.
- **Risks:** Tight constants can truncate future extensions if assumptions drift.
- **Study notes:** Audit callers for graceful failure/truncation behavior when limits are hit.

### `sources/security/openssl/include/internal/skey.h`
- **Purpose:** Internal symmetric-key container definition.
- **Important symbols/config:** key type IDs (`SKEY_TYPE_GENERIC`, `SKEY_TYPE_AES`), `struct prov_skey_st` (`libctx`, `type`, `data`, `length`).
- **Dependencies:** `openssl/types.h`.
- **Integration role:** Provider/internal representation for opaque symmetric key material.
- **Risks:** Key buffer ownership/zeroization not defined here; lifecycle policy must be enforced elsewhere.
- **Study notes:** Track alloc/free and cleanse behavior in implementation before modifying key handling.

### `sources/security/openssl/include/internal/sm3.h`
- **Purpose:** Internal SM3 hash API and context definition.
- **Important symbols/config:** `SM3_CTX`, constants `SM3_DIGEST_LENGTH`, `SM3_CBLOCK`, APIs `ossl_sm3_init/update/final`.
- **Dependencies:** `OPENSSL_NO_SM3` compile gate.
- **Integration role:** Digest backend used where SM3 is enabled.
- **Risks:** Disabled build hard-errors via `#error`; state struct is public-internal so ABI-sensitive internally.
- **Study notes:** Keep update/final semantics consistent with EVP wrapper expectations.

### `sources/security/openssl/include/internal/sockets.h`
- **Purpose:** Cross-platform socket portability layer and wrappers.
- **Important symbols/config:** platform include selection, `INVALID_SOCKET`, error helpers, I/O wrappers `readsocket/writesocket/writesocket_ex`, `openssl_fdset`, IPv6/unix-socket feature macros.
- **Dependencies:** heavy OS headers and OpenSSL platform macros.
- **Integration role:** Single compatibility shim used across networking code.
- **Risks:** Platform macro matrix is complex; subtle type/ABI differences (e.g., Win64 SOCKET casting, unix socket availability).
- **Study notes:** When debugging socket behavior, check which macro path compiled for target OS first.

### `sources/security/openssl/include/internal/ssl.h`
- **Purpose:** Small internal SSL helpers/flags not in public headers.
- **Important symbols/config:** `ossl_msg_cb`, `ossl_ssl_get_error`, QUIC flags `TLS1_FLAGS_QUIC` / `_INTERNAL`, `OPENSSL_CLIENT_MAX_KEY_SHARES`.
- **Dependencies:** `openssl/ssl.h`.
- **Integration role:** Bridges generic SSL internals with QUIC handshake layering and error handling.
- **Risks:** Flag misuse can confuse TLS-vs-QUIC handshake logic.
- **Study notes:** Trace where QUIC flags are set/checked in handshake setup paths.

### `sources/security/openssl/include/internal/ssl3_cbc.h`
- **Purpose:** Internal CBC record padding/MAC removal and constant-time digest helpers.
- **Important symbols/config:** `ssl3_cbc_remove_padding_and_mac`, `tls1_cbc_remove_padding_and_mac`, `ssl3_cbc_digest_record`.
- **Dependencies:** `openssl/evp.h`.
- **Integration role:** Legacy CBC cipher-suite record deprotection hardening.
- **Risks:** Side-channel-sensitive area; any semantic drift can reintroduce oracle vulnerabilities.
- **Study notes:** Validate constant-time properties in implementation and interaction with record layer error signaling.

### `sources/security/openssl/include/internal/ssl_unwrap.h`
- **Purpose:** Internal type-casting/access macros across SSL, SSL_CONNECTION, and QUIC object variants.
- **Important symbols/config:** `SSL_CONNECTION_FROM_SSL*`, `QUIC_CONNECTION_FROM_SSL*`, `QUIC_XSO_FROM_SSL*`, `IS_QUIC*`, `IS_QUIC_METHOD`.
- **Dependencies:** `openssl/ssl.h`, `internal/quic_predef.h`, `OPENSSL_NO_QUIC`.
- **Integration role:** Central safe-ish downcast layer used throughout mixed TLS/QUIC codepaths.
- **Risks:** Macro casts depend on correct `ssl->type`; wrong type routing becomes hard-to-debug NULL/cast issues.
- **Study notes:** Prefer these macros over ad-hoc casts when adding code to preserve QUIC/non-QUIC compatibility.

### `sources/security/openssl/include/internal/sslconf.h`
- **Purpose:** Internal structures/helpers for SSL config module command lists.
- **Important symbols/config:** `ssl_conf_name_st`, `ssl_conf_cmd_st`, query helpers `conf_ssl_get`, `conf_ssl_name_find`, `conf_ssl_get_cmd`.
- **Dependencies:** `openssl/conf.h`.
- **Integration role:** Bridges generic config module loading with libssl-specific command interpretation.
- **Risks:** String ownership and indexing correctness matter for config parsing robustness.
- **Study notes:** Verify how `CONF_IMODULE` data is allocated/freed before extending fields.

### `sources/security/openssl/include/internal/statem.h`
- **Purpose:** Internal SSL/TLS handshake state machine types and APIs.
- **Important symbols/config:** enums `WORK_STATE`, `WRITE_TRAN`, `MSG_FLOW_STATE`, `READ_STATE`, `WRITE_STATE`, `OSSL_STATEM` fields, fatal/reporting macros (`SSLfatal*`), mutator callbacks.
- **Dependencies:** `openssl/ssl.h`, error stack macros.
- **Integration role:** Core orchestrator for accept/connect handshake progression and error transitions.
- **Risks:** Highly stateful; incorrect transition/error handling causes deadlocks, protocol violations, or alert misreporting.
- **Study notes:** Read with implementation side-by-side; field validity is phase-dependent.

### `sources/security/openssl/include/internal/symhacks.h`
- **Purpose:** Platform-specific symbol renaming hacks (currently VMS).
- **Important symbols/config:** remaps `ossl_provider_gettable_params` / `ossl_provider_get_params`.
- **Dependencies:** `openssl/e_os2.h`.
- **Integration role:** Avoids symbol collisions/case-folding issues on VMS toolchains.
- **Risks:** Easy to miss in link/debug workflows on niche targets.
- **Study notes:** Treat as portability shim; don’t reuse names without checking this map.

### `sources/security/openssl/include/internal/thread.h`
- **Purpose:** Higher-level internal thread task API and per-libctx thread accounting.
- **Important symbols/config:** `ossl_crypto_thread_start/join/clean`, `ossl_get_avail_threads`, `OSSL_LIB_CTX_THREADS`.
- **Dependencies:** `thread_arch.h`, `cryptlib.h`, `crypto/context.h`.
- **Integration role:** Abstracts thread creation/join and tracks thread limits per library context.
- **Risks:** Mismanaging `active_threads`/condvar signaling can leak capacity or block shutdown.
- **Study notes:** Compare with `thread_arch.h` to separate policy (this file) from native mechanics.

### `sources/security/openssl/include/internal/thread_arch.h`
- **Purpose:** OS-level threading primitives and `CRYPTO_THREAD` runtime structure.
- **Important symbols/config:** backend selection macros (`OPENSSL_THREADS_POSIX/WINNT/NONE`), mutex/condvar APIs, thread state flags, native start/spawn/join/exit helpers.
- **Dependencies:** platform headers, `internal/time.h`, `openssl/crypto.h`.
- **Integration role:** Low-level portable substrate for all internal threading.
- **Risks:** State-flag protocol (`JOIN_AWAIT`, `JOINED`, errors) is concurrency-sensitive; platform divergence can hide bugs.
- **Study notes:** Audit state transitions in native implementation when diagnosing join/hang behavior.

### `sources/security/openssl/include/internal/thread_once.h`
- **Purpose:** Macros for one-time initialization wrappers around `CRYPTO_THREAD_run_once`.
- **Important symbols/config:** `DEFINE_RUN_ONCE*`, `DECLARE_RUN_ONCE`, `RUN_ONCE`, `RUN_ONCE_ALT`; FIPS guard (`!FIPS_MODULE || ALLOW_RUN_ONCE_IN_FIPS`).
- **Dependencies:** `openssl/crypto.h`.
- **Integration role:** Standardizes init-once patterns and success propagation.
- **Risks:** In FIPS builds these macros are constrained by policy; misuse can create non-cleanable globals.
- **Study notes:** Ensure init funcs are side-effect-safe if called through alternative init path.

### `sources/security/openssl/include/internal/threads_common.h`
- **Purpose:** Shared thread/TSAN utilities and thread-local key IDs.
- **Important symbols/config:** TSAN benign race hooks/macros, `CRYPTO_THREAD_LOCAL_KEY_ID` enum, `CRYPTO_THREAD_get_local_ex/set_local_ex`, atomics capability macros.
- **Dependencies:** compiler/TSAN feature macros, `openssl/types.h`.
- **Integration role:** Common definitions used by thread backends and higher-level thread-local storage.
- **Risks:** Build-time feature detection complexity; wrong atomics path assumptions impact synchronization correctness/perf.
- **Study notes:** Check which `*_ATOMICS` path triggers for your toolchain before analyzing race reports.

### `sources/security/openssl/include/internal/time.h`
- **Purpose:** Internal opaque-ish nanosecond time type and saturating time arithmetic helpers.
- **Important symbols/config:** `OSSL_TIME`, tick/unit macros, conversions (`timeval`, `time_t`), math helpers (`add/subtract/mul/div/muldiv`), `ossl_time_now`.
- **Dependencies:** `safe_math.h`, OS portability headers.
- **Integration role:** Unified time representation for QUIC timers, waits, and internal scheduling.
- **Risks:** Saturating semantics can hide overflow if callers ignore boundary values; `timeval` conversion rounds up.
- **Study notes:** Distinguish “zero/infinite sentinel” logic from normal values in timeout code.

### `sources/security/openssl/include/internal/tlsgroups.h`
- **Purpose:** Internal TLS supported-group ID constants and basic group-class helpers.
- **Important symbols/config:** `OSSL_TLS_GROUP_ID_*` (classical, FFDHE, PQ/hybrid), range constants for FFDHE, `is_ecdhe_group`, `is_ffdhe_group`.
- **Dependencies:** minimal (`stdint.h`).
- **Integration role:** Shared numeric registry for group negotiation and policy.
- **Risks:** New registry additions require synchronized updates across parsing, policy, and naming layers.
- **Study notes:** `is_ecdhe_group` is broad (“< FFDHE start”), not strictly NIST EC-only.

### `sources/security/openssl/include/internal/tlssigalgs.h`
- **Purpose:** Internal TLS signature-algorithm codepoints and canonical names/aliases.
- **Important symbols/config:** `TLSEXT_SIGALG_*` IDs, `*_name` and alias strings (includes EdDSA, SM2, ML-DSA, GOST variants).
- **Dependencies:** none beyond preprocessor.
- **Integration role:** Shared constants for sigalg parsing, config mapping, and extension construction.
- **Risks:** Numeric/name mismatches can silently break negotiation/interoperability.
- **Study notes:** Keep aliases and intrinsic vs combined GOST codes straight when debugging config strings.

### `sources/security/openssl/include/internal/to_hex.h`
- **Purpose:** Tiny inline byte-to-hex helpers.
- **Important symbols/config:** `to_hex`, `ossl_to_lowerhex`.
- **Dependencies:** `openssl/e_os2.h`.
- **Integration role:** Low-overhead utility for formatting bytes in internal diagnostics/serialization helpers.
- **Risks:** Caller must ensure output buffer has at least 2 bytes.
- **Study notes:** No terminator handling; this is raw nibble emission only.

### `sources/security/openssl/include/internal/tsan_assist.h`
- **Purpose:** ThreadSanitizer-assist atomic annotation/operation macros with compiler-specific backends and fallbacks.
- **Important symbols/config:** `TSAN_QUALIFIER`, `tsan_load/store/add`, optional `tsan_ld_acq/st_rel`, `TSAN_REQUIRES_LOCKING`, counter helpers.
- **Dependencies:** C11 atomics / GCC atomics / MSVC intrinsics paths.
- **Integration role:** Enables lock-free “thread-opportunistic” patterns while keeping TSAN signal quality manageable.
- **Risks:** Fallback path may not provide acquire/release ops; code relying on them must guard with `#ifdef tsan_ld_acq`.
- **Study notes:** Confirm which macro set resolves on target compiler before interpreting race/ordering behavior.

### `sources/security/openssl/include/internal/uint_set.h`
- **Purpose:** Integer-set abstraction optimized for contiguous `uint64_t` ranges.
- **Important symbols/config:** `UINT_RANGE`, list-backed `UINT_SET_ITEM`, APIs `insert/remove/query`.
- **Dependencies:** `internal/list.h`, `openssl/params.h`.
- **Integration role:** Efficient range tracking (e.g., packet number intervals, capability windows).
- **Risks:** API notes “valid but undefined state” on insert alloc failure; callers need robust error handling.
- **Study notes:** Query optimization assumes near-tail access patterns; performance may degrade for random probes.

### `sources/security/openssl/include/internal/unicode.h`
- **Purpose:** Minimal Unicode scalar validation helpers.
- **Important symbols/config:** `SURROGATE_MIN/MAX`, `UNICODE_MAX`, `is_unicode_surrogate`, `is_unicode_valid`.
- **Dependencies:** basic integer headers.
- **Integration role:** Shared validity checks for code-point handling in parsers/encoders.
- **Risks:** Only scalar-range validation; does not handle UTF encoding correctness by itself.
- **Study notes:** Use alongside UTF-8/UTF-16 parser logic, not as a full text-validation substitute.

