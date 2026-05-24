## Chunk Research Notes: `sctp_output.c` (bytes `262144-408994`)

### Purpose
This chunk covers the SCTP transmit path from queued data/control to wire output, including retransmission, control-chunk construction, socket send ingestion, and protocol response packet generation.

### Important symbols and configuration
- Core transmit orchestrators:
  - `sctp_chunk_output()`: top-level send loop (retransmit first, then normal/control output, burst limits, Nagle gating).
  - `sctp_chunk_retransmission()` tail logic: control/data retransmit bundling, cwnd/rwnd checks, fast-retransmit handling.
- User send path:
  - `sctp_output() -> sctp_sosend() -> sctp_lower_sosend()`.
  - Copy helpers: `sctp_copy_it_in()`, `sctp_copy_one()`, `sctp_copy_resume()`.
- Control generation:
  - `sctp_send_sack()`, `send_forward_tsn()`, `sctp_send_abort_tcb()`, `sctp_send_shutdown_complete()`, `sctp_send_hb()`, `sctp_send_ecn_echo()`, `sctp_send_cwr()`, `sctp_send_packet_dropped()`.
- Stream reset builders/senders:
  - `sctp_add_stream_reset_*`, `sctp_send_stream_reset_out_if_possible()`, `sctp_send_str_reset_req()`, `sctp_send_deferred_reset_response()`.
- Auth support:
  - `sctp_add_auth_chunk()` inserts AUTH chunk and tracks offset for MAC computation later.
- Key queues/counters:
  - `control_send_queue`, `send_queue`, `sent_queue`, `sent_queue_retran_cnt`, `total_flight`, `peers_rwnd`, `total_output_queue_size`, `stream_queue_cnt`.
- Key tunables/macros:
  - `SCTP_BASE_SYSCTL(...)` values such as `sctp_max_retran_chunk`, `sctp_use_cwnd_based_maxburst`, `sctp_add_more_threshold`, `sctp_udp_tunneling_port`, logging toggles.
  - Feature flags: `SCTP_PCB_FLAGS_NODELAY`, `SCTP_PCB_FLAGS_EXPLICIT_EOR`, `SCTP_PCB_FLAGS_NO_FRAGMENT`.
  - State/timer constants: COOKIE/SHUTDOWN states, `SCTP_TIMER_TYPE_*`.

### Dependencies
- Heavy dependency on mbuf/socket primitives (`m_uiotombuf`, `m_copydata`, `sbwait`, `SCTP_BUF_*`).
- Cross-platform network output paths via `SCTP_IP_OUTPUT`/`SCTP_IP6_OUTPUT` and many `#if` OS branches.
- Congestion and scheduling hooks:
  - `asoc->cc_functions.sctp_cwnd_update_after_output(...)`
  - `asoc->ss_functions.*` stream scheduler APIs.
- Timer framework (`sctp_timer_start/stop`) and address/path management (`sctp_find_alternate_net`, `sctp_move_chunks_from_net`).

### Integration role
This chunk is the core TX engine glue:
- Accepts app sends, maps to association/stream, enqueues data, enforces buffer/backpressure.
- Applies SCTP transport policy (Nagle, cwnd/rwnd, max burst, FR, PR-SCTP pruning).
- Constructs protocol control chunks and reliability/ECN/stream-reset signaling.
- Emits packets via low-level output and raw response builders (`sctp_send_resp_msg`).

### Risks and sharp edges
- Locking complexity is high (socket lock, TCB lock, send lock, create lock, epoch sections), with many conditionally-held paths.
- Memory-pressure paths (`ENOBUFS`) often degrade to queue-only behavior; prolonged pressure can increase queueing latency.
- Stream-reset request path reallocates `strmout` and migrates queues/scheduler state; failure handling is non-trivial.
- SACK/NR-SACK gap encoding has space-limit truncation behavior; correctness depends on bitmaps and offset math.
- Endianness consistency risk: `sctp_add_stream_reset_result()` uses `resp->result = ntohl(result)` while nearby TSN variant uses `htonl(result)`; this is suspicious and worth targeted verification.
- Large compile-time branching (`INET/INET6/__Userspace__/OS`) raises behavior divergence risk across targets.

### Study notes
- Read in this order for comprehension:
  1. `sctp_lower_sosend()` (app-facing control flow and queueing decisions).
  2. `sctp_chunk_output()` + retransmit path (actual send policy).
  3. Control generators (`sctp_send_sack`, `send_forward_tsn`, stream reset helpers).
  4. `sctp_send_resp_msg()` for raw packet assembly/checksum behavior.
- Track invariants while reading:
  - `total_output_queue_size >= total_flight`.
  - retransmit counters and timer presence (`sctp_timer_validation()` guard).
  - stream lock semantics when `EXPLICIT_EOR`/partial messages are used.

