# Research: sources/base-system/networkmanager/src/n-dhcp4/src/util/test-packet.c

Source group: `group-004086-4ac80c02e5a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/n-dhcp4/src/util/link.c`
- **Purpose:** Test-only link orchestration helper for creating/moving veth/bridge devices, attaching IPv4 addresses, setting bridge master, and opening link-bound sockets in target netns.
- **Important symbols/config:** `link_new_veth()`, `link_new_bridge()`, `link_add_ip4()`, `link_del_ip4()`, `link_set_controller()`, `link_socket()`, internal `link_query()`/`link_move()`, `LINK_NULL` lifecycle via `link_deinit()`.
- **Dependencies:** `netns.*` for namespace switching/pinning; `socket_bind_if()` from `socket.*`; Linux `ip` userspace tool via `system()`; ioctls (`SIOCGIFHWADDR`), `if_nametoindex()`.
- **Integration role:** Provides fixture plumbing used by packet tests to build isolated topologies and bind sockets to specific interfaces/namespaces.
- **Risks:** Heavy `c_assert()` abort behavior; shell-command dependency on `ip`; possible race/name drift after moving interfaces (explicit `XXX` note); assumes no parallel caller conflict for temp names (`veth-parent`, `veth-child`, `ns-test`).
- **Study notes:** This file is intentionally non-production and trades robustness for deterministic test setup speed.

### `sources/base-system/networkmanager/src/n-dhcp4/src/util/link.h`
- **Purpose:** Public test utility API for `Link` objects (netns fd + ifindex + MAC).
- **Important symbols/config:** `struct Link`, `LINK_NULL`, constructors (`link_new_veth`, `link_new_bridge`), mutators (`link_add_ip4`, `link_del_ip4`), socket helper (`link_socket`), destructor (`link_deinit`).
- **Dependencies:** `c-stdaux`, ethernet/inet headers.
- **Integration role:** Shared contract used by tests and utility modules.
- **Risks:** Declares `link_set_master()` but implementation provides `link_set_controller()`; this API/ABI mismatch is a likely build/link bug unless handled elsewhere.
- **Study notes:** Lifetime model is fd-owning (`netns`), so `_c_cleanup_(link_deinit)` patterns are expected.

### `sources/base-system/networkmanager/src/n-dhcp4/src/util/netns.c`
- **Purpose:** Test-only wrappers around Linux network namespace creation/switching/pinning.
- **Important symbols/config:** `netns_new()`, `netns_get()/set()`, `netns_set_anonymous()`, `netns_pin()/unpin()`, `netns_new_dup()`, `netns_close()`.
- **Dependencies:** `unshare(CLONE_NEWNET)`, `setns()`, `/proc/self/ns/net`, bind-mount into `/run/netns/*`.
- **Integration role:** Core substrate for all cross-namespace test setup in `link.c` and packet tests.
- **Risks:** Global process-thread namespace mutations are observable externally; pin/unpin relies on unique names and mount permissions; assert-on-error can hard-abort test process.
- **Study notes:** `netns_new()` pattern (unshare, open ns fd, restore old ns) is key to “anonymous netns with persistent handle.”

### `sources/base-system/networkmanager/src/n-dhcp4/src/util/netns.h`
- **Purpose:** Header contract for namespace utility and cleanup helper.
- **Important symbols/config:** API declarations plus `netns_closep()` inline cleanup hook for `_c_cleanup_`.
- **Dependencies:** `c-stdaux`/stdlib.
- **Integration role:** Enables RAII-like fd cleanup in tests and helper modules.
- **Risks:** Caller must maintain fd validity conventions (`<0` means null object).
- **Study notes:** Minimal abstraction; most semantics are documented in `netns.c` comments.

### `sources/base-system/networkmanager/src/n-dhcp4/src/util/packet.c`
- **Purpose:** Packet-level UDP send/receive helpers on `AF_PACKET` sockets, plus checksum utilities and read-shutdown emulation.
- **Important symbols/config:** `packet_internet_checksum()`, `packet_internet_checksum_udp()` (pseudo-header aware), `packet_sendto_udp()`, `packet_recvfrom_udp()`, `packet_shutdown()`.
- **Dependencies:** Linux packet socket APIs (`PACKET_AUXDATA`, `TP_STATUS_CSUMNOTREADY`), IPv4/UDP headers, BPF socket filter attach.
- **Integration role:** Bridges low-level Ethernet packet I/O with DHCP-like UDP flows when regular IP routing/config is unavailable in tests.
- **Risks:** Drops malformed/non-IPv4/fragmented packets silently (returns success with 0 bytes); checksum logic assumes kernel auxdata correctness; raw header construction must track protocol invariants.
- **Study notes:** Receive path correctly handles variable IPv4 header length (`ihl`) and validates both IP and UDP checksums when available.

### `sources/base-system/networkmanager/src/n-dhcp4/src/util/packet.h`
- **Purpose:** Public interface for packet helpers and checksum routines.
- **Important symbols/config:** `struct packet_sockaddr_ll` (extended `sll_addr[32]` for larger hardware addresses), send/recv/shutdown APIs, inline `packet_recv_udp()` convenience wrapper.
- **Dependencies:** Linux `if_packet` + inet types.
- **Integration role:** Shared utility API used by `test-packet.c`.
- **Risks:** Custom sockaddr type must stay layout-compatible with kernel expectations for fields consumed by `sendmsg`.
- **Study notes:** The extended address struct is an explicit portability fix for hardware address sizes beyond classic Ethernet constants.

### `sources/base-system/networkmanager/src/n-dhcp4/src/util/socket.c`
- **Purpose:** Socket binding helpers with safer interface-index binding when kernel supports it.
- **Important symbols/config:** `socket_SIOCGIFNAME()` (`ioctl(SIOCGIFNAME)`), `socket_bind_if()` tries `SO_BINDTOIFINDEX` then falls back to `SO_BINDTODEVICE`.
- **Dependencies:** `setsockopt`, `ioctl`, kernel feature macro `SO_BINDTOIFINDEX`.
- **Integration role:** Used by `link_socket()` to bind created sockets to specific interfaces inside target netns.
- **Risks:** Fallback path has ifindex→ifname race if interface is renamed; relies on kernel behavior differences by version.
- **Study notes:** Good compatibility design: new fast path, explicit `ENOPROTOOPT` fallback for older kernels.

### `sources/base-system/networkmanager/src/n-dhcp4/src/util/socket.h`
- **Purpose:** Header for socket utility helpers.
- **Important symbols/config:** Declares `socket_SIOCGIFNAME()` and `socket_bind_if()`.
- **Dependencies:** Implicitly needs `IFNAMSIZ` type context from including translation unit.
- **Integration role:** API boundary consumed by `link.c`.
- **Risks:** Header itself does not include `<net/if.h>` though it uses `IFNAMSIZ`; may depend on include order/transitive includes.
- **Study notes:** Keep include hygiene in mind if reused in stricter standalone compilation units.

### `sources/base-system/networkmanager/src/n-dhcp4/src/util/test-packet.c`
- **Purpose:** End-to-end tests for checksum correctness and packet/UDP interoperability across isolated netns and veth links.
- **Important symbols/config:** `test_checksum*`, transport matrix tests (`packet->packet`, `packet->udp`, `udp->packet`, `udp->udp`), behavior tests (`test_shutdown`, `test_ip_hdr`), topology setup via `netns_new()` + `link_new_veth()`.
- **Dependencies:** `link.*`, `netns.*`, `packet.*`, `n-dhcp4-private.h` (`N_DHCP4_DSCP_DEFAULT`), Linux packet sockets.
- **Integration role:** Validates utility-layer guarantees that higher DHCP logic can rely on (raw packet path, checksum validity, non-default header shapes, socket shutdown semantics).
- **Risks:** Requires privileges/capabilities for netns + raw socket operations; heavy assert-based fail-fast means little diagnostic recovery; timing/environment-sensitive in constrained CI.
- **Study notes:** Strong coverage of corner cases (broadcast/unicast, auxdata checksum handling, IP options/variable `ihl`, post-shutdown drain behavior).

