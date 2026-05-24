# Research: sources/security/openssl/ssl/quic/quic_thread_assist.c

Source group: `group-027072-23578d9088e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/ssl/quic/quic_rx_depack.c`

- **Purpose:** Core QUIC inbound frame depacketizer; validates frame legality by packet type/encryption level, decodes frames, updates channel/stream/flow-control/ACK subsystems, and raises protocol errors.
- **Important symbols/config:** `ossl_quic_handle_frames`, `depack_process_frames`, per-frame handlers (`depack_do_frame_*`), `depack_do_implicit_stream_create`; ACK-eliciting detection is centralized before per-frame dispatch.
- **Dependencies:** QUIC wire codec, ACK manager (`ackm`), stream map/state, RX/TX flow control (`rxfc/txfc`), packetiser ACK scheduling, channel error handling, CFQ frame queueing.
- **Integration role:** Sits between decrypted packet receive (`OSSL_QRX_PKT`) and all higher transport state machines; after parsing, reports packet/frame metadata to ACKM and optional `msg_callback`.
- **Risks:** Very large switch-based policy matrix (easy drift vs RFC rules); key-update ACK checks are subtle; TODO/non-final behavior exists (`PATH_RESPONSE` multipath integration, `RETIRE_CONN_ID` server note); dynamic alloc on ACK ranges/PATH response is failure-sensitive.
- **Study notes:** Track “frame valid in packet type” rules first, then state transitions (`stream recv/send states`, `rxfc` errors), then ACKM interactions (`is_ack_eliciting`, `ossl_ackm_on_rx_packet`).

## `sources/security/openssl/ssl/quic/quic_sf_list.c`

- **Purpose:** Gap-aware ordered list of received stream-frame ranges backing reassembly/storage migration.
- **Important symbols/config:** `SFRAME_LIST`, internal `STREAM_FRAME`, `ossl_sframe_list_insert/peek/drop_frames/lock_head/move_data`; optional zeroization via `fl->cleanse`.
- **Dependencies:** `UINT_RANGE`/uint-set semantics, `OSSL_QRX_PKT` refcount lifecycle.
- **Integration role:** Receives overlapping/out-of-order frame data, preserves sparse ranges, supports consumers moving data out (e.g., to contiguous storage) while maintaining range invariants.
- **Risks:** Correctness depends on ordering/invariant assumptions (many `assert`s); overlap replacement logic is subtle; cleansing casts away `const` on stored data pointer.
- **Study notes:** Focus on insert path (tail fast-path vs overlap replacement), then `move_data` merge behavior and packet-release timing.

## `sources/security/openssl/ssl/quic/quic_srt_gen.c`

- **Purpose:** Stateless reset token generator using HMAC-SHA256 keyed by process/config key material.
- **Important symbols/config:** `QUIC_SRT_GEN`, `ossl_quic_srt_gen_new/free/calculate_token`; truncates SHA-256 output to QUIC token size.
- **Dependencies:** EVP MAC (`HMAC`), digest param `SHA256`.
- **Integration role:** Supplies deterministic tokens for CID/stateless-reset machinery.
- **Risks:** Security depends on key secrecy/rotation policy outside this file; shared `EVP_MAC_CTX` implies external synchronization if used concurrently.
- **Study notes:** Note re-init-per-call (`EVP_MAC_init(..., NULL,0,NULL)`) and output-length checks before truncation.

## `sources/security/openssl/ssl/quic/quic_srtm.c`

- **Purpose:** Manager for mapping stateless reset tokens to connection identity (`opaque`, `seq_num`) and reverse lookups.
- **Important symbols/config:** `QUIC_SRTM`, `SRTM_ITEM`, dual lhashes (`items_fwd` by opaque, `items_rev` by blinded token), sorted collision chains, `BLINDED_SRT_LEN=16`, `alloc_failed` sticky fail mode.
- **Dependencies:** OpenSSL lhash, EVP cipher, RNG; AES-128-ECB used as keyed permutation for token blinding.
- **Integration role:** Per-port registry for all live CID tokens; supports add/remove/cull/lookup and fuzz-only consistency checks.
- **Risks:** Partial-update failure handling intentionally leaves recoverable “only free is valid” state; complexity in dual-index consistency; not internally locked.
- **Study notes:** Understand add/remove symmetry and head-replacement logic in both maps; `srtm_check_lh` behavior is key to failure semantics.

## `sources/security/openssl/ssl/quic/quic_sstream.c`

- **Purpose:** QUIC send-stream buffer/state tracker for new/in-flight/acked byte ranges and FIN handling.
- **Important symbols/config:** `QUIC_SSTREAM`, ring buffer, `new_set`/`acked_set`; APIs for append, frame extraction, transmit/loss/ack marks, FIN lifecycle.
- **Dependencies:** ring buffer, uint-set range operations, QUIC stream frame structs.
- **Integration role:** Feeds packetizer with retransmission-aware contiguous chunks, tracks completion/ack status for stream-map state transitions.
- **Risks:** Two-copy design (app->sstream, then encryption) can pressure memory; out-of-order ACK culling is intentionally conservative; correctness hinges on set invariants.
- **Study notes:** Read `ossl_quic_sstream_get_stream_frame` + mark_* APIs together to understand retransmission and FIN resend behavior.

## `sources/security/openssl/ssl/quic/quic_statm.c`

- **Purpose:** RTT estimator implementation per QUIC recovery model.
- **Important symbols/config:** `ossl_statm_update_rtt`, `ossl_statm_init`, `K_INITIAL_RTT` = 333ms; tracks `latest/min/smoothed/variance`.
- **Dependencies:** OpenSSL time arithmetic helpers.
- **Integration role:** Provides RTT inputs to pacing/recovery/flow-control retirement timing consumers.
- **Risks:** Caller must enforce context-specific ACK delay constraints (`max_ack_delay`) before calling.
- **Study notes:** First-sample init path differs from steady-state EWMA updates; adjusted RTT only subtracts ack delay when above min+delay threshold.

## `sources/security/openssl/ssl/quic/quic_stream_map.c`

- **Purpose:** Central stream registry plus stream send/recv state machine orchestration, active scheduling, accept queueing, and GC.
- **Important symbols/config:** `QUIC_STREAM_MAP`, lhash by stream ID, circular lists (`active`, `accept`, `ready_for_gc`), round-robin iterator, many `notify_*` transition APIs.
- **Dependencies:** stream objects, `sstream/rstream`, channel callbacks, flow controllers, stream-limit callback.
- **Integration role:** Connects protocol events (frames/acks/app reads-writes) to lifecycle transitions and scheduler visibility.
- **Risks:** High state complexity and cross-coupled flags (`want_*`, shutdown flush, GC readiness); invariants rely on disciplined caller sequencing.
- **Study notes:** Start with `ossl_quic_stream_map_update_state`; it is the activation/GC decision hub and explains most side effects.

## `sources/security/openssl/ssl/quic/quic_thread_assist.c`

- **Purpose:** Optional helper thread that wakes on reactor deadlines and ticks channel work.
- **Important symbols/config:** `assist_thread_main`, init/start, async stop, join/wait, deadline-change notify; built out when `OPENSSL_NO_QUIC_THREAD_ASSIST` is defined.
- **Dependencies:** channel mutex/engine/reactor, OpenSSL thread+condvar APIs, realtime deadline conversion.
- **Integration role:** Offloads periodic `reactor_tick` progression without requiring caller-driven ticks.
- **Risks:** Locking/join sequence is delicate (temporarily unlocks mutex before join); misuse outside expected lock discipline can deadlock.
- **Study notes:** Follow teardown flag + condvar signal path to understand safe shutdown ordering.

## `sources/security/openssl/ssl/quic/quic_tls.c`

- **Purpose:** QUIC-TLS handshake adapter implementing a custom TLS record layer that maps handshake/alert traffic to QUIC crypto-stream callbacks.
- **Important symbols/config:** `QUIC_TLS`, internal `OSSL_RECORD_LAYER`, `QUIC_TLS_FATAL`, `ossl_quic_tls_configure/tick`, transport-parameter custom extension callbacks, early-data toggles.
- **Dependencies:** libssl internals, record method interface, QUIC error mapping, callback contract in `QUIC_TLS_ARGS`.
- **Integration role:** Bridge between TLS 1.3 handshake engine and QUIC transport (secrets, crypto stream I/O, alerts, TP exchange, handshake completion signal).
- **Risks:** Assumes strict callback behavior and retry semantics; “never-called” record-method entries hard-fail if call paths change; internal/external QUIC modes differ in error capture behavior.
- **Study notes:** Read `quic_new_record_layer` and `ossl_quic_tls_tick` first; they define handshake control flow and secret emission.

## `sources/security/openssl/ssl/quic/quic_tls_api.c`

- **Purpose:** Public API glue for non-OpenSSL QUIC stacks to wire QUIC-TLS callbacks into an `SSL` object.
- **Important symbols/config:** `SSL_set_quic_tls_cbs`, `SSL_set_quic_tls_transport_params`, `SSL_set_quic_tls_early_data_enabled`, dispatch parser `tls_callbacks_from_dispatch`.
- **Dependencies:** SSL connection internals, QUIC TLS core (`ossl_quic_tls_*`), OSSL_DISPATCH callback IDs.
- **Integration role:** Normalizes externally provided callback table into internal `QUIC_TLS_ARGS` wrappers and configures QUIC record layer.
- **Risks:** Strict all-callbacks-required contract; runtime failures if called on wrong SSL type/state.
- **Study notes:** Verify callback ABI mapping carefully; wrappers mostly forward to `sc->qtcb.*` with `sc->qtarg`.

## `sources/security/openssl/ssl/quic/quic_trace.c`

- **Purpose:** Human-readable QUIC trace formatter for `msg_callback` (datagrams, packets, frames).
- **Important symbols/config:** `ossl_quic_trace`, per-frame decode/print helpers, packet header decoding with channel short-header CID length.
- **Dependencies:** BIO output, QUIC wire decoders, SSL/QUIC channel accessors.
- **Integration role:** Debug/diagnostic visibility tool, not transport logic.
- **Risks:** Decoder failures produce trace errors; unknown/new frame types currently fail trace path; implicit stream length cannot always be displayed.
- **Study notes:** Good reference map for frame field semantics; cross-check with depacketizer for legality vs pure decoding.

## `sources/security/openssl/ssl/quic/quic_tserver.c`

- **Purpose:** QUIC test-server harness wrapping engine/port/channel/TLS for integration tests and protocol mutation scenarios.
- **Important symbols/config:** `QUIC_TSERVER`, constructor wiring (`engine`, `port`, incoming channel), ALPN selection callback, read/write/conclude/stream creation/pop APIs, mutator hooks.
- **Dependencies:** QUIC engine/port/channel/reactor/statm/stream-map, SSL_CTX/SSL, network BIOs.
- **Integration role:** Provides controllable server-side test endpoint with tick-driven progression and convenience APIs around stream and connection state.
- **Risks:** Ownership assumptions are test-oriented (ctx/BIO lifecycle coupling); behavior intentionally permissive in some test paths (e.g., read before client stream exists).
- **Study notes:** Constructor/destructor ownership paths and `ossl_quic_tserver_tick`-centric model are key to understanding how tests drive state.

