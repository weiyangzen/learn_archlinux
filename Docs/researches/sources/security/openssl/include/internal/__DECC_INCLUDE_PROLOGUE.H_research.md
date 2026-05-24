# Research: sources/security/openssl/include/internal/__DECC_INCLUDE_PROLOGUE.H

Source group: `group-027020-5c5da0da4f68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/include/internal/__DECC_INCLUDE_EPILOGUE.H`
- **Purpose:** HP C/VMS-only epilogue auto-included after internal headers.
- **Important symbols/config:** `#pragma names restore`.
- **Dependencies:** Paired with `__DECC_INCLUDE_PROLOGUE.H`.
- **Integration role:** Restores compiler symbol-name handling after per-header adjustments.
- **Risks/study notes:** Must stay paired with prologue; mismatch can silently change symbol mangling.

## `sources/security/openssl/include/internal/__DECC_INCLUDE_PROLOGUE.H`
- **Purpose:** HP C/VMS-only prologue auto-included around internal headers.
- **Important symbols/config:** `#pragma names save`, `#pragma names as_is,shortened` (31+ char symbol shortening policy).
- **Dependencies:** Requires matching epilogue restore.
- **Integration role:** Keeps long C symbol compatibility on legacy VMS toolchains.
- **Risks/study notes:** Symbol shortening can affect linkage/debuggability; platform-conditional behavior is easy to overlook.

## `sources/security/openssl/include/internal/asn1.h`
- **Purpose:** Internal ASN.1 helper declaration.
- **Important symbols/config:** `asn1_d2i_read_bio(BIO *in, BUF_MEM **pb)`.
- **Dependencies:** `<openssl/bio.h>`.
- **Integration role:** Shared decode-path utility for reading ASN.1 DER/BER blobs from BIO.
- **Risks/study notes:** Ownership/lifetime of `BUF_MEM **pb` should be confirmed in implementation.

## `sources/security/openssl/include/internal/bio.h`
- **Purpose:** Internal BIO method structure/API extensions not fully exposed publicly.
- **Important symbols/config:** `struct bio_method_st`; conversion helpers `bwrite_conv/bread_conv`; internal control codes (KTLS-related); internal flags (`BIO_FLAGS_*`); core BIO bridge APIs (`ossl_core_bio_*`).
- **Dependencies:** `<openssl/core.h>`, `<openssl/bio.h>`.
- **Integration role:** Connects legacy/new BIO methods, provider-core BIO abstraction, and KTLS control plumbing.
- **Risks/study notes:** Comment notes sync requirement with public `include/openssl/bio.h`; flag/control-value drift is high risk.

## `sources/security/openssl/include/internal/bio_addr.h`
- **Purpose:** Internal socket-address union abstraction.
- **Important symbols/config:** `union bio_addr_st` with IPv4/IPv6/UNIX members gated by build macros.
- **Dependencies:** `internal/e_os.h`, `internal/e_winsock.h`, `internal/sockets.h`.
- **Integration role:** Single storage type for network address handling in BIO/socket code.
- **Risks/study notes:** Layout and availability depend on `OPENSSL_NO_SOCK`, `OPENSSL_USE_IPV6`, `OPENSSL_NO_UNIX_SOCK`.

## `sources/security/openssl/include/internal/bio_tfo.h`
- **Purpose:** Compile-time platform policy/macros for TCP Fast Open support in socket BIOs.
- **Important symbols/config:** `OSSL_TFO_*` macros for sysctl names, socket opts, connect/send behavior across macOS/FreeBSD/Linux; explicit disabling on Windows/VMS.
- **Dependencies:** OS headers/macros (`TCP_FASTOPEN`, `OPENSSL_SYS_*`).
- **Integration role:** Normalizes per-OS TFO enablement strategy for higher-level BIO code.
- **Risks/study notes:** Heavy compile-time branching; feature availability varies by kernel version and sysctl state.

## `sources/security/openssl/include/internal/cms.h`
- **Purpose:** Internal CMS helper API.
- **Important symbols/config:** `ossl_cms_sign_encrypt(...)` (combined sign+encrypt path).
- **Dependencies:** `<openssl/cms.h>`; gated by `OPENSSL_NO_CMS`.
- **Integration role:** Internal convenience path for constructing `CMS_EnvelopedData`.
- **Risks/study notes:** Many parameters; misuse risk around flags/libctx/property query combinations.

## `sources/security/openssl/include/internal/common.h`
- **Purpose:** Broad internal common macros/utilities/constants.
- **Important symbols/config:** branch prediction (`ossl_likely/unlikely`), alignment macros, `ossl_assert`, string prefix/suffix helpers, byte-order conversion macros (`c2l`, `n2l`, etc.), path helpers, default cert/config paths.
- **Dependencies:** libc headers, `openssl/configuration.h`, `internal/e_os.h`, `internal/nelem.h`.
- **Integration role:** Foundational include reused by many internal modules.
- **Risks/study notes:** Macro-heavy low-level routines can be brittle; path behavior is OS-specific (VMS/Windows/Unix).

## `sources/security/openssl/include/internal/comp.h`
- **Purpose:** Internal compression-module hooks and SSL compression struct.
- **Important symbols/config:** cleanup functions for zlib/brotli/zstd; `struct ssl_comp_st`.
- **Dependencies:** `<openssl/comp.h>`.
- **Integration role:** Manages lifecycle of built-in compression methods and SSL compression descriptors.
- **Risks/study notes:** Compression in TLS has security/perf history; ensure usage context is controlled.

## `sources/security/openssl/include/internal/conf.h`
- **Purpose:** Internal config-module data structures and init/teardown APIs.
- **Important symbols/config:** `DEFAULT_CONF_MFLAGS`; `ossl_init_settings_st`; `conf_module_st`, `conf_imodule_st`; `ossl_config_int`, `ossl_no_config_int`.
- **Dependencies:** internal `dso.h`, `thread_once.h`, public `<openssl/conf.h>`.
- **Integration role:** Drives config module loading (static/dynamic), module link counting, and libctx-bound module instances.
- **Risks/study notes:** Dynamic module lifecycle and refcount (`links`) correctness are critical.

## `sources/security/openssl/include/internal/constant_time.h`
- **Purpose:** Constant-time primitives for comparisons, selection, swaps, lookup, and validation hooks.
- **Important symbols/config:** `constant_time_*`, `value_barrier*`, `constant_time_lookup`, `err_clear_last_constant_time`, `CONSTTIME_SECRET/DECLASSIFY`, `constish_time_true`.
- **Dependencies:** `<openssl/e_os2.h>`, optional Valgrind memcheck when `OPENSSL_CONSTANT_TIME_VALIDATION`.
- **Integration role:** Core anti-side-channel building blocks across crypto implementations.
- **Risks/study notes:** Compiler optimization interactions are explicitly managed; wrong mask assumptions or misuse can reintroduce leaks.

## `sources/security/openssl/include/internal/core.h`
- **Purpose:** Internal core method-construction orchestration for provider algorithms.
- **Important symbols/config:** `OSSL_METHOD_CONSTRUCT_METHOD`; `ossl_method_construct`; `ossl_algorithm_do_all`; libctx lock helpers.
- **Dependencies:** `<openssl/conf.h>`, `<openssl/types.h>`.
- **Integration role:** Central bridge between providers’ dispatch tables and cached method objects.
- **Risks/study notes:** Store lock/unlock callbacks and caching semantics (`force_cache`) must remain coherent.

## `sources/security/openssl/include/internal/crmf.h`
- **Purpose:** Internal CRMF ASN.1 type definition for AttributeTypeAndValue.
- **Important symbols/config:** `struct ossl_crmf_attributetypeandvalue_st` union keyed by CRMF NIDs; ASN.1 function declarations.
- **Dependencies:** `<openssl/crmf.h>`.
- **Integration role:** Internal encoding/decoding support for CRMF controls/registration info.
- **Risks/study notes:** Union member choice must match `type` OID exactly.

## `sources/security/openssl/include/internal/cryptlib.h`
- **Purpose:** Major internal crypto runtime header (global internals, libctx slots, ex_data, utils).
- **Important symbols/config:** CPU capability globals, init/cleanup hooks, libctx index constants, ex_data APIs, bsearch helpers, compression loaders.
- **Dependencies:** `internal/common.h` + many public OpenSSL headers.
- **Integration role:** Shared “internal libc” for libcrypto subsystems.
- **Risks/study notes:** Libctx index constants are contract-like; slot reuse is documented and sensitive.

## `sources/security/openssl/include/internal/dane.h`
- **Purpose:** Internal structures/macros for DANE TLSA handling.
- **Important symbols/config:** usage/selector/matching constants; `danetls_record`, `dane_ctx_st`, `ssl_dane_st`; mask helper macros.
- **Dependencies:** `<openssl/evp.h>`, safestack/X509 types.
- **Integration role:** Per-context and per-connection DANE validation state for TLS path decisions.
- **Risks/study notes:** Bitmask logic drives trust semantics; incorrect usage classification can alter verification outcomes.

## `sources/security/openssl/include/internal/deprecated.h`
- **Purpose:** Allow internal code to use APIs deprecated for public consumers.
- **Important symbols/config:** undefines `OPENSSL_NO_DEPRECATED`, sets `OPENSSL_SUPPRESS_DEPRECATED`.
- **Dependencies:** `<openssl/configuration.h>`, `<openssl/macros.h>`.
- **Integration role:** Internal compatibility shim for low-level legacy API usage.
- **Risks/study notes:** Must be first OpenSSL header included; include-order violations can break expectations.

## `sources/security/openssl/include/internal/der.h`
- **Purpose:** Internal DER tag constants and DER writer API (backwards construction via `WPACKET`).
- **Important symbols/config:** `DER_P_*`, `DER_F_*`, `DER_C_*`, `DER_NO_CONTEXT`; `ossl_DER_w_*` functions.
- **Dependencies:** `<openssl/bn.h>`, `internal/packet.h`.
- **Integration role:** Shared DER encoding helpers for internal key/cert/structure serialization.
- **Risks/study notes:** Backwards-writing model is non-obvious; call ordering (begin/end sequence) matters.

## `sources/security/openssl/include/internal/deterministic_nonce.h`
- **Purpose:** Deterministic nonce generation API (RFC 6979).
- **Important symbols/config:** `ossl_gen_deterministic_nonce_rfc6979(...)`.
- **Dependencies:** `<openssl/bn.h>`, libctx/propq for digest fetch.
- **Integration role:** Deterministic signing nonce path (e.g., ECDSA/DSA contexts).
- **Risks/study notes:** Correct digest and group order (`q`) handling is critical to signature security.

## `sources/security/openssl/include/internal/dso.h`
- **Purpose:** Internal/public-facing dynamic shared object abstraction APIs.
- **Important symbols/config:** DSO flags, filename converter/merger callbacks, load/bind/path/global lookup APIs.
- **Dependencies:** `<openssl/crypto.h>`, `internal/dsoerr.h`.
- **Integration role:** Unified dynamic loading substrate used by modules/providers and runtime probing.
- **Risks/study notes:** `DSO_global_lookup` is explicitly hazardous if modules unload.

## `sources/security/openssl/include/internal/dsoerr.h`
- **Purpose:** Generated DSO error reason-code definitions.
- **Important symbols/config:** `DSO_R_*` constants, `ossl_err_load_DSO_strings`.
- **Dependencies:** `<openssl/opensslconf.h>`, `<openssl/symhacks.h>`.
- **Integration role:** Error reporting taxonomy for DSO subsystem.
- **Risks/study notes:** Generated file; manual edits should be avoided.

## `sources/security/openssl/include/internal/e_os.h`
- **Purpose:** Internal cross-platform OS adaptation layer.
- **Important symbols/config:** error access macros, platform includes/remaps, path/list separators, secure memory availability checks, locale feature gating, cleanup destructor declarations.
- **Dependencies:** `openssl/opensslconf.h`, `openssl/e_os2.h`, `internal/numbers.h`, many OS headers.
- **Integration role:** Central portability contract for low-level I/O, process, socket, and compile behavior.
- **Risks/study notes:** Dense macro branching; subtle platform regressions likely when touching this file.

## `sources/security/openssl/include/internal/e_winsock.h`
- **Purpose:** Windows-specific winsock include/control wrapper.
- **Important symbols/config:** `_WIN32_WINNT` defaulting, include ordering for winsock headers before `windows.h`.
- **Dependencies:** Windows SDK headers.
- **Integration role:** Isolates winsock compatibility details from broader code.
- **Risks/study notes:** Include order is critical; toolchain-specific workaround (`wspiapi.h`) is documented.

## `sources/security/openssl/include/internal/ech_helpers.h`
- **Purpose:** Internal + test-visible helper APIs for ECH processing.
- **Important symbols/config:** `OSSL_ECH_MAX_INFO_LEN`; `ossl_ech_make_enc_info`; `ossl_ech_helper_get_ch_offsets`.
- **Dependencies:** basic stdint/stddef; gated by `OPENSSL_NO_ECH`.
- **Integration role:** Parses encoded ClientHello offsets and builds HPKE info inputs.
- **Risks/study notes:** Parser consumes untrusted input; offset correctness is security-sensitive.

## `sources/security/openssl/include/internal/encoder.h`
- **Purpose:** Internal formatting/printing helpers for key material.
- **Important symbols/config:** labeled BIGNUM/buffer printing, FFC param printing.
- **Dependencies:** BIO/buffer/types, `internal/ffc.h`.
- **Integration role:** Common textual output routines used by encoders/diagnostic paths.
- **Risks/study notes:** Output APIs can leak sensitive values if used in wrong contexts.

## `sources/security/openssl/include/internal/endian.h`
- **Purpose:** Compile-time/runtime endianness detection helpers.
- **Important symbols/config:** `DECLARE_IS_ENDIAN`, `IS_LITTLE_ENDIAN`, `IS_BIG_ENDIAN`, `L_ENDIAN`/`B_ENDIAN` checks.
- **Dependencies:** compiler predefined macros.
- **Integration role:** Supplies endian predicates to portable crypto code.
- **Risks/study notes:** Configuration typo exists in comment (“configarion”); macro mismatch triggers compile errors intentionally.

## `sources/security/openssl/include/internal/err.h`
- **Purpose:** Small internal error-subsystem constants/hooks.
- **Important symbols/config:** `ERR_NUM_ERRORS` ring size, `err_free_strings_int`.
- **Dependencies:** none beyond include guards.
- **Integration role:** Internal cleanup/control for ERR string tables.
- **Risks/study notes:** Small surface but widely referenced by error internals.

## `sources/security/openssl/include/internal/ffc.h`
- **Purpose:** Internal finite-field cryptography parameter/key lifecycle and validation APIs (DH/DSA shared core).
- **Important symbols/config:** `FFC_PARAMS`, validation/status flags (`FFC_CHECK_*`, `FFC_ERROR_*`), generation/validation APIs (FIPS186-2/4), named-group mapping helpers.
- **Dependencies:** BN/EVP/DH/params APIs and `internal/sizes.h`.
- **Integration role:** Canonical domain-parameter logic reused by DH/DSA provider and legacy code paths.
- **Risks/study notes:** Many flags must align with `openssl/dh.h`; mismatch can break validation semantics.

## `sources/security/openssl/include/internal/fips.h`
- **Purpose:** FIPS-module-only self-test control identifiers and helpers.
- **Important symbols/config:** `self_test_id_t` enum, `ossl_deferred_self_test`, `ossl_self_test_in_progress`, alias macros for simplified macro use.
- **Dependencies:** `<openssl/types.h>`, gated by `FIPS_MODULE`.
- **Integration role:** Maps algorithm operations to known-answer/self-test entries and runtime state checks.
- **Risks/study notes:** Enum order is contract-bound to `self_test_data.c`; changes require coordinated test data updates.

## `sources/security/openssl/include/internal/hashfunc.h`
- **Purpose:** Internal hash utility declaration.
- **Important symbols/config:** `ossl_fnv1a_hash(uint8_t *key, size_t len)`.
- **Dependencies:** `<openssl/e_os2.h>`, `<stddef.h>`.
- **Integration role:** Generic non-cryptographic hashing helper likely used by internal maps/indexing.
- **Risks/study notes:** FNV-1a is not cryptographic; use only for indexing/hash tables.

## `sources/security/openssl/include/internal/hashtable.h`
- **Purpose:** Generic internal hashtable API with type-safe macro adapters and optional RCU-aware behavior.
- **Important symbols/config:** `HT_KEY/HT_VALUE/HT_CONFIG`; key-definition and set/copy macros; type-function generation macros; CRUD/iteration/filter APIs; `ossl_ht_deref_value`, `ossl_ht_inner_value`.
- **Dependencies:** `internal/rcu.h`, `crypto/context.h`, std headers.
- **Integration role:** Reusable concurrent-ish map substrate across internal components.
- **Risks/study notes:** API mixes ownership models (RCU vs non-RCU); misuse can cause leaks/UAF; case-folding helper is ASCII/EBCDIC-aware.

## `sources/security/openssl/include/internal/hpke_util.h`
- **Purpose:** Internal HPKE constants, suite metadata types, and KDF helper APIs.
- **Important symbols/config:** `OSSL_HPKE_*` max constants; `OSSL_HPKE_{KEM,KDF,AEAD}_INFO`; suite lookup, HKDF extract/expand/labeled APIs; `ossl_kdf_ctx_create`.
- **Dependencies:** `<openssl/hpke.h>`, EVP KDF context/types.
- **Integration role:** Shared HPKE suite negotiation and key schedule mechanics.
- **Risks/study notes:** Length constants bound local buffer sizing; suite parsing/selection correctness is critical.

## `sources/security/openssl/include/internal/json_enc.h`
- **Purpose:** Internal streaming JSON encoder used by qlog.
- **Important symbols/config:** `OSSL_JSON_ENC`, flags (`SEQ`, `PRETTY`, `IJSON`), lifecycle/flush/error APIs, builder APIs for objects/arrays/fields.
- **Dependencies:** BIO, std bool/types.
- **Integration role:** Produces JSON/JSON-SEQ with minimal buffering and explicit error-state model.
- **Risks/study notes:** Partial output can escape before error detection; caller must handle `ossl_json_in_error`.

## `sources/security/openssl/include/internal/ktls.h`
- **Purpose:** Platform-specific KTLS support definitions and inline socket operations (Linux/FreeBSD).
- **Important symbols/config:** compile-time kernel-version gates; `ktls_enable/start/send_ctrl_message/read_record/sendfile` APIs; algorithm capability macros.
- **Dependencies:** OS socket/TLS kernel headers, OpenSSL TLS headers.
- **Integration role:** Low-level kernel TLS offload bridge used by BIO/SSL record layer.
- **Risks/study notes:** Behavior varies significantly by OS and kernel headers; many conditional disables (`OPENSSL_NO_KTLS_RX`, zerocopy gating).

## `sources/security/openssl/include/internal/list.h`
- **Purpose:** Intrusive doubly-linked list macro framework with debug assertions.
- **Important symbols/config:** iteration macros; `OSSL_LIST_MEMBER`; `DECLARE_LIST_OF` / `DEFINE_LIST_OF`.
- **Dependencies:** `<string.h>`, `<assert.h>`.
- **Integration role:** Zero-allocation typed list infrastructure used across internal subsystems.
- **Risks/study notes:** Intrusive design requires strict element initialization and single-list membership discipline.

## `sources/security/openssl/include/internal/mem_alloc_utils.h`
- **Purpose:** Allocation utility helpers for overflow-safe size math and error reporting.
- **Important symbols/config:** `ossl_malloc_align`; `ossl_size_mul/add`; allocation error reporters (`ossl_report_alloc_err*`).
- **Dependencies:** `internal/common.h`, `internal/safe_math.h`, ERR/cryptoerr headers.
- **Integration role:** Standardizes safe allocation calculations and error signaling.
- **Risks/study notes:** Designed to avoid recursive ERR-state allocation loops; callers should propagate boolean returns rigorously.

## `sources/security/openssl/include/internal/namemap.h`
- **Purpose:** Internal name↔numeric ID map API.
- **Important symbols/config:** create/free/add/lookups (`name2num`, `num2name`), bulk add with separators, `ossl_namemap_stored`.
- **Dependencies:** `internal/cryptlib.h`.
- **Integration role:** Central alias resolution for algorithm naming across providers/fetch machinery.
- **Risks/study notes:** One-to-many number→name model; callers must handle canonical-name ambiguity.

## `sources/security/openssl/include/internal/nelem.h`
- **Purpose:** Array length helper macro.
- **Important symbols/config:** `OSSL_NELEM(x)`.
- **Dependencies:** none.
- **Integration role:** Small utility for compile-time array sizing.
- **Risks/study notes:** Works only on actual arrays, not pointers.

## `sources/security/openssl/include/internal/numbers.h`
- **Purpose:** Portable integer limits/constants fallback and type extension helpers.
- **Important symbols/config:** `__MAXINT__/__MININT__/__MAXUINT__`, `INT*_MAX` fallbacks, `UINT32_C/UINT64_C` ABI-specific definitions, optional `int128_t`, `SIZE_MAX`, `OSSL_INTMAX_MAX`.
- **Dependencies:** `<limits.h>`.
- **Integration role:** Shields internals from platform/header inconsistencies.
- **Risks/study notes:** Assumes known integer encodings; unknown encoding triggers hard compile error by design.

## `sources/security/openssl/include/internal/o_dir.h`
- **Purpose:** Portable directory iteration abstraction.
- **Important symbols/config:** opaque `OPENSSL_DIR_CTX`, `OPENSSL_DIR_read`, `OPENSSL_DIR_end`.
- **Dependencies:** none in header.
- **Integration role:** Internal file-system scanning utility wrapper.
- **Risks/study notes:** `OPENSSL_DIR_read` overloads EOF vs error via `errno==0` convention.

## `sources/security/openssl/include/internal/packet.h`
- **Purpose:** Core packet parsing/writing utilities (`PACKET` for read, `WPACKET` for write).
- **Important symbols/config:** extensive inline readers (`PACKET_get_*`), length-prefixed subpacket parsing, memory dup/copy helpers; writable packet API with subpacket and length-prefix management.
- **Dependencies:** BN/buffer/crypto/e_os2 headers, `internal/numbers.h`.
- **Integration role:** Foundational binary protocol codec layer used in TLS/QUIC/ASN.1-adjacent internals.
- **Risks/study notes:** Extremely central; boundary checks are explicit, but caller sequencing errors can still cause logic bugs.

## `sources/security/openssl/include/internal/packet_quic.h`
- **Purpose:** QUIC-specific extensions to `PACKET`/`WPACKET`.
- **Important symbols/config:** QUIC varint decode/peek/skip, QUIC length-prefixed packet helpers, QUIC subpacket writer APIs.
- **Dependencies:** `internal/packet.h`, `internal/quic_vlint.h`; gated by `OPENSSL_NO_QUIC`.
- **Integration role:** Normalizes QUIC wire integer/vector parsing/writing.
- **Risks/study notes:** Minimal-encoding checks available but optional; caller must enforce protocol strictness as needed.

## `sources/security/openssl/include/internal/param_build_set.h`
- **Purpose:** Helpers to populate `OSSL_PARAM_BLD` and aligned parameter storage blocks.
- **Important symbols/config:** `OSSL_PARAM_ALIGNED_BLOCK`, block size helpers, `ossl_param_build_set_*` functions.
- **Dependencies:** safestack, param_build, `internal/cryptlib.h`.
- **Integration role:** Simplifies consistent parameter construction for provider-facing operations.
- **Risks/study notes:** Correct secure-buffer alignment/size handling is important for sensitive material.

## `sources/security/openssl/include/internal/params.h`
- **Purpose:** Utilities for extracting and concatenating octet-string parameters.
- **Important symbols/config:** `ossl_param_get1_octet_string*`, `ossl_param_get1_concat_octet_string`.
- **Dependencies:** `<openssl/params.h>`.
- **Integration role:** Common parameter-decoding convenience layer.
- **Risks/study notes:** Return semantics include `-1` for “no matching param” in one API; callers must distinguish from failure.

## `sources/security/openssl/include/internal/passphrase.h`
- **Purpose:** Passphrase callback bridging/caching framework across callback styles.
- **Important symbols/config:** `ossl_passphrase_data_st` (explicit/pem/OSSL/UI modes), set/get functions, caching toggles, callback adapters.
- **Dependencies:** `<openssl/ui.h>`.
- **Integration role:** Unified passphrase acquisition path for encoder/decoder/provider-facing APIs.
- **Risks/study notes:** Cached passphrase lifecycle/clearing is sensitive; verify+decode callback separation matters.

## `sources/security/openssl/include/internal/priority_queue.h`
- **Purpose:** Generic priority queue API with typed wrapper macros.
- **Important symbols/config:** `OSSL_PQUEUE` APIs (`push/pop/peek/remove/reserve`) and `DEFINE_PRIORITY_QUEUE_OF`.
- **Dependencies:** stdlib, `<openssl/e_os2.h>`.
- **Integration role:** Reusable heap-like queue for scheduling/ordering needs.
- **Risks/study notes:** Type wrappers rely on casts/macros; comparison function correctness defines queue behavior.

## `sources/security/openssl/include/internal/property.h`
- **Purpose:** Internal property parsing/matching and method-store APIs for algorithm fetch.
- **Important symbols/config:** property parser/query matcher, `OSSL_METHOD_STORE` add/fetch/cache APIs, global properties access/merge/stringify.
- **Dependencies:** `internal/cryptlib.h`.
- **Integration role:** Core of provider property-based algorithm selection/caching.
- **Risks/study notes:** Property cache consistency and lock discipline are key to correctness/performance.

## `sources/security/openssl/include/internal/propertyerr.h`
- **Purpose:** Generated property parser error reason codes.
- **Important symbols/config:** `PROP_R_*` constants, `ossl_err_load_PROP_strings`.
- **Dependencies:** openssl conf/symhacks headers.
- **Integration role:** Structured diagnostics for property parse failures.
- **Risks/study notes:** Generated artifact; update through generator pipeline, not manual edits.

## `sources/security/openssl/include/internal/provider.h`
- **Purpose:** Internal provider object lifecycle/activation/query APIs.
- **Important symbols/config:** provider find/new/free/upref, activate/deactivate, fallback handling, dispatch and param query wrappers, child-provider hooks.
- **Dependencies:** `<openssl/core*.h>`, `internal/dso.h`, `internal/symhacks.h`.
- **Integration role:** Central runtime manager for built-in and module providers.
- **Risks/study notes:** Refcount/parent-child activation interplay is complex and high impact.

## `sources/security/openssl/include/internal/qlog.h`
- **Purpose:** QUIC qlog core interface and event-building macros.
- **Important symbols/config:** event enum generation via `qlog_events.inc`, `QLOG_TRACE_INFO`, sink/filter/config APIs, begin/end macros, field emitters.
- **Dependencies:** SSL, internal QUIC/time types; disabled by `OPENSSL_NO_QLOG`.
- **Integration role:** Structured QUIC telemetry output pipeline (JSON via encoder backend).
- **Risks/study notes:** Macro-based scoped logging requires correct begin/end pairing.

## `sources/security/openssl/include/internal/qlog_event_helpers.h`
- **Purpose:** Typed helper emitters for common qlog QUIC events.
- **Important symbols/config:** functions for connection_started/state_updated/closed, packet_sent/received, packet_lost.
- **Dependencies:** `internal/qlog.h` plus QUIC channel/TXPIM/record/wire headers.
- **Integration role:** Keeps event serialization logic centralized and consistent.
- **Risks/study notes:** Must track evolving event schema and wire struct changes.

## `sources/security/openssl/include/internal/qlog_events.inc`
- **Purpose:** Declarative list of qlog events consumed by macro expansion.
- **Important symbols/config:** `QLOG_EVENT(...)` entries for connectivity/transport/recovery.
- **Dependencies:** Included into enum-generation site(s).
- **Integration role:** Single source of event-type definitions.
- **Risks/study notes:** Add/remove/order changes affect enum values and filtering behavior.

## `sources/security/openssl/include/internal/quic_ackm.h`
- **Purpose:** QUIC ACK manager API/state interfaces (loss detection, ACK generation, PTO probing).
- **Important symbols/config:** `OSSL_ACKM_TX_PKT`, `OSSL_ACKM_RX_PKT`, callbacks/deadlines/probe info, packet-space discard, pseudo-loss marker, PTO/largest-acked queries.
- **Dependencies:** QUIC stat/cc/types/wire/time/list headers.
- **Integration role:** Central reliability/loss/ack timing engine feeding congestion control and retransmission logic.
- **Risks/study notes:** State machine is intricate; callback contracts and PN-space handling are correctness-critical.

## `sources/security/openssl/include/internal/quic_cc.h`
- **Purpose:** Abstract congestion-control interface for QUIC plus built-in method declarations.
- **Important symbols/config:** `OSSL_CC_METHOD` vtable, ack/loss/ecn info structs, option names (`OSSL_CC_OPTION_*`), `ossl_cc_dummy_method`, `ossl_cc_newreno_method`.
- **Dependencies:** params, time, QUIC predefs.
- **Integration role:** Pluggable CC policy behind ACKM/transport machinery.
- **Risks/study notes:** Requires strict sequencing (`on_data_lost` + `on_data_lost_finished`) to preserve intended event grouping.

## `sources/security/openssl/include/internal/quic_cfq.h`
- **Purpose:** QUIC control-frame queue API (priority-ordered, retransmission-aware).
- **Important symbols/config:** `QUIC_CFQ_ITEM` handle, states (`NEW/TX`), `UNRELIABLE` flag, add/mark_lost/release APIs, priority iteration per PN space.
- **Dependencies:** SSL, QUIC types/predefs.
- **Integration role:** Manages scheduling and replay policy of control frames for packet assembly.
- **Risks/study notes:** Lifetime ownership delegated via free callback; retransmission state transitions must be consistent with TXPIM/ACK outcomes.

