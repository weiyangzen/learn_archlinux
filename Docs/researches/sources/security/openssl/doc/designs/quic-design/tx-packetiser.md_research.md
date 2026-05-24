# Research: sources/security/openssl/doc/designs/quic-design/tx-packetiser.md

Source group: `group-026974-7bbada3616d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/doc/designs/quic-design/tx-packetiser.md`

**Purpose**
- Design spec for OpenSSL’s QUIC TX packetiser: builds QUIC frames/packets from app streams, CRYPTO streams, ACK/loss state, and control queues, then hands packets to the QUIC TX record layer.
- Defines scheduling, frame prioritization, packet sizing/coalescing rules, and EL-aware (Initial/Handshake/0-RTT/1-RTT) datagram construction.

**Important Symbols / Configuration**
- `QUIC_TX_PACKETISER_ARGS`: construction-time dependency/config bundle.
  - Connection/address state: `cur_scid`, `cur_dcid`, `peer`, `ack_delay_exponent`.
  - Core deps: `qtx`, `txpim`, `cfq`, `ackm`, `qsm`, flow-control objects, CC hooks, time callback, per-PN-space crypto streams.
- Lifecycle/API:
  - `ossl_quic_tx_packetiser_new(...)`, `ossl_quic_tx_packetiser_free(...)`
  - `ossl_quic_tx_packetiser_generate(..., archetype)` with:
    - `TX_PACKETISER_ARCHETYPE_NORMAL`
    - `TX_PACKETISER_ARCHETYPE_ACK_ONLY`
- QTX send path:
  - `ossl_qtx_write_pkt(...)` for packet enqueue
  - `ossl_qtx_flush_net(...)` for flushing datagrams
- Stream priority API proposal:
  - `SSL_set_priority`, `SSL_get_priority` (MVP notes indicate limited/optional behavior).

**Dependencies**
- Directly coordinates with `SSTREAM`, `QUIC_STREAM_MAP`, crypto streams, `CFQ`, `QTX`, `TXPIM`, `FIFD`, `ACKM`, TX/RX flow control, and future congestion control.
- Normative protocol references are RFC 9000/9002; frame legality and packet-format constraints are tied to those sections.

**Integration Role**
- Sits between stream/control producers and encrypted wire output.
- Central orchestrator for:
  - Frame selection + retransmission strategy alignment (via FIFD/TXPIM)
  - Stream scheduling (round-robin IXPM-oriented design)
  - ACK-eliciting/min-size/padding rules
  - Multi-EL packet coalescing in one datagram
  - Special packet archetypes and probe behavior

**Key Design Decisions**
- Strong frame priority ladder: connection/health control frames first, stream payload later, `PING`/`PADDING` last.
- ACK size may be truncated (range chopping) to avoid starving payload/control mix.
- Stream scheduling favors interpacket multiplexing + rotating RR (`n` packets/stream) over sequential starvation-prone behavior.
- Explicit packet sizing vocabulary (`MDPL`, `MPL`, `MPPL`, `CMPPL`, etc.) to reason about coalescing and padding.

**Risks / Gaps**
- Multiple “future/MVP” caveats: congestion control currently no-op, anti-amplification/MTU probe handling deferred.
- Complexity hotspot: ensuring RFC-valid frame/type combinations across ELs and archetypes while preserving priorities.
- Potential starvation/fairness tuning risk in RR parameter `n` and ACK/frame size tradeoffs.
- 0-RTT to 1-RTT transition handling is flagged as a subtle requirement.
- Document is design-level; implementation parity/coverage is not demonstrated here.

**Study Notes**
- Treat this as the behavioral contract for TX path components (`qtx`, `txpim`, `fifd`, `ackm`, stream map).
- Cross-read with `quic-fifm.md` (retransmission strategy tags like `GCR`, `REGEN`) and concrete headers to map design terms to real structs/state.
- Good checkpoint topics for code review: EL-specific pending logic, ACK-only archetype filtering, MinDPL/Initial padding enforcement, and callback flow on loss/ACK.

