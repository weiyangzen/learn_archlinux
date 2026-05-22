# Research: sources/base-system/bluez/tools/iso-tester.c

## Purpose
`iso-tester.c` is BlueZ’s large ISO socket integration test harness. It validates unicast CIS and broadcast BIS behavior against an emulated controller stack (`hciemu`/`bthost`) and Linux Bluetooth socket APIs (`BTPROTO_ISO`).

## Important symbols and configuration
- QoS construction macros:
  - `QOS_IO`, `QOS_FULL`, `QOS*` families for unicast.
  - `QOS_BCAST_FULL`, `BCAST_QOS_*` families for broadcast.
- Audio profile fixtures:
  - LC3 BASE payload builders (`LC3_BASE`, `LC3_CONFIG_*`) and static BASE vectors (`base_lc3_*`, `base_lc3_ac_*`).
- Core state types:
  - `struct test_data`: mgmt/emulator handles, watch IDs, reconnect/suspend state, timestamp bookkeeping.
  - `struct iso_client_data`: per-test QoS, expected error, send/recv payloads, defer/past/reconnect/terminate knobs, timestamp options.
- Lifecycle/setup:
  - mgmt callbacks (`read_info_callback`, `index_added_callback`, `read_index_list_callback`) and `setup_powered()` path.
  - test registration macros `test_iso`, `test_iso2`, `test_iso_rej`.
- Socket and flow logic:
  - `create_iso_sock`, `connect_iso_sock`, `listen_iso_sock`.
  - QoS validators `check_io_qos`, `check_ucast_qos`, `check_bcast_qos`.
  - data plane helpers `iso_send_data`, `iso_recv_data`, `iso_tx_timestamping`.
  - deferred-accept handlers `iso_defer_accept_ucast`, `iso_defer_accept_bcast`.
- Test matrix size:
  - `main()` registers ~145 ISO test entries (unicast QoS sets, AC scenarios, defer/reconnect/suspend, broadcast+PAST, timestamping, ethtool timestamp info).

## Dependencies
- BlueZ stack headers: `bluetooth/iso.h`, `bluetooth/mgmt.h`, `bluetooth/uuid.h`.
- Emulator and monitor: `emulator/vhci.h`, `emulator/bthost.h`, `emulator/hciemu.h`, `monitor/bt.h`.
- Shared infra: `src/shared/tester.h`, `src/shared/mgmt.h`, `src/shared/util.h`, `src/shared/queue.h`.
- GLib main-loop integration via `GIOChannel` and `g_io_add_watch`.

## Integration role in repository
- Acts as protocol-level regression coverage for kernel/userspace ISO behavior.
- Bridges controller mgmt events, HCI emulation hooks, and socket-level checks in one executable.
- Serves as the authoritative matrix for expected ISO behavior (QoS negotiation, deferred setup, reconnection, broadcast BASE and SID handling, PAST, suspend side-effects).

## Risks and maintenance concerns
- Very high complexity and statefulness: many async callbacks and watch IDs increase flake risk.
- Large macro-based QoS fixtures make accidental mismatch easy (especially between unicast and broadcast paths).
- Subtle behavior toggles (`defer`, `past`, `mconn`, `terminate`, timestamping modes) can interact in non-obvious ways.
- Broadcast reconnect path relies on queue-based channel lifetime management; changes can introduce FD lifecycle regressions.

## Study notes
- Fastest read order:
  1. `main()` test registrations (understand scenario inventory).
  2. `struct iso_client_data` fixtures (what each scenario configures).
  3. `setup_connect_many` / `setup_listen_many` + `iso_connect` / `iso_accept` for control flow.
  4. `iso_send` / `iso_recv` + timestamp helpers for data-path assertions.
- For debugging failures, inspect `data->step` transitions and watch IDs first; most pass/fail conditions are step-driven.
