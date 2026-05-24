# Research: sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4-c-connection.c

Source group: `group-004084-ce74b0c76c1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/networkmanager/src/n-dhcp4/src/libndhcp4.sym`
- **Purpose:** ELF version-script exporting the public `libndhcp4` ABI (`LIBNDHCP4_1`) while hiding everything else.
- **Important symbols/config:** Client config/probe/client/lease APIs and server config/server/lease APIs are explicitly exported; `local: *;` enforces hidden-by-default internals.
- **Dependencies:** Consumed by linker via `--version-script` from Meson.
- **Integration role:** Defines the contract boundary for NetworkManager (and other consumers) against this library.
- **Risks/study notes:** Export list includes server lease APIs that are currently stubbed in code; ABI exists even where behavior is incomplete.

### FILE: `sources/base-system/networkmanager/src/n-dhcp4/src/meson.build`
- **Purpose:** Builds `libndhcp4` (private static core + shared library), installs headers/pkg-config, and wires tests.
- **Important symbols/config:** `-fvisibility=hidden`, `-Wl,--version-script=libndhcp4.sym`, `soversion: 0`; dependencies are `dep_clist`, `dep_csiphash`, `dep_cstdaux`.
- **Dependencies:** Links many client/server/socket/util C units; tests cover API visibility, connection/message/socket/util behavior, and a client runner.
- **Integration role:** Enforces symbol hygiene and exposes a reusable dependency object (`libndhcp4_dep`) for internal tests/subprojects.
- **Risks/study notes:** Shared library built from extracted objects of a static target; this pattern is deliberate but can complicate debug symbol/source mapping.

### FILE: `sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4-c-connection.c`
- **Purpose:** Client-side wire/session engine: socket mode transitions (packet ↔ UDP), request creation/sending, retry timing, and inbound packet verification.
- **Important symbols/config:** `NDhcp4CConnection` states (`INIT/PACKET/DRAINING/UDP/CLOSED`), request constructors (`*_discover_new`, `*_select_new`, etc.), `n_dhcp4_c_connection_dispatch_*`.
- **Dependencies:** Socket helpers (`n_dhcp4_c_socket_*`), message wrappers (`incoming/outgoing`), epoll, timer timestamps, logging queue.
- **Integration role:** Lower transport layer used by probe FSM; probe drives transitions, connection handles protocol I/O details.
- **Risks/study notes:**  
  - `outgoing_set_secs()` computes `base_time - start_time`; if `start_time >= base_time`, unsigned underflow can force `secs` to clamp high.  
  - MTU hint path exists (`connection->mtu`) but requires upstream propagation.  
  - Uses strict message filters (xid/chaddr/client-id), good for correctness but may drop nonconforming servers.

### FILE: `sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4-c-lease.c`
- **Purpose:** Public client-lease wrapper over incoming DHCP messages plus derived absolute timers (`t1/t2/lifetime`).
- **Important symbols/config:** `n_dhcp4_client_lease_new/ref/unref`, accessors (`get_yiaddr`, `get_lifetime`, `query`), transitions (`select/accept/decline`).
- **Dependencies:** `NDhcp4Incoming`, probe transition callbacks, linked-list membership in probe offer list.
- **Integration role:** Event payload object for OFFER/GRANTED/EXTENDED flow and user decisions.
- **Risks/study notes:**  
  - `lease_query()` intentionally blocks protocol-internal options.  
  - Comment says “only explicitly requested options should be queryable” but enforcement is TODO (`XXX`).  
  - Timeout reconciliation is defensive (recomputes invalid T1/T2 from lifetime).

### FILE: `sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4-c-probe.c`
- **Purpose:** Main client probe finite-state machine (INIT/SELECTING/REQUESTING/BOUND/RENEWING/REBINDING/etc.) and policy timing/backoff logic.
- **Important symbols/config:** Probe config setters, random seed init, transition handlers (`transition_*`), event raisers, timer+I/O dispatch.
- **Dependencies:** `c-siphash` + `getauxval(AT_RANDOM)` for jitter seeding, connection layer, lease layer, client event queue.
- **Integration role:** Owns one DHCP session lifecycle on top of `NDhcp4Client`; translates socket/protocol events into public client events.
- **Risks/study notes:**  
  - `inform_only` setter is documented as not implemented.  
  - `n_dhcp4_client_probe_update_mtu()` is stubbed (`return 0`), so MTU updates may not reach connection behavior.  
  - `n_dhcp4_client_probe_release()` unlinks `current_lease` but does not unref it here (potential lifetime leak depending on later cleanup paths).

### FILE: `sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4-client.c`
- **Purpose:** Public client object API: config management, lifecycle/refcounting, epoll+timer dispatch loop, probe creation, and event queue/logging.
- **Important symbols/config:** `n_dhcp4_client_new/dispatch/pop_event/probe/update_mtu`, strict config validation (ifindex, transport, MAC lengths, client-id).
- **Dependencies:** epoll/timerfd (`CLOCK_BOOTTIME` with MONOTONIC fallback), probe module, linked-list event nodes.
- **Integration role:** Top-level embedding point for apps (e.g., NetworkManager); exposes one FD and nonblocking dispatch contract.
- **Risks/study notes:**  
  - Event model requires consumers to pop promptly; old public nodes are reclaimed on later pops.  
  - Handles OOM logging via static “nomem” node to preserve signal of dropped logs.  
  - `update_mtu()` stores `client->mtu`, but effectiveness depends on probe/connection implementation completeness.

### FILE: `sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4-incoming.c`
- **Purpose:** DHCP message parser + option linearizer (merges duplicated options and handles FILE/SNAME overload transparently).
- **Important symbols/config:** `n_dhcp4_incoming_new/query/*_query_*`, internal `prefetch/merge/linearize`.
- **Dependencies:** DHCP struct definitions from private header, endian/network helpers.
- **Integration role:** Canonical read-path for both client and server code; provides O(1) post-parse option lookup.
- **Risks/study notes:**  
  - Malformed option tails are often “bail out and stop parsing” rather than hard-fail, which is tolerant but may hide truncation.  
  - Returned option pointers refer to linearized storage; callers must not alias-cast misaligned data.

### FILE: `sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4-outgoing.c`
- **Purpose:** DHCP outgoing message builder with MTU-aware sizing and option overloading into `file`/`sname`.
- **Important symbols/config:** `n_dhcp4_outgoing_new/append/get_raw`, helper appenders for common options, header setters (`xid`, `secs`, `yiaddr`).
- **Dependencies:** DHCP constants/structs, endian helpers.
- **Integration role:** Canonical write-path for client requests and server replies.
- **Risks/study notes:**  
  - Enforces reserved-space accounting for END/OVERLOAD but no semantic option validation beyond asserts.  
  - Overload behavior is append-order sensitive; large options can cause early exhaustion and `N_DHCP4_E_NO_SPACE`.

### FILE: `sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4-private.h`
- **Purpose:** Internal contract: constants, enums, struct layouts, macros, and cross-module prototypes.
- **Important symbols/config:** DHCP option/message enums, state enums, core structs (`NDhcp4Client`, `Probe`, `Lease`, `Connection`, `Server*`), error extensions (`N_DHCP4_E_*`), logging macro.
- **Dependencies:** `c-list`, `c-stdaux`, libc networking/time/syslog, public `n-dhcp4.h`.
- **Integration role:** Central glue ensuring all C units share identical ABI/layout for internal objects.
- **Risks/study notes:**  
  - Contains both client and server internals; many server APIs are declared but partially unimplemented in source.  
  - `NDhcp4Outgoing.userdata` and `NDhcp4Incoming.userdata` carry critical timing/state coupling across modules.

### FILE: `sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4-s-connection.c`
- **Purpose:** Server-side I/O connection handling: receive/classify client messages and send replies via relay/unicast/broadcast/packet rules.
- **Important symbols/config:** `n_dhcp4_s_connection_dispatch_io`, request classification into internal message types, `*_offer_new/*_ack_new/*_nak_new`, `send_reply`.
- **Dependencies:** UDP + packet socket helpers, incoming/outgoing builders, RFC2131 routing logic.
- **Integration role:** Transport/protocol adapter beneath server API.
- **Risks/study notes:**  
  - Classifier supports only key message types; unsupported ones are dropped as unexpected.  
  - Reply generation requires client `MAX_MESSAGE_SIZE`; strict dependency may reject clients omitting it.

### FILE: `sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4-s-lease.c`
- **Purpose:** Intended server-lease abstraction around incoming requests.
- **Important symbols/config:** `new/ref/unref/query` exist; `append/offer/ack/nack` are stubs returning `-ENOTRECOVERABLE`.
- **Dependencies:** Incoming parser, server lease list linkage.
- **Integration role:** Public server lease API surface (exported in symfile) but mostly not implemented.
- **Risks/study notes:** High incompleteness risk: exported functions exist but core server-side lease actions are TODO.

### FILE: `sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4-server.c`
- **Purpose:** Public server object skeleton (config, lifecycle, dispatch, events, IP attachment).
- **Important symbols/config:** `n_dhcp4_server_new/get_fd/dispatch/pop_event/add_ip`, server event node helpers.
- **Dependencies:** Server connection module, linked-list event queue.
- **Integration role:** Entry point for embedding DHCP server behavior, but currently thin.
- **Risks/study notes:**  
  - `n_dhcp4_server_free()` does not call `n_dhcp4_s_connection_deinit()` or release lease list: likely resource leaks/incomplete teardown.  
  - `dispatch()` reads packets but does not yet raise lease/events from them in this file; functionality appears unfinished.

