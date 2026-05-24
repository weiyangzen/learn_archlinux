# Research: sources/virtualization-containers/qemu/net/can/can_socketcan.c

Source group: `group-036525-533a99f950eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/net/can/can_core.c`

- **Purpose**
  - Provides core CAN bus emulation primitives shared by CAN backends: DLC/length conversion, bus/client registration, frame fanout, and filter matching.
- **Important symbols/config**
  - `can_dlc2len()` / `can_len2dlc()`: CAN FD-aware mapping (0..64 bytes via DLC 0..15).
  - `CanBusState`: QOM object containing `QTAILQ` of `CanBusClientState`.
  - `can_bus_insert_client()` / `can_bus_remove_client()`: attach/detach clients.
  - `can_bus_client_send()`: broadcasts frames to other clients (`no loopback` currently).
  - `can_bus_filter_match()`: handles error-frame matching + inverted filter logic.
  - `can_bus_client_set_filters()`: stub (currently no-op).
  - QOM registration: `TYPE_CAN_BUS`, `TYPE_USER_CREATABLE`, non-deletable via `can_be_deleted=false`.
- **Dependencies**
  - QEMU object model (`Object`, `TypeInfo`, `UserCreatable`), queue macros (`QTAILQ`), CAN structs/macros from `net/can_emu.h`.
- **Integration role**
  - Central in-process CAN switch: host bridges and virtual CAN devices plug in as clients and exchange frames through this API.
- **Risks**
  - No loopback support may diverge from some real CAN setups.
  - `can_bus_client_set_filters()` being a no-op suggests filtering must be backend-specific or is incomplete.
  - Return semantics in `can_bus_client_send()` are coarse (`-1/0/1`), not per-peer/per-frame.
- **Study notes**
  - Trace how specific device/backends populate `CanBusClientInfo` callbacks to understand receive path behavior and filtering ownership.

## `sources/virtualization-containers/qemu/net/can/can_host.c`

- **Purpose**
  - Defines abstract host-bridge base class for CAN (`TYPE_CAN_HOST`) and lifecycle glue between backend-specific connect/disconnect and CAN bus client registration.
- **Important symbols/config**
  - `can_host_connect()`: validates `canbus` link, calls subclass `connect`, then inserts bus client.
  - `can_host_disconnect()`: removes client first, then subclass `disconnect`.
  - `can_host_complete()`: `UserCreatable.complete` hook triggers connect at object creation completion.
  - `can_host_unparent()`: ensures disconnect on object teardown.
  - Property link: `"canbus"` strong link to `TYPE_CAN_BUS`.
- **Dependencies**
  - QOM + `UserCreatable`, QAPI `Error`, generic CAN APIs from `net/can_emu.h`/`net/can_host.h`.
- **Integration role**
  - Lifecycle contract layer: concrete backends (e.g., SocketCAN) only implement transport specifics via `CanHostClass.connect/disconnect`.
- **Risks**
  - Connection order assumes subclass `connect` fully initializes `bus_client.info` before insertion.
  - Error handling is clean, but any subclass resource leak during failed `connect` must be handled in subclass.
- **Study notes**
  - Useful anchor for understanding creation flow from QEMU command-line object instantiation to active CAN bus participant.

## `sources/virtualization-containers/qemu/net/can/can_socketcan.c`

- **Purpose**
  - Linux-specific concrete CAN host backend (`can-host-socketcan`) that bridges QEMU CAN bus to host SocketCAN interface.
- **Important symbols/config**
  - Type: `TYPE_CAN_HOST_SOCKETCAN`, struct `CanHostSocketCAN`.
  - Compile-time ABI checks (`QEMU_BUILD_BUG_ON`) ensure QEMU CAN flags/layout align with Linux CAN.
  - `can_host_socketcan_connect()`:
    - Opens `PF_CAN/SOCK_RAW/CAN_RAW`.
    - Resolves interface by `"if"` property (`SIOCGIFINDEX`), checks MTU (`SIOCGIFMTU`).
    - Enables CAN FD mode when possible (`CAN_RAW_FD_FRAMES`) and sets `bus_client.fd_mode`.
    - Installs error and data filters, binds socket, installs fd read handler.
  - `can_host_socketcan_read()`: reads host frame, sets FD flag logic, forwards via `can_bus_client_send()`.
  - `can_host_socketcan_receive()`: writes guest-side frame to host socket (`CAN_MTU`/`CANFD_MTU`).
  - Property `"if"` getter/setter with length guard and “not connected” guard.
- **Dependencies**
  - Linux headers (`linux/can.h`, `linux/can/raw.h`, `net/if.h`, `ioctl`), QEMU main loop fd handlers, logging/error-reporting, host base class.
- **Integration role**
  - Primary real-host integration path on Linux: converts asynchronous host socket traffic into bus frames and vice versa.
- **Risks**
  - `read()` result handling is minimal: short positive reads are not explicitly validated before forwarding.
  - `receive()` ignores `frames_cnt` and sends only first frame.
  - Uses `strcpy(ifr.ifr_name, c->ifname)`; setter bounds-check mitigates normal path, but safety relies on property discipline.
  - Filter setup return values are mostly unchecked (`setsockopt` for filters/error mask).
- **Study notes**
  - Compare with other QEMU network backends for expected nonblocking/partial I/O handling patterns.
  - Verify how `qemu_can_frame` size maps to `CAN_MTU`/`CANFD_MTU` in current tree to assess read/write robustness.

## `sources/virtualization-containers/qemu/net/can/meson.build`

- **Purpose**
  - Build wiring for CAN networking sources.
- **Important symbols/config**
  - `can_ss` source set includes `can_core.c`, `can_host.c`.
  - Conditionally includes `can_socketcan.c` only when `host_os == 'linux'`.
  - Added to system build only when `CONFIG_CAN_BUS` is enabled.
- **Dependencies**
  - Meson source set/system set infrastructure and config option `CONFIG_CAN_BUS`.
- **Integration role**
  - Ensures platform-appropriate backend inclusion while keeping CAN core portable.
- **Risks**
  - Non-Linux hosts compile core CAN pieces but lack SocketCAN backend; requires alternate backends for functional host bridging.
- **Study notes**
  - Check where `CONFIG_CAN_BUS` is selected (Kconfig/meson options) to understand feature availability in builds.

