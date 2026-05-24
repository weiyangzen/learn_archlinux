# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet6/sctp6_usrreq.c

Source group: `group-024330-3b135b165914`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet6/meson.build`
- **Purpose**: Build wiring for the IPv6 SCTP user-request implementation in this subtree.
- **Important symbols/config**:
  - `sources += files('sctp6_usrreq.c')`: adds the IPv6 SCTP request/input implementation unit to this target.
- **Dependencies**: Implicitly depends on Meson target context where `sources` is defined and compiled with the rest of usrsctp.
- **Integration role**: Ensures `sctp6_usrreq.c` is compiled; without this, IPv6-side SCTP socket/input handlers in this module would be absent.
- **Risks**:
  - Minimal here; main risk is accidental omission/duplication of source listing during refactors.
- **Study notes**:
  - This file is purely inclusion metadata; behavioral analysis belongs to `sctp6_usrreq.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet6/sctp6_usrreq.c`
- **Purpose**: Core IPv6 SCTP protocol glue for kernel/userspace variants: packet input path, ICMPv6 control handling, socket lifecycle ops, bind/connect/send/address queries, and protocol request dispatch tables.
- **Important symbols/config**:
  - Compile gates: `INET6`, `__Userspace__`, OS-specific branches (`__FreeBSD__`, `__APPLE__`, `_WIN32`).
  - Address conversion helpers (userspace/INET):  
    - `in6_sin6_2_sin`, `in6_sin6_2_sin_in_sock`, `in6_sin_2_v4mapsin6`.
  - Input path:
    - `sctp6_input_with_port` / `sctp6_input`: validates packet framing/length, handles checksum-offload logic, extracts ECN bits, builds src/dst sockaddr_in6, invokes `sctp_common_input_processing`.
  - ICMPv6/control:
    - `sctp6_notify`: reacts to unreachable/param-problem/packet-too-big and adjusts path state/PMTU.
    - `sctp6_ctlinput`: maps ICMPv6 control info to association/net, validates vtag/init-tag before notifying.
  - Socket ops:
    - `sctp6_attach`, `sctp6_bind`, `sctp6_connect`, `sctp6_send`, `sctp6_abort`, `sctp6_disconnect`, `sctp6_getaddr`, `sctp6_peeraddr`, `sctp6_in6getaddr`, `sctp6_getpeeraddr`.
  - Dispatch integration:
    - `struct pr_usrreqs sctp6_usrreqs` (or `sctp6_usrreq` on older stacks).
  - Tunables/stat hooks:
    - Uses `SCTP_BASE_SYSCTL(...)`, socket flags like `SCTP_PCB_FLAGS_*`, CRC/packet counters `SCTP_STAT_INCR*`.
- **Dependencies**:
  - Heavy dependency on usrsctp core internals: PCB/association/net structs, timers, locks, routing/address selection, output/input engines.
  - IPv6/IP stack headers (`ip6_hdr`, `icmp6`, sockaddr semantics), mbuf APIs, OS networking primitives (epoch locks, `in6_setscope`, protocol user-request hooks).
- **Integration role**:
  - Acts as the IPv6-facing boundary between OS socket/IP plumbing and SCTP core state machine.
  - Bridges dual-stack behavior (v6-only vs v4-mapped handling) and forwards to generic SCTP core (`sctp_output`, `sctp_common_input_processing`, association alloc/find/free).
- **Risks**:
  - High complexity from many OS/Userspace conditional branches; behavior drift across platforms is likely.
  - Concurrency/locking sensitivity (`SCTP_INP_*`, `SCTP_TCB_*`, socket locks, epoch regions); easy to introduce races/refcount bugs.
  - Subtle dual-stack edge cases (v4-mapped addresses, `IPV6_V6ONLY`, fallback v4 mapping in getaddr/peeraddr).
  - MTU/error-handling correctness relies on ICMP parsing and tag validation paths; malformed packet handling must remain strict.
- **Study notes**:
  - Best entry points: trace `sctp6_input_with_port` (RX), `sctp6_send`/`sctp6_connect` (TX/setup), then `sctp6_ctlinput` (error feedback loop).
  - Build a lock/state map for `inp` vs `stcb` transitions before modifying lifecycle functions.
  - Keep platform branches side-by-side during review; many code paths are nearly equivalent but not identical.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/sctp/usrsctp/usrsctplib/netinet6/sctp6_var.h`
- **Purpose**: Public/protected declarations for IPv6 SCTP module interfaces.
- **Important symbols/config**:
  - Include guard `_NETINET6_SCTP6_VAR_H_`.
  - Userspace conversion helper declarations under `__Userspace__ && INET`.
  - Kernel-facing declarations:
    - `sctp6_input`, `sctp6_input_with_port`, `sctp6_output`, `sctp6_ctlinput`, `sctp6_notify`.
    - `extern struct pr_usrreqs sctp6_usrreqs` (non-userspace kernel).
    - `SYSCTL_DECL(_net_inet6_sctp6)` for FreeBSD kernel integration.
  - OS-signature differences for Apple ctlinput variant and input prototypes.
- **Dependencies**:
  - Requires socket/mbuf/sctp core types to be visible before inclusion.
  - Conditioned by `_KERNEL`, `__Userspace__`, and per-OS macros.
- **Integration role**:
  - Contract layer matching `sctp6_usrreq.c` definitions with network stack call sites.
  - Encodes ABI-level prototype differences needed per platform.
- **Risks**:
  - Prototype drift risk if `sctp6_usrreq.c` signatures change without synchronized header update.
  - Macro-condition mismatch can silently break builds on less-tested platform combos.
- **Study notes**:
  - Treat as authoritative for expected callable surface of IPv6 SCTP path.
  - When refactoring, verify each conditional prototype still matches implementation branches exactly.

