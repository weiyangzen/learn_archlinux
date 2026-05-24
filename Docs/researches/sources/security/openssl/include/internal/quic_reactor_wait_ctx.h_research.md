# Research: sources/security/openssl/include/internal/quic_reactor_wait_ctx.h

Source group: `group-027021-f8b3a417a7d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/include/internal/quic_channel.h`
- **Purpose:** Declares `QUIC_CHANNEL`, the core per-connection QUIC state machine separated from libssl public API objects (e.g. `QUIC_CONNECTION` personality layer).
- **Key symbols/config:** Locking contract markers (`QUIC_NEEDS_LOCK`, `QUIC_TAKES_LOCK`, `QUIC_ACQUIRES_LOCK`), channel lifecycle states (`IDLE`→`ACTIVE`→terminating/terminated), `QUIC_CHANNEL_ARGS`, and `QUIC_TERMINATE_CAUSE`.
- **Dependencies & integration:** Central integration point tying together port/engine/reactor, stream map, record RX/TX (`OSSL_QRX`), CID/token managers, qlog, TLS handle, transport parameter getters/setters, and connection event entry points.
- **Risks / study notes:** Many APIs rely on unchecked mutex preconditions; termination semantics are “first error wins”; large API surface includes test-only mutators/diagnostics, so call-site discipline and role separation (port-only/channel-only calls) are important.

### `sources/security/openssl/include/internal/quic_demux.h`
- **Purpose:** Defines QUIC datagram demultiplexer that receives UDP datagrams, extracts first-packet DCID, and dispatches via callback.
- **Key symbols/config:** `QUIC_URXE` (unprocessed RX entry) structure, URXE list helpers, default handler, pump return codes (`OK`, `TRANSIENT_FAIL`, `PERMANENT_FAIL`), reinject/release contract.
- **Dependencies & integration:** Uses BIO recv APIs, `BIO_ADDR`, `OSSL_TIME`, list infra; routing policy is external (typically LCIDM + QRX), not embedded in demux.
- **Risks / study notes:** Ownership transfer is strict (callback must eventually reinject/release URXE); only first packet header is examined, so downstream QRX must enforce same-DCID and deeper validation.

### `sources/security/openssl/include/internal/quic_engine.h`
- **Purpose:** Root QUIC event domain object managing ports/channels, reactor timing, and shared mutex/time context.
- **Key symbols/config:** `QUIC_ENGINE_ARGS` (`libctx`, `propq`, external `CRYPTO_MUTEX`, reactor flags), engine create/free, port creation, time callbacks, poll descriptor update.
- **Dependencies & integration:** Parent of `QUIC_PORT`; exposes reactor, libctx/propq, and time abstraction used by lower layers.
- **Risks / study notes:** Mutex lifetime must outlive engine and children; fake-time vs real-time conversion matters for timeout correctness and tests.

### `sources/security/openssl/include/internal/quic_error.h`
- **Purpose:** Small QUIC error mapping helper.
- **Key symbols/config:** Convenience crypto error macros from TLS alerts (`UNEXPECTED_MESSAGE`, `MISSING_EXT`, `NO_APP_PROTO`), `ossl_quic_err_to_string`.
- **Dependencies & integration:** Bridges `<openssl/quic.h>` error namespace with internal TLS alert usage.
- **Risks / study notes:** Primarily translation; correctness depends on consistent error-space usage (transport vs crypto/app).

### `sources/security/openssl/include/internal/quic_fc.h`
- **Purpose:** TX/RX flow-control primitives for connection-level and stream-level QUIC flow control.
- **Key symbols/config:** `QUIC_TXFC` (`swm/cwm`, blocked flag), `QUIC_RXFC` (window/autotune fields, error tracking, parent linkage), APIs for credit consume/bump, retire handling, final-size/error queries.
- **Dependencies & integration:** Used by stream/stream-map/packetizer; RXFC needs time callback and RTT input for window autotuning.
- **Risks / study notes:** Caller must pair frame/retire events correctly; overspending credit returns nonfatal error signal but indicates serious bug; must check RXFC error flags after updates.

### `sources/security/openssl/include/internal/quic_fifd.h`
- **Purpose:** Frame-in-flight dispatcher coordinating sent-frame lifecycle with ACK/loss handling.
- **Key symbols/config:** `QUIC_FIFD` carries pointers/callbacks for stream lookup, frame regen/confirm, stream-updated notifications, and qlog accessor.
- **Dependencies & integration:** Sits between ACKM/TXPIM/CFQ and stream send buffers to regenerate lost frames and confirm acked frames.
- **Risks / study notes:** Callback contracts are central; wrong stream-id/pn-space handling can break retransmission behavior.

### `sources/security/openssl/include/internal/quic_lcidm.h`
- **Purpose:** Local CID manager for RX-side routing (DCID→connection identity mapping).
- **Key symbols/config:** ODCID enrollment/retirement, initial/new CID generation, retirement processing with `retire_prior_to`, lookup by CID, `LCIDM_ODCID_SEQ_NUM`, debug add/remove.
- **Dependencies & integration:** Works with demux/channel/port for routing; interoperates with NEW_CONNECTION_ID/RETIRE_CONNECTION_ID frames.
- **Risks / study notes:** ODCID is special (peer-chosen length, min 8 bytes, no normal seqnum); lifecycle synchronization with demux registrations/unregistrations is critical.

### `sources/security/openssl/include/internal/quic_port.h`
- **Purpose:** Represents one UDP socket context containing zero or more channels, under an engine.
- **Key symbols/config:** `QUIC_PORT_ARGS` (engine, server SSL construction hook, `channel_ctx`, multi-conn mode, address validation), outgoing/incoming channel creation, BIO setters/getters, subtick, incoming queue APIs.
- **Dependencies & integration:** Binds engine/reactor/demux to channels; owns transport-parameter defaults propagated to channels.
- **Risks / study notes:** Legacy incoming-channel path for test server is transitional; addressed/unaddressed mode and BIO epoch changes affect polling and routing behavior.

### `sources/security/openssl/include/internal/quic_predef.h`
- **Purpose:** Forward declarations for most internal QUIC types.
- **Key symbols/config:** Typedefs for engine/port/channel/stream/reactor/record-layer and related objects.
- **Dependencies & integration:** Reduces include coupling/cycles across internal headers.
- **Risks / study notes:** Pure declaration layer; incorrect include ordering elsewhere can still cause incomplete-type misuse.

### `sources/security/openssl/include/internal/quic_rcidm.h`
- **Purpose:** Remote CID manager for TX-side CID selection policy.
- **Key symbols/config:** Add RCIDs from initial/retry/NEW_CONN_ID, handshake/packet-sent signals, roll requests, preferred TX DCID query/changed flag, retire queue pop/peek.
- **Dependencies & integration:** Per-connection component used by channel/packetizer to choose outgoing DCID and schedule RETIRE_CONNECTION_ID frames.
- **Risks / study notes:** Retirement queue only signals eligibility; caller must delay actual RETIRE frame based on RTT/in-flight safety.

### `sources/security/openssl/include/internal/quic_reactor.h`
- **Purpose:** Core async I/O reactor abstraction plus blocking-adaptation layer.
- **Key symbols/config:** `QUIC_TICK_RESULT`, `QUIC_REACTOR` fields (poll descriptors, deadline, notifier, desired R/W flags), `ossl_quic_reactor_tick`, `block_until_pred`, blocking-section enter/leave APIs, notifier flag.
- **Dependencies & integration:** Used by engine/port/channel and SSL blocking semantics; depends on BIO poll descriptors, mutex/condvar, optional notifier.
- **Risks / study notes:** Blocking-section API is non-recursive per-thread; misuse can deadlock; mutex preconditions are explicit but unchecked.

### `sources/security/openssl/include/internal/quic_reactor_wait_ctx.h`
- **Purpose:** Utility to make reactor blocking-section tracking safely “recursive” at call-site level.
- **Key symbols/config:** `QUIC_REACTOR_WAIT_CTX`, enter/leave bookkeeping per `(thread, reactor)` via list-based slots.
- **Dependencies & integration:** Wraps `ossl_quic_reactor_(enter/leave)_blocking_section` for scenarios like `SSL_poll` spanning many SSL objects/reactors.
- **Risks / study notes:** Requires balanced enter/leave before cleanup; mismatches break notifier bookkeeping and can stall cross-thread wakeups.

### `sources/security/openssl/include/internal/quic_record_rx.h`
- **Purpose:** QUIC record-layer RX API: packet decryption, packet buffering, key lifecycle, and key update handling.
- **Key symbols/config:** `OSSL_QRX_ARGS`, `OSSL_QRX_PKT`, secret provisioning/discard, read/release/refcount APIs, late-validation callback, deferred processing, 1-RTT enable gate, RX key epoch and timeout transitions.
- **Dependencies & integration:** Coupled to demux URXEs, packet parsing (`quic_wire_pkt`), channel handshake sequencing, and anti-amplification accounting (`get_bytes_received`).
- **Risks / study notes:** Encryption-level state machine is strict; forgetting to discard unused ELs can cause perpetual buffering; caller must coordinate RX key-epoch changes with TX key update logic.

### `sources/security/openssl/include/internal/quic_record_tx.h`
- **Purpose:** QUIC record-layer TX API for packet encryption, datagram coalescing/queueing, flush, and key updates.
- **Key symbols/config:** `OSSL_QTX`, `OSSL_QTX_PKT`, mutator hooks, secret provisioning/discard, payload length calculators, coalescing flag, flush result codes, key-update trigger and epoch/packet-count limits.
- **Dependencies & integration:** Consumed by packetizer; uses BIO send path, qlog callback, and cipher-suite helpers from record util.
- **Risks / study notes:** Caller must manage PN length/DCID consistency and flush semantics; key-expiration hard limits can make connection unrecoverable if update is delayed.

### `sources/security/openssl/include/internal/quic_record_util.h`
- **Purpose:** Shared QUIC key-derivation and suite metadata utilities.
- **Key symbols/config:** `ossl_quic_hkdf_extract`, `ossl_quic_provide_initial_secret`, suite IDs (`AES128GCM`, `AES256GCM`, `CHACHA20POLY1305`) and length/limit query functions.
- **Dependencies & integration:** Feeds both QRX and QTX setup and suite-dependent safety limits.
- **Risks / study notes:** Initial-secret provisioning must match connection role/DCID; wrong suite-length assumptions will fail secret provisioning.

### `sources/security/openssl/include/internal/quic_rx_depack.h`
- **Purpose:** Declares frame handling entry for decrypted RX packets.
- **Key symbols/config:** `ossl_quic_handle_frames(QUIC_CHANNEL *, OSSL_QRX_PKT *)`.
- **Dependencies & integration:** Bridge between record RX and channel/frame-processing logic.
- **Risks / study notes:** Minimal header; semantics and validation behavior live in implementation and should be studied with frame parser code.

### `sources/security/openssl/include/internal/quic_sf_list.h`
- **Purpose:** Stream-frame range list for receive-side out-of-order frame storage with associated data.
- **Key symbols/config:** `SFRAME_LIST`, invariants on non-overlapping ordered ranges, insert/peek/drop/lock-head/move-data APIs, callback-based offload.
- **Dependencies & integration:** Uses `OSSL_QRX_PKT`-backed data lifetime and uint-range/list utilities.
- **Risks / study notes:** Head-lock protocol prevents concurrent record access misuse; offset/drop preconditions are asserted and indicate caller bugs if violated.

### `sources/security/openssl/include/internal/quic_srt_gen.h`
- **Purpose:** Deterministic stateless-reset-token generator from key + DCID.
- **Key symbols/config:** `QUIC_SRT_GEN` create/free and token calculation API.
- **Dependencies & integration:** Supports stateless-reset continuity across process restarts when key is stable.
- **Risks / study notes:** Caller must enforce key domain separation; token security depends entirely on secret-key handling.

### `sources/security/openssl/include/internal/quic_srtm.h`
- **Purpose:** Stateless-reset-token manager mapping tokens to `(opaque, seq_num)` identities.
- **Key symbols/config:** add/remove/cull/lookup/check APIs; lookup supports duplicate tokens via `idx`.
- **Dependencies & integration:** Complementary routing path (token-based) alongside LCID-based routing.
- **Risks / study notes:** Duplicate-token support is deliberate for Byzantine peers; callers must iterate all matches and handle ambiguity safely.

### `sources/security/openssl/include/internal/quic_ssl.h`
- **Purpose:** Internal QUIC libssl frontend API surface for connection/listener/domain objects and stream operations.
- **Key symbols/config:** constructors (`ossl_quic_new*`), I/O (`read/write/peek`), event/tick/poll APIs, stream/connection management, shutdown/reset, token store (`QUIC_TOKEN`, `SSL_TOKEN_STORE`), diagnostics and test hooks.
- **Dependencies & integration:** Wraps channel/reactor/record/ackm internals into SSL-compatible API behavior (blocking modes, poll integration, listener accept flows).
- **Risks / study notes:** Very broad API; behavior depends on object type (connection/listener/domain/stream). Token-store and test-only hooks require careful use to avoid cross-role confusion.

### `sources/security/openssl/include/internal/quic_statm.h`
- **Purpose:** RTT statistics manager (smoothed/latest/min/variance).
- **Key symbols/config:** `OSSL_STATM`, `OSSL_RTT_INFO`, init/destroy/get/update functions.
- **Dependencies & integration:** Feeds congestion control, ACK logic, and RX flow-control autotuning.
- **Risks / study notes:** Correct ack-delay and override RTT inputs are essential for stable timeout/window behavior.

### `sources/security/openssl/include/internal/quic_stream.h`
- **Purpose:** Send-stream (`QUIC_SSTREAM`) and receive-stream (`QUIC_RSTREAM`) buffer/state APIs.
- **Key symbols/config:** frame production/marking for sent/lost/acked ranges, FIN handling, buffer sizing/availability, receive queue/read/peek/record-lock APIs, cleanse options, FC/statm coupling on RX.
- **Dependencies & integration:** Used by TX packetizer, ACK/loss processing, and stream map state transitions.
- **Risks / study notes:** Correct range bookkeeping is critical; invalid mark order can corrupt retransmission/ack semantics. Record-lock and resize constraints must be respected.

### `sources/security/openssl/include/internal/quic_stream_map.h`
- **Purpose:** Map of stream ID→`QUIC_STREAM` plus active/accept/GC queues and stream state machines.
- **Key symbols/config:** send/recv state enums, `QUIC_STREAM` flags/invariants, helpers (`has_send/recv`, final-size getters), map lifecycle, state transition APIs, accept queue APIs, shutdown-flush and RR iterator.
- **Dependencies & integration:** Central stream orchestration layer between channel, sstream/rstream, flow control, TX packetizer, and app-facing stream APIs.
- **Risks / study notes:** Many invariants/transition preconditions; incorrect state transitions can leak streams or violate protocol obligations (STOP_SENDING/RESET/FIN handling).

### `sources/security/openssl/include/internal/quic_thread_assist.h`
- **Purpose:** Optional helper thread support to tick QUIC deadlines when app threads are idle.
- **Key symbols/config:** `QUIC_THREAD_ASSIST`, init/start, async stop, wait-stopped, cleanup, deadline-change notification.
- **Dependencies & integration:** Builds on channel mutex/condvar/thread abstractions; compiled out when QUIC or thread pool is disabled.
- **Risks / study notes:** Strict lifecycle and lock preconditions; missed deadline notifications or unbalanced teardown can cause stale waits/hangs.

### `sources/security/openssl/include/internal/quic_tls.h`
- **Purpose:** QUIC-TLS handshake adapter around inner SSL connection and crypto streams.
- **Key symbols/config:** `QUIC_TLS_ARGS` callback set (crypto send/recv, yield secret, transport params, handshake complete, alert), tick/configure APIs, transport params setter, error query, early-data controls.
- **Dependencies & integration:** Drives record-layer secret provisioning and channel handshake state transitions.
- **Risks / study notes:** Callback wiring is critical; transport params are unauthenticated until handshake completion, so consumers must gate trust appropriately.

### `sources/security/openssl/include/internal/quic_trace.h`
- **Purpose:** Declares QUIC trace callback helper.
- **Key symbols/config:** `ossl_quic_trace(write_p, version, content_type, buf, msglen, ssl, arg)`.
- **Dependencies & integration:** Intended for msg-callback style diagnostics/tracing paths.
- **Risks / study notes:** Lightweight API; implementation details determine formatting/sensitivity of logged material.

### `sources/security/openssl/include/internal/quic_tserver.h`
- **Purpose:** Internal single-client QUIC test server used for testing while full server stack evolves.
- **Key symbols/config:** `QUIC_TSERVER_ARGS`, tick/connect/handshake/termination queries, stream read/write/conclude/new, incoming stream queue, mutators, ping/shutdown, msg callback, ticket/PSK test APIs.
- **Dependencies & integration:** Built on `QUIC_CHANNEL`, stream layer, internal TLS/state machine; explicitly non-production.
- **Risks / study notes:** Comments note no production-grade validation/anti-amplification/retry; keep scoped to tests.

### `sources/security/openssl/include/internal/quic_txp.h`
- **Purpose:** TX packetizer orchestrating frame selection and packet/datagram generation.
- **Key symbols/config:** `OSSL_QUIC_TX_PACKETISER_ARGS` (SCID/DCID/peer/ack exponent + dependencies), generate/deadline/status APIs, token/protocol/CID/peer setters, handshake notifications, ACK scheduling, connection close scheduling.
- **Dependencies & integration:** Integrates QTX, ACKM, TXPIM, CFQ, stream map, FC, CC, crypto streams, qlog, and timing callback.
- **Risks / study notes:** Anti-amplification credit tracking and closing-state behavior are sensitive; wrong dependency state can produce invalid packet mix or starvation.

### `sources/security/openssl/include/internal/quic_txpim.h`
- **Purpose:** Tracks metadata for transmitted packets needed by ACK/loss recovery and frame regeneration.
- **Key symbols/config:** `QUIC_TXPIM_PKT` (ACKM packet info, CFQ items, flags for frame presence), `QUIC_TXPIM_CHUNK` range descriptors, pool alloc/release, chunk list APIs.
- **Dependencies & integration:** Shared between packetizer, ACK manager, and FIFD for retransmission/accounting.
- **Risks / study notes:** Chunk bookkeeping must stay consistent with actual sent frames; lifecycle of pool-allocated pkt records is explicit and must be balanced.

### `sources/security/openssl/include/internal/quic_types.h`
- **Purpose:** Core QUIC constants/types/helpers used broadly across internal stack.
- **Key symbols/config:** encryption levels, PN spaces + mapper helper, `QUIC_PN` helpers/validity, `QUIC_CONN_ID` and equality/random generation, transport parameter defaults/limits, stateless reset token type.
- **Dependencies & integration:** Foundational header referenced almost everywhere in QUIC internals.
- **Risks / study notes:** Constants encode RFC bounds (CID len, ACK delay exponent, max payload); misuse can create interoperability/protocol violations.

### `sources/security/openssl/include/internal/quic_vlint.h`
- **Purpose:** QUIC variable-length integer encode/decode utilities.
- **Key symbols/config:** min/max constants per encoded size, inline length calculators, encode/encode_n/decode APIs.
- **Dependencies & integration:** Used by frame/packet encoding and parsing paths.
- **Risks / study notes:** Several APIs have unchecked preconditions (buffer length/representable range); caller-side bounds checks are mandatory.

