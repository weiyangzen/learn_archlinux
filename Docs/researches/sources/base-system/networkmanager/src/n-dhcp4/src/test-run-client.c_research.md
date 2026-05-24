# Research: sources/base-system/networkmanager/src/n-dhcp4/src/test-run-client.c

Source group: `group-004085-dedf5c02657e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4-socket.c`
- **Purpose:** Low-level DHCPv4 socket layer for both client and server, covering socket creation plus raw/UDP send/receive paths.
- **Important symbols/config:**
  - Client socket constructors: `n_dhcp4_c_socket_packet_new()`, `n_dhcp4_c_socket_udp_new()`
  - Server socket constructors: `n_dhcp4_s_socket_packet_new()`, `n_dhcp4_s_socket_udp_new()`
  - Shared send helper: `n_dhcp4_socket_packet_send()`
  - Directional send/recv wrappers: `n_dhcp4_c_*`, `n_dhcp4_s_*`
  - Classic BPF filters (`SO_ATTACH_FILTER`) enforce DHCP op + magic-cookie checks and port constraints.
  - DSCP/TOS handling via `IP_TOS` (`dscp << 2`); server UDP uses `IPTOS_CLASS_CS6`.
- **Dependencies:** Linux socket APIs (`AF_PACKET`, `AF_INET`, ancillary `IP_PKTINFO`), `util/packet.h` (`packet_sendto_udp`, `packet_recv_udp`), `util/socket.h` (`socket_bind_if`), internal DHCP message types from `n-dhcp4-private.h`.
- **Integration role:** Bridges DHCP state machine/connection logic to kernel networking primitives, including pre-address packet mode and post-address UDP mode.
- **Risks:**
  - Filter assumptions (header layout/length correctness) are strict; malformed/unexpected packets are dropped early.
  - Several paths use `c_assert` for control-message expectations; unexpected ancillary layout can hard-abort.
  - Return-path inconsistency risk: some branches convert to `-errno` after helper errors, which can obscure original helper code.
  - DSCP sentinel semantics are implicit (callers may pass values like `-1` cast to `uint8_t`).

## `sources/base-system/networkmanager/src/n-dhcp4/src/n-dhcp4.h`
- **Purpose:** Public API/ABI contract for `n-dhcp4` client/server library.
- **Important symbols/config:**
  - Opaque types for client/server/config/lease/probe/event objects.
  - Public enums: error classes, transport types, client/server event types.
  - Client/server lifecycle APIs: `*_new/ref/unref`, `dispatch`, `pop_event`, lease/probe actions.
  - Config surfaces for interface, transport, MAC, broadcast behavior, requested options, DSCP, start-delay.
  - RAII-like inline cleanup helpers (`*_freep`, `*_unrefp`, etc.).
- **Dependencies:** Standard C + networking headers; C++ extern guards.
- **Integration role:** Consumed by downstream users and tests; internal files implement this contract.
- **Risks:**
  - Public exposure of `_N_*` sentinel-style enum constants ties ABI to internal ordering.
  - Event unions require strict matching between `event` tag and accessed union member.

## `sources/base-system/networkmanager/src/n-dhcp4/src/test-api.c`
- **Purpose:** API visibility/linkability test, not behavioral verification.
- **Important symbols/config:**
  - `test_api_constants()`: asserts constants/enums are defined.
  - `test_api_types()`: verifies opaque/public type visibility.
  - `test_api_functions()`: takes function addresses to force symbol presence.
- **Dependencies:** `n-dhcp4.h`, `assert`.
- **Integration role:** Build-time regression guard for exported headers/symbol surface.
- **Risks/gaps:**
  - Does not validate runtime behavior, signatures, or semantic correctness.
  - Coverage is partial for API surface (presence test can miss omitted symbols unless explicitly listed).

## `sources/base-system/networkmanager/src/n-dhcp4/src/test-connection.c`
- **Purpose:** End-to-end connection tests across DHCP flows using network namespaces + veth.
- **Important symbols/config:**
  - Poll helpers: `test_poll_client()`, `test_poll_server()`
  - Flow tests: discover/select/reboot/rebind/renew/decline/release sequences.
  - Connection lifecycle: `n_dhcp4_s_connection_*`, `n_dhcp4_c_connection_*`
  - Uses epoll (`N_DHCP4_CLIENT_EPOLL_IO`) for client side.
- **Dependencies:** Internal API (`n-dhcp4-private.h`), test namespace/link helpers (`util/netns.h`, `util/link.h`), packet utilities.
- **Integration role:** Verifies interaction between socket layer, message builders/parsers, and client/server connection state transitions.
- **Risks/gaps:**
  - Heavy `c_assert` + blocking waits can hang/fail hard instead of producing diagnostic-rich failures.
  - Primarily happy-path coverage; limited negative/error-path validation.

## `sources/base-system/networkmanager/src/n-dhcp4/src/test-message.c`
- **Purpose:** Unit tests for DHCP message parsing/building primitives.
- **Important symbols/config:**
  - `test_outgoing()` validates outgoing object allocation/free.
  - `test_incoming()` checks malformed rejection, magic-cookie requirement, option-overload behavior (`SNAME`/`FILE`), and option concatenation.
- **Dependencies:** `n-dhcp4-private.h`, endian helpers.
- **Integration role:** Protects core parser correctness that higher layers rely on for safe packet interpretation.
- **Risks/gaps:**
  - Focused on selected parser rules; not comprehensive/fuzz-like.
  - Mostly asserts expected positives and a few malformed cases; limited adversarial coverage.

## `sources/base-system/networkmanager/src/n-dhcp4/src/test-run-client.c`
- **Purpose:** Executable DHCP client test runner with CLI controls for integration/manual testing.
- **Important symbols/config:**
  - `Manager` wrapper around `NDhcp4Client` + active probe.
  - Lease extraction helpers for router/DNS/subnet/prefix.
  - Event loop in `manager_dispatch()` handles OFFER/GRANTED/etc and triggers lease actions.
  - `parse_argv()` supports interface/MAC/client-id/request params/lifetime/test mode.
  - `manager_add()` applies lease via shelling out to `ip` commands.
- **Dependencies:** Public + private DHCP headers, polling, getopt, libc networking helpers, `test_setup()`.
- **Integration role:** Operational harness for driving client behavior outside narrow unit tests.
- **Risks:**
  - CLI parsing is intentionally “short-and-dirty”; weak validation in places (e.g., hex parsing accepts non-hex chars as zero nibble).
  - Uses `system()` for network config, coupling correctness to shell/env and command availability.
  - Event-union field usage should match event tags exactly; misuse here could silently rely on union aliasing.

## `sources/base-system/networkmanager/src/n-dhcp4/src/test-socket.c`
- **Purpose:** Integration tests for socket helper layer in packet and UDP modes.
- **Important symbols/config:**
  - Socket creation wrappers per namespace (`test_*_socket_new`).
  - Communication scenarios:
    - client(packet) -> server(udp)
    - client(udp) -> server(udp)
    - server(packet) -> client(packet)
    - server(udp) -> client(udp)
  - Multi-server bind behavior test validates per-interface server-port exclusivity.
- **Dependencies:** `n-dhcp4-private.h`, netns/link/packet test utilities, poll.
- **Integration role:** Directly validates `n-dhcp4-socket.c` behavior and interop expectations.
- **Risks/gaps:**
  - Polling is blocking and assert-based; failures are abrupt.
  - Minimal coverage for malformed traffic and transient kernel/network errors.

## `sources/base-system/networkmanager/src/n-dhcp4/src/test.h`
- **Purpose:** Common environment bootstrap for networking tests requiring namespace isolation and elevated-like capabilities.
- **Important symbols/config:**
  - `test_raise_memlock()` raises `RLIMIT_MEMLOCK` best-effort.
  - `test_unshare_user_namespace()` maps current user/group to uid/gid 0 in new userns.
  - `test_setup()` unshares user/net/mount namespaces, makes mounts private, mounts `/run` tmpfs, creates `/run/netns`.
- **Dependencies:** Linux namespaces, procfs uid/gid mapping files, mount APIs, rlimit APIs.
- **Integration role:** Foundational test precondition for raw sockets/BPF/netns-based integration tests.
- **Risks:**
  - Environment-sensitive: kernel/userns restrictions or mount limitations will fail tests early.
  - Assertion-first design favors strictness over graceful skip/degradation.

