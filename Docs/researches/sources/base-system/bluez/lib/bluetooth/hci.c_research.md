# Research: sources/base-system/bluez/lib/bluetooth/hci.c

## Purpose
Implements BlueZ userspace HCI helper library logic: string/bitfield translation utilities, controller discovery/routing, raw HCI socket request transport, and many high-level wrappers around specific HCI commands/events (classic and LE).

## Important Symbols / Config
- Internal mapping type: `hci_map` and converters:
  - `hci_bit2str`, `hci_str2bit`, `hci_uint2str`, `hci_str2uint`.
- String conversion APIs:
  - bus/type/flags/modes/packet types (`hci_bustostr`, `hci_dflagstostr`, `hci_lmtostr`, etc.).
  - command bitmap rendering (`hci_commandstostr`) and version/LMP feature renderers (`hci_vertostr`, `lmp_featurestostr`).
- Device discovery/routing:
  - `hci_for_each_dev`, `hci_get_route`, `hci_devid`, `hci_devinfo`, `hci_devba`.
- Inquiry and socket lifecycle:
  - `hci_inquiry`, `hci_open_dev`, `hci_close_dev`.
- Transport core:
  - `hci_send_cmd` builds command packet and writes with `writev`.
  - `hci_send_req` installs temporary HCI filter, sends command, polls/reads events, matches opcode/event/subevent, copies response, restores original filter.
- Command wrappers (representative groups):
  - Link: `hci_create_connection`, `hci_disconnect`, auth/encrypt/link-key/role/park.
  - Local/remote info: local name/version/features/class/voice/IAC and remote name/version/features/clock.
  - Policy/status: link policy, supervision timeout, AFH mode/map, RSSI/link quality, clock.
  - LE controls: scan params/enable, advertising enable, create/update connection, white list, resolving list, address resolution, read remote LE features.

## Dependencies
- Internal headers: `bluetooth.h`, `hci.h`, `hci_lib.h`.
- POSIX/system APIs: `socket`, `bind`, `ioctl`, `getsockopt`/`setsockopt`, `poll`, `read`, `writev`, and standard libc utilities.
- Requires kernel Bluetooth HCI socket/ioctl support.

## Integration Role
- Main implementation behind BlueZ HCI convenience API consumed by tools/daemons.
- Encapsulates complex event matching and request-response sequencing over raw HCI sockets.
- Provides consistent error model (`-1` + `errno`, often normalized to `EIO` on controller status failures).

## Risks
- Timeout handling in `hci_send_req` decrements `to` by fixed `10` per loop after each poll call; behavior may be surprising relative to requested milliseconds.
- Extensive reliance on packed protocol structs and exact event sizes; mismatches can break parsing.
- Many wrappers map any non-zero controller status to `EIO`, potentially hiding granular failure reasons unless caller inspects raw events elsewhere.
- Some string helpers allocate dynamic memory and require caller cleanup; leaks are possible in misuse sites.

## Study Notes
- `hci_send_req` is the critical function to understand first; most other APIs are thin CP/RP wrappers around it.
- Legacy compatibility consideration is visible (e.g., deprecated `MASTER` token handling in `hci_strtolm`).
