# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_output.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_output.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_output.c/chunk-3dd537e1fc1b-00001-of-00002_research.md` |
| 2 | 262144-408994 | `Docs/researches/chunks/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_output.c/chunk-3dd537e1fc1b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3dd537e1fc1b-00001-of-00002`

## CHUNK Notes: `sctp_output.c` (bytes 0-262144, partial file)

### Purpose
This chunk implements a large portion of SCTP transmit-side logic in usrsctp:
- source address scoping/selection,
- INIT / INIT-ACK construction and cookie handling,
- control/data chunk queueing and bundling,
- low-level IPv4/IPv6 (and userspace `AF_CONN`) packet emission,
- partial retransmission/output scheduler logic.

It is a core egress path for association setup and steady-state sending.

### Important symbols and configuration
- `sack_array[256]` + `struct sack_track`: precomputed gap-ack merge metadata (used to accelerate SACK gap handling logic).
- Address scope/selection helpers:
  - `sctp_is_address_in_scope()`
  - `sctp_is_ifa_addr_preferred()`
  - `sctp_is_ifa_addr_acceptable()`
  - `sctp_source_address_selection()` with bound-all vs bound-specific branches.
- Output engine:
  - `sctp_lowlevel_chunk_output()` builds IP/SCTP headers, selects source, computes CRC32c, sends via `SCTP_IP_OUTPUT`/`SCTP_IP6_OUTPUT`.
  - `sctp_med_chunk_output()` handles bundling, cwnd/rwnd gating, control+data packing, and send queue transitions.
- Handshake/control builders:
  - `sctp_send_initiate()`, `sctp_send_initiate_ack()`, `sctp_add_cookie()`,
  - `sctp_send_cookie_ack()`, `sctp_send_shutdown[_ack]()`, `sctp_send_asconf[_ack]()`, heartbeat ack helpers.
- CMSG parsing:
  - `sctp_find_cmsg()`, `sctp_process_cmsgs_for_init()`, `sctp_findassociation_cmsgs()`.
- Compile/runtime feature gates:
  - `INET`/`INET6`, `__Userspace__`, `__FreeBSD__`, `__APPLE__`, `_WIN32`,
  - `SCTP_EMBEDDED_V6_SCOPE`, mobility feature checks, NAT-friendly and AUTH feature flags,
  - many `SCTP_BASE_SYSCTL(...)` knobs (NAT parameter inclusion, checksum behavior, splitting thresholds, logging, etc.).

### Dependencies
- Heavy coupling to SCTP subsystems: auth, timers, asconf, input/indata, pcb/tcb/asoc state, congestion control callbacks, stream scheduler callbacks (`ss_functions`), and mbuf/route abstractions.
- OS/network stack integration via conditional APIs (`ip_output`, route cache objects, prison checks, UDP encapsulation, IPv6 scope embedding/recovery).

### Integration role
This file is the transmit coordinator between:
1. socket/user intent (`sndinfo`, `prinfo`, `authinfo`, sendall/EOF/abort),
2. association state machines (INIT, COOKIE, SHUTDOWN, ASCONF),
3. per-path network state (route, PMTU, cwnd/flight/rwnd, reachability),
4. final IP packet emission.

It is effectively the SCTP “send dataplane + control-plane serializer”.

### Risks and fragile areas
- Very high complexity and branching by platform/features; regression risk is high.
- Locking/refcount sensitivity (address refs, net refs, socket/tcb lock transitions, timer interaction).
- Source-address caching and invalidation (`net->ro._s_addr`, route free/realloc) can cause hard-to-debug reachability issues.
- Scope/NAT fallback mutates association scope temporarily (private-address retry path), easy to mis-handle.
- Large CMSG/parameter parsers are defensive but error-prone if length/alignment assumptions drift.
- Queue transitions (`outqueue` -> `send_queue` -> `sent_queue`) combine ownership, padding, auth-key refs, and TSN assignment; subtle leak/order bugs are possible.

### Study notes
- Read in this order for comprehension:
  1. `sctp_lowlevel_chunk_output()`
  2. `sctp_source_address_selection()` + choose_* helpers
  3. `sctp_med_chunk_output()` + `sctp_fill_outqueue()` / `sctp_move_to_outqueue()`
  4. INIT/INIT-ACK/cookie functions
  5. CMSG parsing and control chunk queue helpers.
- This chunk ends mid-function (`sctp_chunk_retransmission`), so retransmission completion logic and later helpers are not visible here.

### Chunk 2: `chunk-3dd537e1fc1b-00002-of-00002`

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
