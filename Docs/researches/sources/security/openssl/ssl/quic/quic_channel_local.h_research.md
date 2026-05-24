# Research: sources/security/openssl/ssl/quic/quic_channel_local.h

Source group: `group-027069-1b61c2b6a58c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/ssl/quic/quic_channel.c`
- **Purpose:** Core QUIC connection/channel state machine and orchestrator: init/start, RX/TX processing, TLS handshake coupling, transport parameters, key updates, stream creation, close/terminate handling.
- **Important symbols/config:**
  - `ch_init`, `ch_cleanup`, `ossl_quic_channel_start`, `ossl_quic_channel_subtick`.
  - Transport params: `ch_on_transport_params`, `ch_generate_transport_params`.
  - Key update path: `rxku_detected`, `ch_rxku_tick`, `ch_trigger_txku`, `txku_*`.
  - Timers/constants: `MAX_NAT_INTERVAL`, idle timeout logic, PTO-based close/drain deadlines.
  - State helpers: `ossl_quic_channel_is_*`, `ch_record_state_transition`.
- **Dependencies:** Heavy coupling to `QTX/QRX`, `TX packetiser`, `ACKM`, `TLS shim`, `stream map`, `flow control (RXFC/TXFC)`, `LCIDM/SRTM`, qlog, port/engine/reactor layers.
- **Integration role:** Central glue between network ingress (demux/qrx), crypto/TLS events, recovery/ack/loss machinery, and stream/frame scheduling.
- **Risks/edge cases:**
  - Very high state/flag complexity (termination, handshake, KU, idle/ping timers).
  - Multiple “best effort” paths can defer hard failures and complicate debugging.
  - QUIC v1-only assumptions and TODOs (`0-RTT server`, preferred address handling).
  - Strict TP validation can terminate on subtle peer deviations; correct but interoperability-sensitive.
- **Study notes:** Follow one end-to-end tick (`subtick -> ch_rx/ch_tick_tls/ch_tx -> deadline`) and one end-to-end lifecycle (`start -> handshake -> confirmed -> closing/draining -> terminated`).

## FILE: `sources/security/openssl/ssl/quic/quic_channel_local.h`
- **Purpose:** Internal `quic_channel_st` layout: all per-connection state, timers, IDs, transport params, subcomponents, and bitfield flags.
- **Important symbols/config:**
  - Ownership/composition fields: `port`, `qtls/tls`, `qtx/qrx`, `ackm`, `txp`, `qsm`, FC objects.
  - Connection IDs: `init_dcid`, `init_scid`, `retry_scid`, `cur_local_cid`, `cur_remote_dcid`, `odcid`.
  - Transport parameter storage split into `tx_*` vs `rx_*`.
  - Lifecycle/timer flags: `state`, `handshake_*`, `doing_retry`, `conn_close_queued`, `idle_deadline`, `ping_deadline`, KU fields.
- **Dependencies:** Internal QUIC headers for FC, stream map, TLS integration, list primitives.
- **Integration role:** Shared mutable state for `quic_channel.c` and RX depacketiser internals; enables fast path without accessor overhead.
- **Risks/edge cases:**
  - Bitfield-heavy design requires strict invariant discipline.
  - Large struct increases chance of stale/partially-initialized fields if init paths diverge.
  - Comments document nuanced ownership/lifetime assumptions that must match caller behavior.
- **Study notes:** Keep a field map grouped by concern (IDs, FC, timers, KU, termination) when tracing bugs.

## FILE: `sources/security/openssl/ssl/quic/quic_demux.c`
- **Purpose:** Datagram demultiplexer: receive UDP datagrams into URXEs, extract DCID from first packet, pass to a default routing callback.
- **Important symbols/config:**
  - `QUIC_DEMUX` with `urx_free`/`urx_pending` lists and `URXE_DEMUX_STATE_*`.
  - Receive batch constants: `DEMUX_MAX_MSGS_PER_CALL=32`, default MTU `1500`.
  - Main API: `ossl_quic_demux_pump`, `ossl_quic_demux_inject`, `release/reinject_urxe`.
- **Dependencies:** Datagram BIO (`BIO_recvmmsg`, MTU/local addr helpers), wire parser `ossl_quic_wire_get_pkt_hdr_dst_conn_id`.
- **Integration role:** Network ingress front-end for QUIC port/channel routing; owns URXE object lifecycle until callback issues/release.
- **Risks/edge cases:**
  - Routing uses first packet DCID only; coalesced/malformed datagram handling depends on upper layers.
  - Memory pressure if URXE resize/allocation fails.
  - Correctness depends on caller always releasing issued URXEs.
- **Study notes:** Trace URXE state transitions (`FREE -> PENDING -> ISSUED -> FREE`) and error classes (`transient` vs `permanent`).

## FILE: `sources/security/openssl/ssl/quic/quic_engine.c`
- **Purpose:** QUIC engine container for reactor/time/mutex and child port management.
- **Important symbols/config:**
  - `ossl_quic_engine_new/free`, `qeng_tick`, `ossl_quic_engine_create_port`.
  - Time abstraction: `set_time_cb`, `get_time`, `make_real_time`.
  - Tick gate: `inhibit_tick`.
- **Dependencies:** Reactor API, port API, engine-local struct.
- **Integration role:** Top-level event-domain scheduler; merges per-port tick desires/results.
- **Risks/edge cases:**
  - Current single-port limitation is explicit (`TODO QUIC MULTIPORT`).
  - If `inhibit_tick` is set, whole domain stalls by design.
- **Study notes:** Treat engine as orchestration shell; transport logic lives in port/channel.

## FILE: `sources/security/openssl/ssl/quic/quic_engine_local.h`
- **Purpose:** Internal `quic_engine_st` definition.
- **Important symbols/config:**
  - Shared domain properties: `libctx`, `propq`, `mutex`.
  - Runtime services: `now_cb`, reactor `rtor`, `port_list`, `inhibit_tick`.
- **Dependencies:** `quic_engine.h`, `quic_reactor.h`, list macros.
- **Integration role:** Internal state backing `quic_engine.c` APIs and port/channel accessors.
- **Risks/edge cases:** External ownership of `mutex` requires strict lifecycle ordering by caller.
- **Study notes:** Minimal but foundational; use as reference when inspecting locking/time behavior.

## FILE: `sources/security/openssl/ssl/quic/quic_fc.c`
- **Purpose:** QUIC flow control implementations for send-side (`TXFC`) and receive-side (`RXFC`) at stream and connection scopes.
- **Important symbols/config:**
  - TX: `ossl_quic_txfc_*` (credit tracking, consume, blocked flag).
  - RX: `ossl_quic_rxfc_*` (frame accounting, retire accounting, CWM updates, final-size/error tracking).
  - Window growth policy: threshold `3/4`, epoch-based auto-growth bounded by `max_window_size`.
- **Dependencies:** QUIC error codes, safe math helper, time math.
- **Integration role:** Shared control primitive used by channel/stream/map logic and TP-driven limits.
- **Risks/edge cases:**
  - Parent/child FC invariants must hold (`parent->parent == NULL` assumptions).
  - Final size and over-credit conditions set protocol errors; caller must poll/act on `error_code`.
- **Study notes:** Understand `swm/cwm/rwm/hwm` semantics first; many higher-level behaviors reduce to these counters.

## FILE: `sources/security/openssl/ssl/quic/quic_fifd.c`
- **Purpose:** “Frames in flight dispatcher” coordinating sent-packet bookkeeping with ACK/loss/discard callbacks.
- **Important symbols/config:**
  - Init wiring: callbacks for stream lookup, frame regen/confirm, stream-updated, qlog.
  - Packet callbacks: `on_acked`, `on_lost`, `on_discarded`.
  - Commit path: `ossl_quic_fifd_pkt_commit` marks CFQ/sstream transmitted and registers with ACKM.
- **Dependencies:** ACKM history packets, TX packet info manager (`TXPIM`), stream send buffers (`SSTREAM`), CFQ, qlog helpers.
- **Integration role:** Recovery bridge between packet-level ACK/loss events and frame/stream retransmission state.
- **Risks/edge cases:**
  - Loss regeneration depends on callback implementations; wrong regen logic can duplicate or omit control frames.
  - Assumes stream objects may disappear on reset; guarded via `get_sstream_by_id` returning `NULL`.
- **Study notes:** Follow one packet through `pkt_commit -> ACKM event -> on_acked/on_lost` to understand retransmission semantics.

