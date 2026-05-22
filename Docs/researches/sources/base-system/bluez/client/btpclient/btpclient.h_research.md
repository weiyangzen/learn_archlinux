# Research: sources/base-system/bluez/client/btpclient/btpclient.h

## Purpose
Shared internal header defining core in-memory model structs (`adapter`, `device`, `agent`, `gatt_attribute`) and cross-module helper APIs.

## Important symbols/config
- Structs:
  - `struct btp_adapter`: BlueZ adapter proxy + settings bits + device list.
  - `struct btp_device`: BlueZ device proxy + address metadata + GATT attribute queues.
  - `struct btp_agent`: pairing agent registration state and pending request message.
  - `struct gatt_attribute`: generic GATT proxy wrapper with handle + UUID.
- Lookup helpers:
  - `find_adapter_by_proxy/index/path/device`, `find_device_by_address/path/proxy`.
- Control helpers:
  - `request_default_agent(...)`
  - `add_supported_command(...)`

## Dependencies
- Types from ELL (`l_dbus_proxy`, `l_queue`) and BlueZ (`bdaddr_t`, `bt_uuid_t`).
- Consumed by all service modules (`core.c`, `gap.c`, `gatt.c`, `bap.c`) and main (`btpclient.c`).

## Integration role
Defines the shared contract across modules; enables service code to operate on a common cache rather than querying D-Bus object graph directly each time.

## Risks
- Shared mutable structs are updated from callback-heavy code; race assumptions depend on single-threaded mainloop discipline.
- API does not expose const-correctness; accidental mutation from service modules is possible.

## Study notes
This header is the architectural seam: understanding these structs explains most cross-file behavior in this component.
