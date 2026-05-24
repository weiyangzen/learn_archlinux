# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_output.h

Source group: `group-024323-f32e7cd9fa5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_output.h`

- **Purpose:** Public internal header for SCTP transmit-side APIs: address selection/scope checks, control-chunk emission (INIT/COOKIE/HEARTBEAT/SHUTDOWN/ABORT/ASCONF/SACK/etc), packet assembly, and socket-send entrypoints.
- **Important symbols/configuration:**  
  `SCTP_DATA_CHUNK_OVERHEAD(stcb)` toggles DATA vs I-DATA chunk overhead via `asoc.idata_supported`.  
  Core entrypoints include `sctp_output()`, `sctp_chunk_output()`, `sctp_sosend()`, plus many `sctp_send_*` control helpers and stream-reset helpers.
- **Platform/config gates:** Heavy `#if` split by `__FreeBSD__`, `__APPLE__`, `_WIN32`, `_KERNEL`, `__Userspace__`; function signatures vary (`thread`/`PKTHREAD`/`proc`), so ABI is compile-target dependent.
- **Dependencies:** Relies on SCTP core types (`sctp_inpcb`, `sctp_tcb`, `sctp_nets`, `sctp_ifa`, `mbuf`, routing/socket structs) and protocol layout from `sctp_header.h`.
- **Integration role:** This header is the contract consumed by PCB/input/timer/asconf code paths to trigger outbound control/data behavior and source-address/routing decisions.
- **Risks:** Signature divergence across OS branches can cause subtle build/runtime breakage; many side-effecting send helpers require strict call-site lock/state discipline not visible in this header alone.
- **Study notes:** Map each `sctp_send_*` declaration to state-machine transitions in `sctp_pcb.c`/input paths; pay special attention to userspace vs kernel `sctp_output()` call chains.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet/sctp_pcb.c`

- **Purpose:** Central SCTP PCB/association lifecycle engine: endpoint allocation/bind/free, association lookup/create/free, local/remote address inventory, VRF/interface/address bookkeeping, and stack init/teardown.
- **Important symbols/configuration:**  
  Global infra via `SCTP_BASE_INFO(...)` hashes/counters/zones and `system_base_info` (non-FreeBSD/userspace path).  
  Core lookup paths: `sctp_findassociation_*`, `sctp_findassoc_by_vtag()`, `sctp_tcb_special_locate()`, `sctp_endpoint_probe()`.  
  Lifecycle paths: `sctp_inpcb_alloc()`, `sctp_inpcb_bind()`, `sctp_inpcb_free()`, `sctp_aloc_assoc()`, `sctp_free_assoc()`.  
  Address/VRF paths: `sctp_allocate_vrf()`, `sctp_add_addr_to_vrf()`, `sctp_del_addr_from_vrf()`, `sctp_add_remote_addr()`, `sctp_del_remote_addr()`.
- **Dependencies:** Tied to almost all SCTP subsystems (`sctp_output`, `sctp_timer`, ASCONF/auth/reconfig, socket/mbuf layers, route lookup, OS jail/prison checks, IPv4/IPv6 scope handling helpers).
- **Integration role:** This file is the control-plane backbone connecting inbound demux, outbound eligibility, socket API semantics, per-association state, and memory/timer ownership.
- **Concurrency model:** Extensive lock/refcount choreography (`INP_INFO`, per-INP, per-TCB, addr locks, iterator locks, timer callbacks) plus atomic counters; correctness depends on strict lock order and refcount balancing.
- **Protocol/state behavior highlights:**  
  Supports TCP-style one-to-one and UDP-style one-to-many behavior, TCP pool handling, port reuse branches, vtag timewait filtering, and capability negotiation parsing from INIT/INIT-ACK (`ECN`, `PR-SCTP`, `AUTH`, `ASCONF`, `RECONFIG`, `I-DATA`, etc.).
- **Risks:**  
  Large conditional-compilation surface (`INET/INET6/__Userspace__/FreeBSD/Apple/Windows/SCTP_MVRF/SCTP_EMBEDDED_V6_SCOPE`) increases behavioral drift risk.  
  Complex free paths (`sctp_inpcb_free`/`sctp_free_assoc`) are race-prone and difficult to reason about.  
  Address-scope/link-local handling is subtle; comment notes unresolved multi link-local scope handling.  
  Manual queue draining/cleanup paths are long and error-sensitive (double-free/leak/refcount underflow hazards if invariants break).
- **Study notes:**  
  Trace one full inbound packet path: vtag fast lookup -> endpoint probe -> assoc selection -> net selection.  
  Then trace one teardown path: close/free -> timer stop -> queue purge -> hash/list removal -> zone free.  
  Build a lock-order cheat sheet from this file before changing behavior; it is the key to safe modifications.

