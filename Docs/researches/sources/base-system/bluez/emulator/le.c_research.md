# Research: sources/base-system/bluez/emulator/le.c

## Purpose
Implements an LE-only controller emulator: VHCI command endpoint + synthetic over-the-air behavior via `bt_phy` broadcast abstraction.

## Important Symbols / Config
- `struct bt_le`: full LE controller state, capabilities, filter lists, privacy list, scan cache, timers.
- Defaults setup: `reset_defaults` seeds command bitmap, features, event masks, and LE limits.
- Controller command handlers: extensive `cmd_le_*` and core HCI handlers with parameter validation.
- Advertising/scanning scheduler: `start_adv`/`stop_adv`, `start_scan`/`stop_scan`, timeout callbacks.
- PHY receive path: `phy_recv_callback` emits LE advertising reports, supports duplicate filtering and accept-list policy.
- Command dispatch table: `cmd_table` binds opcodes to parser functions and expected payload sizes.

## Dependencies
- BlueZ shared `crypto`, `ecc`, `mainloop`, `util` plus `phy.h` transport abstraction.
- Linux `/dev/vhci` for command channel.

## Integration Role
- Standalone LE controller used by `btvirt -U` path and LE-centric test scenarios.
- Bridges control-plane (HCI) and emulated radio-plane (BT_PHY_PKT_ADV).

## Risks
- Feature coverage is selective (many advanced commands/events commented out in defaults).
- Connection data-path behavior is mostly control-plane emulation; not a full link-layer implementation.
- Validation logic is strict and can reject fuzzed or non-standard sequences quickly.

## Study Notes
- Best read flow: `bt_le_new` -> `vhci_read_callback` -> `process_command` -> specific `cmd_le_*` handlers.
- Privacy/address resolution logic is concentrated in `resolve_peer_addr` and resolving-list handlers.
