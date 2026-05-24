# Research: sources/security/openssl/ssl/quic/qlog_event_helpers.c

Source group: `group-027068-59daea1c5b22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/ssl/quic/build.info`
- **Purpose:** QUIC-related build manifest for `libssl`, with conditional compilation based on `quic` and `qlog` feature toggles.
- **Important symbols/configuration:** `IF[{- !$disabled{quic} -}]` gates most QUIC transport/recovery code; `IF[{- !$disabled{qlog} -}]` adds `json_enc.c` and `qlog.c`; `quic_tls.c` and `quic_tls_api.c` are always included so TLS-facing QUIC API remains present even when QUIC transport is disabled.
- **Dependencies:** When qlog is enabled, `SHARED_SOURCE` pulls `../../crypto/getenv.c` and `../../crypto/ctype.c` for env/filter parsing.
- **Integration role:** Central switchboard deciding whether runtime contains only API stubs/minimal TLS glue vs full QUIC stack with congestion control, ACK manager, packet logic, and telemetry.
- **Risks:** Feature matrix complexity; mismatched compile-time flags can produce API availability without transport capability, which callers must handle explicitly.
- **Study notes:** Start here to understand which files are live under `no-quic` vs `no-qlog` builds.

## `sources/security/openssl/ssl/quic/cc_newreno.c`
- **Purpose:** QUIC congestion controller implementing NewReno behavior behind `OSSL_CC_METHOD`.
- **Important symbols/configuration:** `OSSL_CC_NEWRENO` state; `k_init_wnd`, `k_min_wnd`, loss reduction factor `1/2`; `persistent_cong_thresh` set but persistent congestion logic largely delegated by ACKM flags.
- **Dependencies:** `internal/quic_cc.h` method contract; `safe_muldiv_u64` for overflow-safe cwnd reduction; QUIC timing helpers (`OSSL_TIME`).
- **Integration role:** Called by ACKM on send/ack/loss/ECN; returns TX allowance and wakeup deadlines for pacing decisions (currently no pacing TODO).
- **Risks:** No pacing support; overflow fallback sets `slow_start_thresh = UINT64_MAX`; state correctness depends on strict ordering of `on_data_lost`/`on_data_lost_finished`.
- **Study notes:** Key flow is `on_data_lost` batching via `processing_loss`, then `newreno_flush`; diagnostic bindings expose live cwnd/inflight/state (`'R'/'S'/'A'`).

## `sources/security/openssl/ssl/quic/json_enc.c`
- **Purpose:** Streaming JSON encoder with strict state tracking and optional iJSON/JSON-SEQ/pretty modes.
- **Important symbols/configuration:** Flags `OSSL_JSON_FLAG_IJSON`, `OSSL_JSON_FLAG_SEQ`, `OSSL_JSON_FLAG_PRETTY`; state machine `STATE_PRE_KEY/PRE_ITEM/PRE_COMMA`; stack bits track object vs array nesting.
- **Dependencies:** BIO I/O (`BIO_write_ex`, `BIO_flush`), OpenSSL allocators, number/array helpers.
- **Integration role:** Core serialization layer for qlog output and other structured tracing.
- **Risks:** Error is sticky (`json->error`); partial write path compacts buffer, so callers must check flush/error paths; malformed UTF-8 is escaped bytewise (`\u00xx`), preserving safety but not semantic repair.
- **Study notes:** iJSON handling quotes integers beyond 53-bit safe range; JSON-SEQ emits record separator `0x1E` and newline framing.

## `sources/security/openssl/ssl/quic/qlog.c`
- **Purpose:** qlog session manager: sink setup, event lifecycle, filtering, and trace header/event emission.
- **Important symbols/configuration:** `QLOG` struct with event bitmap (`enabled[]`), per-event timing (`event_time`, `prev_event_time`), header-once flags; env vars `QLOGDIR`, `OSSL_QFILTER`.
- **Dependencies:** `json_enc` for output, `qlog_events.inc` macro expansion for filter application, `ossl_safe_getenv`, platform process-id APIs.
- **Integration role:** High-level tracing API used by QUIC subsystems; writes qlog v0.3 JSON-SEQ with trace metadata and per-event delta times.
- **Risks:** Not thread-safe per instance (single active event expected); filter parser is strict and fails closed; `ossl_qlog_set_sink_file` ignores `close_flag` and always uses `BIO_CLOSE`.
- **Study notes:** Read `ossl_qlog_event_try_begin`/`ossl_qlog_event_end` first, then `ossl_qlog_set_filter` lexer/parser.

## `sources/security/openssl/ssl/quic/qlog_event_helpers.c`
- **Purpose:** Concrete helper emitters for common QUIC qlog events and packet/frame introspection.
- **Important symbols/configuration:** Event helpers for connectivity/recovery/transport; mappings from internal states/errors/pkt types to qlog strings; `MAX_ACK_RANGES` for decoded ACK logging buffer.
- **Dependencies:** `internal/qlog_event_helpers.h` macros (`QLOG_EVENT_BEGIN`, `QLOG_STR`, etc.), QUIC wire decoders, packet parsing utilities.
- **Integration role:** Bridges internal QUIC packet/frame structures to standardized qlog event schema.
- **Risks:** Re-parsing packet payload for logging can diverge from processing path and adds overhead; unknown/failed frame decode logs raw remainder only; logging compiled out under `OPENSSL_NO_QLOG`.
- **Study notes:** `log_frame_actual` is the core dispatch table; `log_packet` builds header + frames envelope.

## `sources/security/openssl/ssl/quic/quic_ackm.c`
- **Purpose:** QUIC ACK manager implementing TX history, RX duplicate/ACK-range tracking, loss detection, PTO logic, and CC callbacks.
- **Important symbols/configuration:** `tx_pkt_history_st`, `rx_pkt_history_st`; constants `K_PKT_THRESHOLD=3`, `K_TIME_THRESHOLD=9/8`, `MAX_PTO_COUNT=16`, `MAX_RX_ACK_RANGES=32`, `PKTS_BEFORE_ACK=2`.
- **Dependencies:** `uint_set` for RX PN ranges, `OSSL_STATM` RTT estimator, pluggable `OSSL_CC_METHOD` congestion controller, QUIC time helpers.
- **Integration role:** Central reliability engine connecting RX ACK frames to TX packet lifecycle and congestion control state; drives retransmission probes and ACK emission timing.
- **Risks:** Very stateful and callback-heavy; persistent congestion marked TODO (currently not implemented); range trimming can intentionally “write off” old PNs (false duplicate positives by design, per RFC tradeoff).
- **Study notes:** Follow lifecycle: `on_tx_packet` → `on_rx_ack_frame` (detect newly acked/lost, RTT/ECN update) → timer recompute; for RX ack generation study `ossl_ackm_on_rx_packet` + `ossl_ackm_get_ack_frame`.

## `sources/security/openssl/ssl/quic/quic_cfq.c`
- **Purpose:** Control Frame Queue for QUIC control frames with retransmission-aware state transitions.
- **Important symbols/configuration:** Three-list invariant (`new_list`, `tx_list`, `free_list`); item states `QUIC_CFQ_STATE_NEW/TX`; sort order by `pn_space` then descending `priority`.
- **Dependencies:** Internal CFQ API/types and OpenSSL memory utilities.
- **Integration role:** Supplies prioritized control frames to packet builder; tracks sent frames for loss handling and possible requeue.
- **Risks:** Ownership is callback-based (`free_cb`); misuse can leak or dangle encoded buffers; logic relies on assertions for invalid states (debug-time detection).
- **Study notes:** Core transitions are `add_frame` → `mark_tx` → (`mark_lost` requeue or `release`); unreliable frames are dropped on loss instead of retransmitted.

