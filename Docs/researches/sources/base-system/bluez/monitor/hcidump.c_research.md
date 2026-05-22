# Research: sources/base-system/bluez/monitor/hcidump.c

## Purpose
Fallback capture backend using legacy raw HCI sockets when monitor channel tracing is unavailable.

## Important Symbols / Config
- `struct hcidump_data { index, fd }`.
- Device socket setup: `open_hci_dev()` with HCI filter, direction, timestamp options.
- Packet callback: `device_callback()` dispatches by packet type to `packet_hci_*` decoders.
- Dynamic device handling:
- `device_list()`, `device_info()`, `open_stack_internal()`, `stack_internal_callback()`.
- Public entry: `int hcidump_tracing(void)`.

## Dependencies
- BlueZ HCI APIs (`bluetooth/hci.h`, `hci_lib.h`) and ioctls (`HCIGETDEVLIST`, `HCIGETDEVINFO`).
- Shared `mainloop` and monitor `packet` module.

## Integration Role
- Activated from `control_tracing()` when monitor socket bind fails (`EINVAL` fallback path).
- Tracks HCI device register/unregister events and opens per-device raw sockets.

## Risks
- Legacy path may expose different semantics than monitor channel (feature parity gaps).
- Relies on kernel internal event `EVT_STACK_INTERNAL`; portability depends on stack behavior.

## Study Notes
- Uses packet direction control-message (`HCI_DATA_DIR`) to mark TX/RX for ACL/SCO decoding.
