# Research: sources/security/openssl/doc/designs/quic-design/stream-receive-buffers.md

Source group: `group-026973-1e674b71b413`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/designs/quic-design/quic-api.md`
- **Purpose:** Master QUIC API design map for libssl/BIO, with per-API semantics (`Unchanged/Changed/New`), `SSL_get_error` behavior, ticking behavior, and object scope (`C/CS/S/HL`).
- **Important symbols/config:** New API families include `SSL_handle_events`, explicit blocking (`SSL_set_blocking_mode`), poll descriptors (`SSL_get_[rw]poll_descriptor`), network intent (`SSL_net_[read|write]_desired`), stream lifecycle (`SSL_stream_conclude/reset`), multi-stream (`SSL_new_stream`, `SSL_accept_stream`, incoming/default stream policies), and extended shutdown (`SSL_shutdown_ex`, flags `RAPID/IMMEDIATE`).
- **Dependencies:** QUIC transport semantics (RFC 9000/9001), datagram BIO stack (`BIO_sendmmsg/recvmmsg`, dgram capabilities), and related design docs (`quic-api-ssl-funcs.md`).
- **Integration role:** Defines compatibility layer for existing TLS-style apps while exposing QUIC-native controls for event loops, stream management, and connection teardown behavior.
- **Risks/ambiguities:** Multiple `TBD`s (`SSL_clear`, some SSL modes, `SSL_has_pending` semantics), nontrivial shutdown semantics, default-stream “first stream wins” edge behavior, and potential app confusion around unsupported `SSL_want` semantics on QUIC.
- **Study notes:** Treat as the API contract baseline; cross-check each function’s CSHL class before implementation/use.

## `sources/security/openssl/doc/designs/quic-design/quic-concurrency.md`
- **Purpose:** Defines concurrency models and an abstraction layer (CML) to support both simple in-thread and worker-thread QUIC execution.
- **Important symbols/config:** Models: `UCM`, `CCM`, `TA-CCM`, `WCM`; CML variants: `DCML` vs `WCML` (FE/BE); core CML APIs (`ossl_cml_*`) and pipe classes (`REQUEST`, `NOTIFICATION`, `APP_SEND`, `APP_RECV`).
- **Dependencies:** APL (`quic_impl.c`), QUIC core (`QUIC_CHANNEL`, `QUIC_STREAM`), threading/notifier OS primitives.
- **Integration role:** Unifies APL behavior across lock-based and message-passing architectures, enabling future MSMT and blocking support scaling.
- **Risks/ambiguities:** Pipe-level synchronization assumptions (“one caller per pipe”), complexity of dual architecture maintenance, TA-CCM deprecation path.
- **Study notes:** Key for understanding future performance direction (WCM) and why state affinity is central.

## `sources/security/openssl/doc/designs/quic-design/quic-connID-retire.md`
- **Purpose:** Notes for CID retirement/route-management requirements beyond MVP.
- **Important symbols/config:** Handling of `NEW_CONNECTION_ID` and `RETIRE_CONNECTION_ID`; retirement state tracking; “one retire frame in flight” concern.
- **Dependencies:** Route table, retransmission behavior, CID issuance/retirement policies.
- **Integration role:** Guides migration from zero-length CID MVP toward full CID lifecycle and eventual migration support.
- **Risks/ambiguities:** Draft quality (“not sure if mandatory”), unclear mandatory response behavior, and incomplete migration design.
- **Study notes:** Treat as planning notes, not a finalized spec.

## `sources/security/openssl/doc/designs/quic-design/quic-fault-injector.md`
- **Purpose:** Design for test-only fault injection against QUIC/TLS paths to validate robustness to malformed peer behavior.
- **Important symbols/config:** Three injection points: TLS handshake pre-hash callbacks (`ossl_statem_set_mutator`), pre-encryption packet mutator (`ossl_qtx_set_mutator`), and datagram MITM via `BIO_s_dgram_pair`; test-facing API (`OSSL_QUIC_FAULT`, listeners, resize/prepend helpers).
- **Dependencies:** Internal libssl callback hooks, QUIC test server harness, BIO datagram APIs.
- **Integration role:** Enables negative/protocol-violation tests not possible via RFC-compliant libssl runtime paths.
- **Risks/ambiguities:** Internal-only callbacks increase maintenance coupling; buffer ownership/lifetime correctness is critical; MVP server-side listener bias.
- **Study notes:** Example tests (unknown frame, missing transport params) are good templates for writing new fault cases.

## `sources/security/openssl/doc/designs/quic-design/quic-fc.md`
- **Purpose:** Defines QUIC flow-control model (connection + stream, TX + RX) and event/state-machine semantics.
- **Important symbols/config:** Watermarks: `SWM`, `CWM`, `RWM`; RX threshold/window auto-tuning; events like `On TX`, `On RX Stream Frame(offset+len, isFin)`, `Increase Window`.
- **Dependencies:** `MAX_DATA`, `MAX_STREAM_DATA`, transport parameters, RTT statistics for auto-tuning.
- **Integration role:** Governs send eligibility, receive validation, and credit-extension cadence tied to app consumption (retirement).
- **Risks/ambiguities:** Deadlock risk if logical-byte accounting diverges from peer; retransmission overlap accounting must be exact.
- **Study notes:** Critical invariant: flow control counts logical bytes once, not retransmits.

## `sources/security/openssl/doc/designs/quic-design/quic-fifm.md`
- **Purpose:** Frame-in-flight architecture for loss/ack/discard handling at frame granularity.
- **Important symbols/config:** Components: `QUIC_CFQ`, `QUIC_TXPIM`, `QUIC_FIFD`; retransmission strategies `GCR` vs `REGEN`; `QUIC_TXPIM_CHUNK` for stream/crypto ranges + FIN.
- **Dependencies:** ACK manager callbacks, send stream manager (`OSSL_QSS`), TX packetizer, PN spaces.
- **Integration role:** Bridges packet-level ACK outcomes to frame-level retransmit/release/regeneration and stream range ack/loss updates.
- **Risks/ambiguities:** Memory lifecycle complexity (CFQ item buffers + TXPIM pool), correctness of per-packet metadata population is essential.
- **Study notes:** Use “Typical Intended TX Packetiser Usage” as implementation sequence checklist.

## `sources/security/openssl/doc/designs/quic-design/quic-io-arch.md`
- **Purpose:** Justifies and defines internal non-blocking I/O architecture for QUIC with optional app-level blocking semantics.
- **Important symbols/config:** Poll descriptor abstraction (`BIO_POLL_DESCRIPTOR`), pollable vs non-pollable BIO distinction, explicit app blocking mode (`SSL_set/get_blocking_mode`).
- **Dependencies:** Datagram BIOs, OS polling APIs (`select/poll`-like), optional custom poller.
- **Integration role:** Preserves app event-loop control while enabling libssl to satisfy QUIC timer/read/write wakeup requirements.
- **Risks/ambiguities:** App migration burden (datagram semantics + explicit mode), non-pollable BIOs cannot support blocking mode.
- **Study notes:** Core design decision: QUIC internals always non-blocking, independent of app-facing blocking mode.

## `sources/security/openssl/doc/designs/quic-design/quic-overview.md`
- **Purpose:** High-level module map of OpenSSL QUIC stack.
- **Important symbols/config:** Key blocks: stream buffers, FIFM, CSM, CID cache, timer/event queue, TLS handshake RL, TX packetizer, RX frame handler, flow/stats, QUIC read/write RL, congestion controller, ACK/loss, demux, datagram BIO.
- **Dependencies:** Links to detailed docs (`quic-fifm.md`, RFC refs).
- **Integration role:** Orientation document to place subsystem boundaries and data/control flow.
- **Risks/ambiguities:** Intentionally broad; MVP caveats (client-side simplifications, CID mapping limits).
- **Study notes:** Use as navigation index before deep-diving specific modules.

## `sources/security/openssl/doc/designs/quic-design/quic-requirements.md`
- **Purpose:** Consolidates requirement sources (OMC, blog, OTC, internal) and MVP scope.
- **Important symbols/config:** MVP: pluggable record layer (internal), single-stream QUIC client, minimal API breakage, interop priority, limited interop target.
- **Dependencies:** Release strategy, API compatibility goals, performance roadmap, documentation requirements.
- **Integration role:** Requirements traceability anchor for design decisions across QUIC docs.
- **Risks/ambiguities:** Historical statements may age; some goals are phased and non-MVP.
- **Study notes:** Distinguish hard MVP requirements from longer-term architectural aspirations.

## `sources/security/openssl/doc/designs/quic-design/quic-statm.md`
- **Purpose:** RTT statistics manager interface.
- **Important symbols/config:** `OSSL_STATM`, `OSSL_RTT_INFO` (`smoothed_rtt`, `latest_rtt`, `rtt_variance`, `min_rtt`, `max_ack_delay`), `ossl_statm_update_rtt`, `ossl_statm_set_max_ack_delay`.
- **Dependencies:** ACK processing inputs (`ack_delay`, latest RTT sample), `OSSL_TIME`.
- **Integration role:** Supplies timing metrics for PTO/loss/congestion/flow-control tuning consumers.
- **Risks/ambiguities:** Caller must enforce max ACK delay contextually; no automatic clamp in update API.
- **Study notes:** Small, stable API; correctness depends on caller discipline.

## `sources/security/openssl/doc/designs/quic-design/quic-thread-assist.md`
- **Purpose:** Synchronization strategy analysis for thread-assisted mode with handshake-layer constraints.
- **Important symbols/config:** Three options assessed; selected option: handshake layer owned by app thread, assist thread does reduced tick excluding HL-sensitive work.
- **Dependencies:** Public HL API forwarding behavior, assist thread lifecycle, QUIC channel instantiation boundary.
- **Integration role:** Pragmatic compromise for MVP-like thread-assist operation without broad API-locking changes.
- **Risks/ambiguities:** “Hacky” by admission; may miss future HL events beyond current assumptions.
- **Study notes:** Important historical rationale for TA-CCM limitations and likely deprecation path.

## `sources/security/openssl/doc/designs/quic-design/quic-tls.md`
- **Purpose:** Describes QUIC-TLS handshake integration via inner TLS stack and custom record layer.
- **Important symbols/config:** `QUIC_TLS` lifecycle (`new/free/tick`), `QUIC_TLS_ARGS` callbacks (`crypto_send/recv`, `yield_secret`, transport params, handshake complete, alert), custom record-layer hook `ossl_ssl_set_custom_record_layer`, QUIC transport parameter extension (type 57).
- **Dependencies:** TLS 1.3 handshake engine, custom extension plumbing, QUIC crypto streams.
- **Integration role:** Translates TLS handshake outputs into QUIC keys/events while bypassing TLS record semantics for app data.
- **Risks/ambiguities:** Extra copy in crypto receive path, strict ALPN requirement, assumptions around alert record fragmentation behavior.
- **Study notes:** Central boundary doc between QUIC transport and TLS key schedule/authentication.

## `sources/security/openssl/doc/designs/quic-design/record-layer.md`
- **Purpose:** Design for abstract/pluggable internal record layer API across TLS/DTLS/KTLS/QUIC-TLS.
- **Important symbols/config:** `OSSL_RECORD_METHOD`, `OSSL_RECORD_LAYER`, return codes (`SUCCESS/RETRY/FATAL/...`), template-based write path, retry semantics, state/query/config hooks in Appendix A.
- **Dependencies:** SSL object lifecycle, BIO transport, crypto params, protocol negotiation state.
- **Integration role:** Foundational abstraction that made QUIC-TLS record integration possible with reduced intrusion.
- **Risks/ambiguities:** MVP METHOD approach may need future provider-model rework; large API surface implies implementation consistency risk.
- **Study notes:** Appendix A is effectively a contract for all record-method implementations.

## `sources/security/openssl/doc/designs/quic-design/rx-depacketizer.md`
- **Purpose:** Design sketch for parsing received QUIC packets into frame-level dispatch/actions.
- **Important symbols/config:** Proposed entry `ossl_quic_depacketize`, ACK-collection phase (`QUIC_ACKM_RX_PKT`), frame routing table by type and packet space validity.
- **Dependencies:** QUIC read record layer (`ossl_qrx_read_pkt`), ACK manager, flow control, handshake/session/connection managers, stream objects.
- **Integration role:** Planned RX “frame handler” glue between decrypted packet input and subsystem-specific frame consumers.
- **Risks/ambiguities:** Several modules “unspecified”; contains tentative routing notes (“I imagine…”), indicating non-final architecture.
- **Study notes:** Useful as RFC-to-module dispatch checklist, but treat as provisional.

## `sources/security/openssl/doc/designs/quic-design/stream-receive-buffers.md`
- **Purpose:** QUIC stream receive buffering design for out-of-order, overlap-safe delivery to `SSL_read`.
- **Important symbols/config:** Proposed APIs `SSL_set_max_stored_stream_data`, `SSL_set_max_unprocessed_packet_data`; internal `QUIC_RSTREAM` + `SFRAME_LIST` sorted partially-overlapping frame model; packet wrap ref/release hooks.
- **Dependencies:** RX depacketizer callback ingress, flow control signaling, QUIC read record layer packet storage.
- **Integration role:** Decouples network arrival from app reads while enforcing memory/DoS bounds and preparing for future single-copy optimizations.
- **Risks/ambiguities:** Single-copy path can amplify memory under adversarial overlap patterns; fallback-to-copy policy and thresholds are critical.
- **Study notes:** Key invariant: frame list ordering and overlap normalization preserve contiguous-read semantics safely.

