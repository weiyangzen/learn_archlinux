# Research: sources/base-system/bluez/tools/cltest.c

## Purpose
Controller-to-controller connectionless L2CAP datagram test. It auto-selects two primary controllers, enables target scan, sends one packet, and prints received datagram metadata.

## Important Symbols / Config
- `find_controllers()`: enumerates HCI devices and picks source/destination addresses.
- `activate_controller()` and `enable_connections()` bring devices up and enable page scan.
- `create_receiver()` binds L2CAP datagram socket on destination PSM.
- `send_message()` transmits fixed payload `{0x42, 0x23}`.
- `receiver_callback()` prints sender address, PSM/CID, and hex payload.

## Dependencies
- HCI ioctls (`HCIGETDEVLIST`, `HCIGETDEVINFO`, `HCIDEVUP`, `HCISETSCAN`).
- BlueZ `mainloop` for async receive path.

## Integration Role
- Simple verification tool for multi-controller local test rigs.

## Risks
- Assumes at least two primary HCI controllers; fails otherwise.
- Uses fixed PSM `0x0021` and fixed payload; limited configurability.

## Study Notes
- Useful reference for minimal L2CAP datagram socket setup/bind/connect sequence.
