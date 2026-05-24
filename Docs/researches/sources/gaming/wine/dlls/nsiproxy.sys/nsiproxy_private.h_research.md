# Research: sources/gaming/wine/dlls/nsiproxy.sys/nsiproxy_private.h

Source group: `group-019235-01cf835663eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/nsiproxy.sys/Makefile.in`
- **Purpose:** Build recipe for `nsiproxy.sys` plus its Unix sidecar `nsiproxy.so`.
- **Important symbols/config:** `MODULE=nsiproxy.sys`, `UNIXLIB=nsiproxy.so`, `IMPORTS=ntoskrnl`, `UNIX_LIBS=$(PROCSTAT_LIBS)`, native subsystem linker flag.
- **Dependencies:** Compiles `device.c`, `icmp_echo.c`, `ip.c`, `ndis.c`, `nsi.c`, `tcp.c`, `udp.c`.
- **Integration role:** Defines dual-world structure (Windows driver entrypoints + Unix implementation via Wine unixlib).
- **Risks:** Build/runtime behavior depends on platform libs/macros (notably proc/stat and OS-specific networking headers).
- **Study notes:** Good first map of module boundaries and where cross-file responsibilities live.

### `sources/gaming/wine/dlls/nsiproxy.sys/device.c`
- **Purpose:** Windows-facing kernel-driver shim handling IOCTLs, IRP lifecycle, async ICMP completion, and NSI change notifications.
- **Important symbols/config:** `nsi_ioctl`, `DriverEntry`, `notification_queue`, `nsiproxy_cs`, `icmp_echo_completion_cs`, IOCTL handlers (`ENUMERATE_ALL`, `GET_*`, `ICMP_ECHO`, `CHANGE_NOTIFICATION`), `enum unix_calls`.
- **Dependencies:** WDM/IRP APIs, Wine unixlib call bridge (`WINE_UNIX_CALL`), shared structs from `nsiproxy_private.h`.
- **Integration role:** Marshals user buffers into NSI/ICMP parameter blocks and forwards to Unix side (`nsi.c`/`icmp_echo.c`), then completes IRPs.
- **Risks:** Cancellation and completion races are carefully managed but complex; notification request validation is marked `FIXME`; output size handling can be permissive (`IoStatus.Information = out_len` patterns).
- **Study notes:** Trace IRP cancel paths (`icmp_echo_cancel`, `change_notification_cancel`) and notification matching (`module` + `table`) for correctness audits.

### `sources/gaming/wine/dlls/nsiproxy.sys/icmp_echo.c`
- **Purpose:** Unix implementation of ICMP echo send/listen/cancel/close for IPv4/IPv6, producing Windows-compatible reply layouts.
- **Important symbols/config:** `family_ops` vtable, `icmp_data`, handle table (`MAX_HANDLES`, `handle_alloc/free`), `icmp_send_echo`, `icmp_listen`, `icmp_cancel_listen`, `icmp_close`.
- **Dependencies:** POSIX sockets/poll/pipe, Linux ping-socket behavior branch, Windows IP status/reply structs from private header.
- **Integration role:** Executes async ping workflow requested by `device.c`; maps raw Unix packet/control data into Windows `ICMP_ECHO_REPLY`/`ICMPV6_ECHO_REPLY` semantics.
- **Risks:** Fixed handle cap (256), OS/socket-permission variance (raw socket fallback), parser fragility on truncated/control-message paths, endian/checksum assumptions.
- **Study notes:** Focus on `family_ops` hooks and error mapping (`errno_to_ip_status`) to understand cross-platform behavior differences.

### `sources/gaming/wine/dlls/nsiproxy.sys/ip.c`
- **Purpose:** Implements IPv4/IPv6 NSI tables (compartments, ICMP stats, IP stats, interfaces, unicast, neighbors, routes).
- **Important symbols/config:** `ipv4_tables`/`ipv6_tables`, `ip_interface_fill`, `ip_unicast_enumerate_all`, `ipv4_neighbour_enumerate_all`, `ipv4_forward_enumerate_all`, `ipv6_forward_enumerate_all`, many `/proc`/`sysctl` parsers.
- **Dependencies:** `getifaddrs`, `/proc/net/*`, `/proc/sys/*`, route/ARP sysctl APIs, NDIS lookups via `nsi_*` helpers.
- **Integration role:** Core data provider for NSI IP module IDs consumed through `nsi.c` dispatcher and exposed to Windows callers via `device.c`.
- **Risks:** Significant platform-conditional behavior; multiple `FIXME`/`NOT_IMPLEMENTED` paths (notably IPv6 neighbor table), parser brittleness, partial Windows-semantic emulation.
- **Study notes:** Prioritize table-by-table parity checks against Windows NSI expectations; route and neighbor code has most platform-specific complexity.

### `sources/gaming/wine/dlls/nsiproxy.sys/ndis.c`
- **Purpose:** Implements NSI NDIS interface inventory and mapping between Unix interface names, indices, LUIDs, and GUID-like IDs.
- **Important symbols/config:** `if_entry` cache list, `if_list_lock`, `update_if_table`, `ifinfo_enumerate_all`, `ifinfo_get_all_parameters`, `ifinfo_get_parameter`, conversion helpers.
- **Dependencies:** `if_nameindex`, ioctl/sysctl for link and phys data, Linux wireless detection, Wine list utilities.
- **Integration role:** Foundational identity layer used by IP/TCP/UDP modules for interface correlation (`convert_*` helpers).
- **Risks:** Cache growth with no eviction, synthetic GUID/LUID semantics may diverge from Windows edge cases, partial parameter-offset support (`FIXME` for unsupported offsets).
- **Study notes:** This file is key for cross-module key stability; verify LUID/index consistency before debugging higher-level table mismatches.

### `sources/gaming/wine/dlls/nsiproxy.sys/nsi.c`
- **Purpose:** Central NSI dispatcher plus unixlib entry wiring; routes calls to module tables and provides notification event ingestion.
- **Important symbols/config:** `modules[]`, `get_module_table`, `nsi_enumerate_all_ex`, `nsi_get_all_parameters_ex`, `nsi_get_parameter_ex`, `__wine_unix_call_funcs`.
- **Dependencies:** Module exports from `ndis/ip/tcp/udp`, Linux rtnetlink or macOS kernel event sockets for notifications.
- **Integration role:** Control-plane hub between Windows-side `WINE_UNIX_CALL` opcodes and concrete per-table implementations.
- **Risks:** Notification queue is fixed-size (256), event coverage limited (primarily unicast address changes), unsupported platforms return `STATUS_NOT_IMPLEMENTED`.
- **Study notes:** Use this file to understand end-to-end call paths and strict size validation behavior before module-specific debugging.

### `sources/gaming/wine/dlls/nsiproxy.sys/nsiproxy_private.h`
- **Purpose:** Shared ABI structs for ICMP unix-call params/replies and NSI notification payloads.
- **Important symbols/config:** `icmp_handle`, `icmp_*_params`, `icmp_echo_reply_32/64`, `nsi_get_notification_params`.
- **Dependencies:** Uses Wine/Windows networking types (`SOCKADDR_INET`, `NPI_MODULEID`).
- **Integration role:** Contract between `device.c` and Unix handlers (`icmp_echo.c`, `nsi.c`).
- **Risks:** Struct layout/packing is compatibility-critical; pointer-sized reply variants (`32/64`) must match caller expectations exactly.
- **Study notes:** Treat as wire format; review alongside IOCTL buffer construction in `device.c`.

### `sources/gaming/wine/dlls/nsiproxy.sys/tcp.c`
- **Purpose:** NSI TCP stats and TCP connection table enumeration (all/established/listening).
- **Important symbols/config:** `tcp_stats_get_all_parameters`, `tcp_conns_enumerate_all`, `tcp_all_enumerate_all`, `tcp_estab_enumerate_all`, `tcp_listen_enumerate_all`, `tcp_tables`.
- **Dependencies:** Linux `/proc/net/snmp` or BSD sysctl stats; Wine server request `get_tcp_connections`; IPv6 scope helpers.
- **Integration role:** Supplies TCP module tables to dispatcher for NSI consumers.
- **Risks:** Some metadata placeholders (`create_time`, `mod_info` as `FIXME`/zero), server reply sizing can return overflow paths requiring caller care.
- **Study notes:** For behavior diffs, inspect Wine server-side `get_tcp_connections` producer and state filtering semantics.

### `sources/gaming/wine/dlls/nsiproxy.sys/udp.c`
- **Purpose:** NSI UDP stats and endpoint enumeration.
- **Important symbols/config:** `udp_stats_get_all_parameters`, `udp_endpoint_enumerate_all`, `udp_num_addrs`, `udp_tables`.
- **Dependencies:** Linux `/proc/net/snmp` + `/proc/net/snmp6` or BSD sysctl; Wine server request `get_udp_endpoints`.
- **Integration role:** Supplies UDP module data for NSI queries.
- **Risks:** `udp_num_addrs` has explicit `FIXME` (does not filter by family), partial platform coverage, endpoint metadata fields left zeroed (`create_time`, `mod_info`).
- **Study notes:** Validate family-specific correctness first; endpoint count may be inflated for mixed IPv4/IPv6 workloads.

### `sources/gaming/wine/dlls/nsiproxy.sys/unix_private.h`
- **Purpose:** Shared Unix-side private API: helper wrappers around NSI calls, module/table abstractions, conversion helpers, and utility functions.
- **Important symbols/config:** `module_table`/`module`, inline wrappers (`nsi_enumerate_all`, `nsi_get_all_parameters`, `convert_*`), `IPV4_ADDR` macro, `ascii_strcasecmp` helpers.
- **Dependencies:** Relies on module registration (`extern ..._module`) and NSI struct definitions from Wine headers.
- **Integration role:** Common glue used across `ip.c`, `ndis.c`, `tcp.c`, `udp.c`, and dispatcher `nsi.c`.
- **Risks:** Inline wrappers hide strict parameter contracts; incorrect size/offset usage propagates subtle errors across modules.
- **Study notes:** Use as the canonical reference for table callback signatures and cross-module conversion flow.

