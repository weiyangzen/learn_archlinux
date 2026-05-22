# gatt.c research

## Purpose
Large bt-shell GATT module handling both remote attribute operations (read/write/notify/acquire) and local GATT database emulation/registration (services, characteristics, descriptors, includes, profile/app registration, clone-from-remote).

## Important symbols and config
- Interfaces/constants:
  - Device/Profile/Service/Characteristic/Descriptor interfaces.
  - `APP_PATH` root for locally exported objects.
  - `MAX_ATTR_VAL_LEN` (`512`).
- Core data models:
  - `service`, `chrc`, `desc` with local value buffers and metadata.
- Global lists/state:
  - Remote: `services`, `characteristics`, `descriptors`, `managers`.
  - Local: `local_services`.
  - App UUID profile list: `uuids`.
  - Prompt state: `pending_message`.
  - Acquired FD channels: `write_io`, `notify_io`.
- Major feature groups:
  - Discovery/listing/selectors: `gatt_list_attributes`, `gatt_select_attribute`, generators.
  - Remote ops: `gatt_read_attribute`, `gatt_write_attribute`, `gatt_notify_attribute`.
  - Acquired-IO ops: `gatt_acquire_write/notify`, release APIs, socket read/hup handling.
  - Local app/profile registration: `gatt_register_app`, `gatt_unregister_app`.
  - Local DB creation: register/unregister service/chrc/desc/include.
  - Local DB method/property implementations (`ReadValue`, `WriteValue`, `Acquire*`, `Start/StopNotify`).
  - Clone path from remote DB into local exported mirror (`gatt_clone_attribute`).

## Dependencies
- `gdbus/gdbus.h`, `src/shared/shell.h`, `src/shared/io.h`, `src/shared/util.h`, `src/shared/queue.h`.
- POSIX sockets and file-descriptor APIs (`socketpair`, `recvmsg`, `sendmsg`).
- GLib list/string utilities.

## Integration role
This is the central GATT interaction engine of bt-shell, bridging CLI commands to:
1. Remote BlueZ GATT proxies (client operations), and
2. Locally exported GATT DBus objects (server/profile emulation).

## Risks and caveats
- Global `pending_message` allows only one outstanding auth prompt flow at a time.
- `gatt_write_attribute` allocates parsed byte array but does not free in all paths (leak risk).
- `service_get_includes` DBus array construction appears malformed (container opened per element, closed once).
- Include registration logic is non-obvious (`gatt_register_include`) and may reverse service/include relationship semantics.
- Mixed synchronous/asynchronous state changes require careful prompt and message lifetime discipline.

## Study notes
- Supports trusted-device bypass vs prompt-based authorization for local chrc read/write with `authorize` flag.
- Acquired write/notify sockets are handled via `io` callbacks and mirror `WriteAcquired`/`NotifyAcquired` properties.
- Clone feature can copy one service or all services under a device, skipping GAP/GATT standard services (0x1800/0x1801).
- This file is the best reference for comprehensive BlueZ GATT DBus handling patterns in client tools.
