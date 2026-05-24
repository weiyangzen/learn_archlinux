# Research: sources/security/openssl/ssl/record/record_local.h

Source group: `group-027074-9abcc425b850`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/ssl/record/build.info`

**Purpose**
- Build recipe for the `ssl/record` subtree, wiring TLS/DTLS record-layer C sources into `libssl`.

**Important symbols/config**
- `SUBDIRS=methods`: includes record-method implementations under `methods/`.
- Conditional `AESDEF` selection based on `asm` availability and target `asm_arch`.
- `SOURCE[../../libssl]`: adds `rec_layer_s3.c` and `rec_layer_d1.c` to `libssl`.
- `DEFINE[../../libssl]=$AESDEF`: injects `AES_ASM` define for eligible x86/x86_64 builds.

**Dependencies**
- OpenSSL unified build system variables (`$disabled{asm}`, `$target{asm_arch}`).
- Assembly capability for multiblock optimization paths (comment references `rec_layer_s3.c`).

**Integration role**
- Controls whether record-layer code compiles with assembly-accelerated AES-related paths.

**Risks**
- Misdetected asm arch/flags can silently disable performance paths or produce build mismatches across targets.

**Study notes**
- Correlate `AES_ASM` use sites in record code to understand exact performance-sensitive branches.

---

## `sources/security/openssl/ssl/record/rec_layer_d1.c`

**Purpose**
- DTLS-specific record I/O logic: buffering/reordering behavior, alert handling, epoch transitions, and writes.

**Important symbols/config**
- Lifecycle: `DTLS_RECORD_LAYER_new/free/clear`.
- Reorder buffering: `dtls_buffer_record`, `dtls_unbuffer_record` using `pqueue` keyed by `seq_num`.
- Main read path: `dtls1_read_bytes`.
- Write path: `dtls1_write_bytes`, `do_dtls1_write`.
- Epoch management: `dtls1_increment_epoch`, `dtls1_get_epoch`.
- DOS cap: buffered app-data queue limited to 100 entries.
- Optional plaintext cleansing via `SSL_OP_CLEANSE_PLAINTEXT`.
- SCTP-specific branches guarded by `OPENSSL_NO_SCTP`.

**Dependencies**
- `ssl_local.h`, `record_local.h`, packet parser (`PACKET_*`), unwrap helpers, BIO/SCTP controls.
- Record-method interface via `sc->rlayer.rrlmethod/wrlmethod`.
- State machine hooks (`ossl_statem_*`, handshake callbacks).
- DTLS retransmit/timeout helpers (`dtls1_handle_timeout`, `dtls1_retransmit_buffered_messages`).

**Integration role**
- Handles DTLS packet reordering and CCS/Finished edge cases without immediate connection teardown.
- Bridges record-layer outputs into handshake/application state machine behavior.

**Risks**
- Complex control flow with `goto start` and retry state transitions is regression-prone.
- Memory ownership split (`rechandle == NULL` means local allocation) must stay consistent with `ssl_release_record`.
- Queue cap prevents unbounded growth but can drop/reject buffered packets under heavy reordering.
- Alert-path behavior differs for SCTP; subtle shutdown timing issues possible.

**Study notes**
- Trace one path each for: reordered app data between CCS/Finished, close_notify on SCTP, repeated FINISHED retransmit.
- Compare semantics with `ssl3_read_bytes` to isolate DTLS-only exceptions.

---

## `sources/security/openssl/ssl/record/rec_layer_s3.c`

**Purpose**
- Core TLS/SSLv3-style record-layer orchestration for non-DTLS: read/write loops, pending logic, alert processing, and dynamic record-method selection/instantiation.

**Important symbols/config**
- Record-layer state API: `RECORD_LAYER_init/clear/reset`, `*_pending`.
- Early data accounting: `ossl_get_max_early_data`, `ossl_early_data_count_ok`.
- I/O primitives: `ssl3_read_bytes`, `ssl3_write_bytes`, `ssl_release_record`.
- Record-layer return normalization: `ossl_tls_handle_rlayer_return`.
- Custom and automatic method selection: `ossl_ssl_set_custom_record_layer`, `ssl_select_next_record_layer`.
- RL creation and switch: `ssl_set_new_record_layer`, `ssl_post_record_layer_select`.
- Dispatch wrappers exposed to record methods: msg callback, security callback, padding callback.
- KTLS conditional selection (`OPENSSL_NO_KTLS` guard).

**Dependencies**
- `record.h` structures/contracts, OpenSSL record-method provider API (`OSSL_RECORD_METHOD`, `OSSL_PARAM`, `OSSL_DISPATCH`).
- SSL state machine, BIO chain handling, session/early-data metadata.
- Optional KTLS and DTLS-specific epoch interactions during method setup.

**Integration role**
- Central adapter between libssl handshake/application logic and pluggable record implementations.
- Enforces protocol invariants (unexpected records, CCS timing, alert semantics, EOF handling).

**Risks**
- High branching complexity across TLS versions, early data, retry modes, and shutdown paths.
- Partial write bookkeeping (`wpend_*`, `wnum`) is correctness-critical for nonblocking I/O.
- Record-method migration/fallback logic can be fragile if provider methods incompletely implement params/callbacks.
- Security-sensitive behavior concentrated in alert/error mapping and unexpected EOF policy.

**Study notes**
- Map call graph around `ssl_set_new_record_layer` and `ssl3_read_bytes` first; these are the main integration choke points.
- Validate invariants around `curr_rec/num_recs` before/after record-layer switches.
- Track how early-data limits are enforced on both read and write sides.

---

## `sources/security/openssl/ssl/record/record.h`

**Purpose**
- Internal header defining record-layer data structures and APIs used by libssl internals.

**Important symbols/config**
- Core structs: `TLS_RECORD`, `DTLS_RECORD_LAYER`, `RECORD_LAYER`.
- Constants/macros: `SEQ_NUM_SIZE`, `RECORD_LAYER_set/get_read_ahead`, `HANDLE_RLAYER_READ_RETURN`, `HANDLE_RLAYER_WRITE_RETURN`.
- Public-to-libssl internal function declarations for TLS/DTLS read/write, record switching, epoch handling, and return handling.
- Callback function ID definitions for record-method dispatch (`OSSL_FUNC_RLAYER_*`).

**Dependencies**
- `internal/recordmethod.h`, `internal/statem.h`, `openssl/core_dispatch.h`.
- SSL internal types (`SSL_CONNECTION`, `SSL_COMP`, EVP types, BIO).

**Integration role**
- Contract boundary between record-layer implementation files and the rest of libssl.
- Encodes ownership model (`rechandle` vs `allocdata`) and pipeline buffering model (`tlsrecs[SSL_MAX_PIPELINES]`).

**Risks**
- Header documents structs as private/opaque, but they are directly shared internally; accidental cross-layer coupling is easy.
- Any field semantic drift (e.g., `handshake_fragment_len`, `wpend_tot`) can break read/write retry correctness.

**Study notes**
- Use as canonical schema when reading `rec_layer_s3.c` and `rec_layer_d1.c`; most subtle logic depends on these fields.

---

## `sources/security/openssl/ssl/record/record_local.h`

**Purpose**
- Private, minimal record-layer-local definitions.

**Important symbols/config**
- `MAX_WARN_ALERT_COUNT 5`: threshold for consecutive warning alerts before fataling.

**Dependencies**
- Included by record-layer implementation files only.

**Integration role**
- Centralizes anti-abuse threshold used in alert handling paths (`ssl3_read_bytes`, `dtls1_read_bytes`).

**Risks**
- Threshold tuning affects interoperability vs. alert-flood resilience tradeoff.

**Study notes**
- Search all uses of `MAX_WARN_ALERT_COUNT` when evaluating alert-flood behavior or protocol compatibility adjustments.

