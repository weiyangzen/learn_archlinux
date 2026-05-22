# Research: sources/base-system/bluez/emulator/bthost.h

## Purpose
Public API for the emulator host abstraction (`bthost`) used by test harnesses and emulator glue code.

## Important Symbols / Config
- Lifecycle: `bthost_create`, `bthost_destroy`, `bthost_start`.
- Transport binding: `bthost_set_send_handler`, `bthost_receive_h4`.
- Connection callbacks: connect/SCO/ISO callback registration and accept hook.
- Data paths: CID/SCO/ISO send APIs plus hook registration.
- L2CAP server/client helpers: request API and server registration (`*_add_l2cap_server*`).
- LE/ISO control helpers: adv/scan, PA/PAST, BIG, CIG/CIS functions.
- Security knobs: IO capability, auth req, SC support, pin handling, user confirm policy.
- Embedded SMP interface declarations (`smp_*`) for implementation sharing.

## Dependencies
- `bluetooth/bluetooth.h`, `sys/uio.h`, stdint/bool types.
- Uses `struct bt_iso_qos` from Bluetooth headers for ISO setup.

## Integration Role
Defines the contract consumed by `hciemu.c`, tests, and companion modules (`smp.c`).

## Risks
- Large API surface; behavior assumptions are spread across many files.
- SMP functions are declared here but implemented externally, increasing coupling.

## Study Notes
- Treat as capability map for `bthost.c`.
- Callback typedefs document expected async interaction style.
