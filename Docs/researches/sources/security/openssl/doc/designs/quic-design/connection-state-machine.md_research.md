# Research: sources/security/openssl/doc/designs/quic-design/connection-state-machine.md

Source group: `group-026972-fc34bbf9f0db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/designs/quic-design/congestion-control.md`
- **Purpose:** Defines an internal abstract congestion-control interface for QUIC, enabling pluggable algorithms and cleaner ACK/loss separation.
- **Important symbols/config:** `OSSL_CC_METHOD` (vtable), `OSSL_CC_DATA` (opaque instance), methods like `new(now)`, `get_wakeup_deadline`, `set_input_params`, `bind_diagnostics`/`unbind_diagnostics`.
- **Dependencies:** Injected clock (`now`) today; possible future dependency on statistics manager (`STATM`).
- **Integration role:** Per-path/per-connection CC object consumed by QUIC channel/ACK/loss logic; currently one CC instance per connection (single-path support).
- **Risks:** Not thread-safe (caller synchronization required); API is internal and intentionally mutable (future provider model may break assumptions); pacing hooks exist but unused now.
- **Study notes:** Compare with `include/internal/quic_cc.h` and `ssl/quic/quic_ackm.c` for where RFC 9002 responsibilities were split between ACK manager and CC.

## `sources/security/openssl/doc/designs/quic-design/connection-id-cache.md`
- **Purpose:** Designs local/remote Connection ID storage, retirement, and routing lookup behavior.
- **Important symbols/config:** `QUIC_CONN_ID`, `QUIC_MAX_CONN_ID_LEN`, remote/local cache APIs, `QUIC_ROUTE`, `QUIC_ROUTE_TABLE`, sequence-number-based retire/remove semantics.
- **Dependencies:** RFC 9000 sections for CID lifecycle and `active_connection_id_limit`; QUIC connection objects for association and route dispatch.
- **Integration role:** Remote CID cache drives outbound DCID selection; local CID global table enables inbound datagram demux to `QUIC_CONNECTION`; route table can unify both sides.
- **Risks:** Global local route table shared across all `SSL_CTX` may become contention hotspot; MVP shortcuts (zero-length CID, no mapping) can hide later migration complexity; out-of-order packets after retirement unresolved.
- **Study notes:** Distinguish **retired** (no send, still receive) vs **removed** (fully deleted). Verify how ACK of retirement transitions state in implementation.

## `sources/security/openssl/doc/designs/quic-design/connection-state-machine.md`
- **Purpose:** Conceptual client-side QUIC lifecycle model (Idle → Active/Establishing/Open → Terminating → Terminated) plus event/action table.
- **Important symbols/config:** Events (`APP:CONNECT`, `CAN_SEND`, `PROBE_TIMEOUT`, `TLS:HAVE_EL`, `TLS:HANDSHAKE_COMPLETE`, etc.), EL provisioning/discard, closing/draining timers.
- **Dependencies:** TLS 1.3 handshake layer events, packet type validity by epoch, congestion/loss timers (PTO), RFC handshake confirmation rules (`HANDSHAKE_DONE`).
- **Integration role:** Serves as design reference; implementation intentionally shifts toward explicit coarse states + flags + timers rather than full explicit hierarchical FSM.
- **Risks:** Document admits non-literal implementation; mismatch risk between table and real flag-based code; 0-RTT/server-specific branches explicitly incomplete.
- **Study notes:** Key implementation decision: only coarse states explicit; active substates inferred via flags (`retry requested`, `handshake completed/confirmed`, etc.).

## `sources/security/openssl/doc/designs/quic-design/debugging.md`
- **Purpose:** Operational guidance for QUIC troubleshooting via qlog and packet capture.
- **Important symbols/config:** Build flag `enable-unstable-qlog`, env vars `QLOGDIR`, `OSSL_QFILTER`; keylog via `SSL_CTX_set_keylog_callback`; Wireshark `editcap --inject-secrets`.
- **Dependencies:** qlog infrastructure, JSON-SEQ output, external tools (qvis, Wireshark, tcpdump/editcap).
- **Integration role:** Defines how OpenSSL QUIC observability is consumed by operators/devs without changing protocol behavior.
- **Risks:** qlog format/config unstable; qlog may omit data by design; keylog export is sensitive and unsafe for production.
- **Study notes:** Choose qlog for internal-state insight, PCAP for byte-level completeness; combine both for difficult loss/crypto investigations.

## `sources/security/openssl/doc/designs/quic-design/demuxer.md`
- **Purpose:** Specifies packet demultiplexer responsibilities for routing/validating incoming QUIC packets.
- **Important symbols/config:** MVP rules (coalesced packet support, CID match, version match), optional stateless reset behavior, server-side future rules for unknown CID/version/0-RTT buffering.
- **Dependencies:** Connection ID management, version negotiation logic, server connection creation path, optional 0-RTT policy.
- **Integration role:** Front door between UDP receive path and connection/QRX processing; gatekeeper for packet admissibility.
- **Risks:** MVP client-only scope leaves server behavior deferred; optional stateless reset can create amplification/security tradeoffs; 0-RTT buffering policy complexity.
- **Study notes:** Track evolution from strict client discard logic to server-side “new connection from Initial” behavior.

## `sources/security/openssl/doc/designs/quic-design/dgram-api.md`
- **Purpose:** Redesigns datagram BIO APIs for multi-datagram send/receive (`sendmmsg`/`recvmmsg` style) with portability and concurrency goals.
- **Important symbols/config:** `BIO_MSG`, `BIO_sendmmsg`, `BIO_recvmmsg`, `stride == sizeof(BIO_MSG)`, `BIO_IS_ERRNO/BIO_UNPACK_ERRNO`, local-address capability/enable APIs.
- **Dependencies:** BIO layer, OS socket primitives (`sendmmsg/sendmsg/sendto` fallbacks), `BIO_ADDR`.
- **Integration role:** Core transport I/O substrate for QUIC batching, reduced syscall overhead, and concurrent-safe stateless calls.
- **Risks:** No iovec support (intentional but constraining); mixed legacy/new BIO usage has edge cases; local-address feature requires explicit setup and may fail per-platform.
- **Study notes:** Major design tradeoff: stateless APIs to avoid lock contention on shared BIO, even if that limits feature surface.

## `sources/security/openssl/doc/designs/quic-design/error-handling.md`
- **Purpose:** Defines QUIC-specific error propagation while preserving OpenSSL ERR-stack compatibility.
- **Important symbols/config:** `SSL_get_error()` decoupled from ERR stack contents for QUIC; permanent vs intermittent error split; `QUIC_CHANNEL`-resident error stack cache; `SSL_R_QUIC_CONNECTION_TERMINATED`.
- **Dependencies:** Existing thread-local ERR APIs and semantics, assist thread model, stream/connection error state machinery.
- **Integration role:** Bridges asynchronous/internal-thread failures to user-thread API calls consistently across streams.
- **Risks:** Cross-thread error replication/copying is subtle (allocation/lifetime); distinction between stream-local and connection-fatal errors must remain strict; `SSL_tick()` semantics can surprise callers.
- **Study notes:** Verify where intermittent errors are scrubbed before returning; ensure all stream reads/writes on failed connection replay consistent error stack.

## `sources/security/openssl/doc/designs/quic-design/glossary.md`
- **Purpose:** Canonical terminology map for OpenSSL QUIC architecture and abbreviations.
- **Important symbols/config:** Core objects (`QUIC_ENGINE`, `QUIC_PORT`, `QUIC_CHANNEL`, `QUIC_CONNECTION`, `QUIC_STREAM`, QLSO/QCSO/QSSO), subsystems (ACKM, QTX/QRX, FIFM, TXPIM, DEMUX), timing/size terms (MDPL/MPL/CMPPL/PTO).
- **Dependencies:** Cross-links to other design docs and RFC concepts.
- **Integration role:** Shared vocabulary layer to avoid ambiguity across docs/code reviews.
- **Risks:** Terminology drift as implementation changes; some entries duplicate/overlap and may age inconsistently.
- **Study notes:** Useful as an index before reading code paths; especially important for mapping APL-vs-core object pairs.

## `sources/security/openssl/doc/designs/quic-design/json-encoder.md`
- **Purpose:** Internal high-performance JSON encoder supporting qlog emission.
- **Important symbols/config:** `JSON_ENC`, immediate-output API (`ossl_json_*`), deferred error flag (`ossl_json_get_error_flag`), optional I-JSON mode for large integers, JSON-SEQ support.
- **Dependencies:** BIO output sink, qlog event formatter.
- **Integration role:** Serialization backend for qlog with low allocation overhead and predictable runtime behavior.
- **Risks:** Caller must ensure UTF-8 validity and avoid duplicate object keys; deferred error model can mask first-failure location.
- **Study notes:** Structure is header-defined/internal for stack embedding; state tracking uses minimal depth bits + write buffer.

## `sources/security/openssl/doc/designs/quic-design/qlog.md`
- **Purpose:** Defines OpenSSL QUIC qlog facility, macro-based event API, and runtime filter model.
- **Important symbols/config:** `QLOG_EVENT_BEGIN/END`, field macros (`QLOG_STR`, `QLOG_BOOL`, etc.), env vars `QLOGDIR` and `OSSL_QFILTER`, JSON-SEQ output, file naming `{ODCID}_{ROLE}.sqlog`.
- **Dependencies:** JSON encoder module, build option `enable-unstable-qlog`, internal instrumentation points.
- **Integration role:** Observability pipeline for protocol/internal-state events with per-event thread-synchronized writes.
- **Risks:** Build-time gated and unstable format; filter misconfiguration can silently omit needed events; instrumentation coverage quality determines debugging value.
- **Study notes:** Filter ABNF is order-sensitive (“last rule wins”); useful to standardize common filter presets for reproducible investigations.

## `sources/security/openssl/doc/designs/quic-design/quic-ackm.md`
- **Purpose:** Specifies QUIC ACK manager responsibilities, event API, query API, and callbacks for loss/ack/probe handling.
- **Important symbols/config:** `OSSL_ACKM`, packet-number spaces (`QUIC_PN_SPACE_*`), TX/RX packet structs, ACK range structures, probe info (`OSSL_ACKM_PROBE_INFO`), deadlines (`ossl_ackm_get_loss_detection_deadline`, `ossl_ackm_get_ack_deadline`).
- **Dependencies:** Time source callback, RTT stats manager (`QUIC_STATM`), congestion controller (`OSSL_CC_METHOD`/`OSSL_CC_DATA`), caller-provided packet lifecycle callbacks.
- **Integration role:** Central loss detection/ack generation state machine between packetizer/record layer and congestion control.
- **Risks:** Lifetime contract of `OSSL_ACKM_TX_PKT` is strict; incorrect call ordering (`on_rx_datagram` before `on_rx_packet`, processability checks before consume) can violate RFC behavior.
- **Study notes:** ACKM both computes deadlines and optionally notifies via callback; callers must clear probe requests after acting to avoid duplicate probe scheduling.

## `sources/security/openssl/doc/designs/quic-design/quic-api-ssl-funcs.md`
- **Purpose:** Exhaustive compatibility matrix for SSL APIs on QUIC objects (unchanged/changed/new, applicable/fail-closed/no-op, implementation status).
- **Important symbols/config:** Category taxonomy (HL/CSSM/ADP/NDP/RL/etc.), semantic/applicability markers, status markers, QUIC-specific new APIs (`SSL_handle_events`, `SSL_get_event_timeout`, stream APIs).
- **Dependencies:** Handshake-layer dispatch, QUIC-specific APL/core implementations, TLS 1.3 constraints, option/cipher/feature policy.
- **Integration role:** Contract document for API behavior and triage backlog; guides what must be QUIC-specific vs inherited from TLS path.
- **Risks:** Very large table can drift from code; some entries still `Design TBD`/TODO notes; accidental reliance on “ignored/no-op” behaviors can create portability surprises.
- **Study notes:** High-value sections are Q&A and policy lists (forbidden options, no-op options, pending/unsupported APIs) because they capture rationale beyond raw status flags.

