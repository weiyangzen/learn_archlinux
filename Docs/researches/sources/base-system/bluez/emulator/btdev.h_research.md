# Research: sources/base-system/bluez/emulator/btdev.h

## Purpose
Public interface for BlueZ emulator virtual controller objects (`struct btdev`). It defines controller types, callback contracts, command response helpers, and control/inspection APIs used by emulator frontends.

## Important Symbols and API Surface
- Controller lifecycle:
  - `btdev_create(enum btdev_type type, uint16_t id)`
  - `btdev_destroy(struct btdev *btdev)`
- Command-response abstraction:
  - `btdev_callback` opaque type
  - `btdev_command_response(...)`
  - helper macros: `btdev_command_default`, `btdev_command_status`, `btdev_command_complete`
- Host integration callbacks:
  - `btdev_command_func` (intercept/override command handling)
  - `btdev_send_func` (emit outgoing H4/iovec packets)
  - `btdev_hook_func` with `enum btdev_hook_type` pre/post command/event hooks
- Runtime configuration/introspection:
  - `btdev_set_debug`, `btdev_set_bdaddr`, `btdev_get_bdaddr`
  - `btdev_get_features`, `btdev_get_commands`, `btdev_get_mtu`
  - `btdev_set_le_states`, `btdev_set_al_len`, `btdev_set_rl_len`
- Data path entrypoint:
  - `btdev_receive_h4(struct btdev *, const void *data, uint16_t len)`
- Vendor extension plumbing:
  - `btdev_set_msft_opcode`, `btdev_set_aosp_capable`, `btdev_set_emu_opcode`

## Dependencies
- Standard C types (`stdint.h`, `stdbool.h`) and `struct iovec` usage from the implementation side.
- Tight coupling to Bluetooth HCI opcode/event model exposed in `btdev.c`.

## Integration Role
- Serves as the contract between emulator transport layers (e.g., HCI emu frontends) and controller behavior implementation.
- Enables plugging custom command handlers while preserving default emulator behavior through callback response modes.
- Exposes test hooks critical for targeted protocol testing and fault injection.

## Risks and Notes
- Header intentionally exposes mutable pointers (`btdev_get_features`, `btdev_get_commands`), allowing callers to alter internal advertised capabilities.
- Opaque callback type plus macros simplify usage but hide lifetime expectations; misuse can produce hard-to-trace behavior.
- Hook table size and semantics are defined in implementation, not reflected in interface constraints.

## Study Notes
- `enum btdev_type` spans BR/EDR-only, LE-only, combined, and versioned combined targets (`50/52/60`), indicating emulator behavior is profile/version-aware.
- API is designed for test harness flexibility rather than strict immutability guarantees.
