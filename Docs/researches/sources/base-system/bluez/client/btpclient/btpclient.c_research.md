# Research: sources/base-system/bluez/client/btpclient/btpclient.c

## Purpose
Main BTP client daemon entrypoint. Connects to BlueZ over system D-Bus, mirrors adapter/device/GATT topology into local structures, and exposes BTP services over a Unix socket transport.

## Important symbols/config
- Global state:
  - `static struct l_dbus *dbus`
  - `static struct l_queue *adapters`
  - `static char *socket_path`
  - `static struct btp *btp`
  - `static struct btp_agent ag`
- Topology/search helpers exported via `btpclient.h`:
  - `find_adapter_by_*`, `find_device_by_*`, `get_adapters_list`, `get_agent`.
- `add_supported_command(...)`: builds dynamic opcode bitmaps used by service modules.
- D-Bus event handlers:
  - `proxy_added`, `proxy_removed`, `property_changed` keep local model in sync.
- Startup flow:
  - `main` -> create DBus client -> wait ready -> `client_ready` -> `btp_new(socket_path)` -> `core_register_service` -> emit `BTP_EV_CORE_READY`.

## Dependencies
- ELL main loop and D-Bus client/proxy APIs.
- BlueZ protocol helpers (`bluetooth.h`, `uuid.h`, `src/shared/btp.h`).
- Service modules: `core`, `gap`, `gatt`, `bap`.

## Integration role
This is the hub layer: all service modules consume its device/adapter caches and helper lookups. It also owns process lifetime and teardown behavior when D-Bus/BTP disconnects.

## Risks
- `proxy_removed` uses `l_queue_remove(device->services, proxy)` for attribute lists storing `struct gatt_attribute*`; pointer-type mismatch suggests removal bugs/leaks.
- Multiple places assume property getters succeed and return non-null paths/strings; partial object states may lead to stale mappings.
- Adapter index assignment uses queue length at add-time; hotplug reorder scenarios may create non-stable indexes.

## Study notes
`btpclient.c` is primarily a synchronization/cache layer plus process orchestration. Protocol-specific behavior is delegated to `core/gap/gatt/bap` modules.
