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
