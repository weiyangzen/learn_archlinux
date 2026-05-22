# sources/base-system/bluez/peripheral/attach.h

- Purpose: Public interface for UART HCI attach lifecycle.
- Important symbols/config:
  - `attach_start(void)`.
  - `attach_stop(void)`.
- Dependencies:
  - No includes beyond standard compile context; implementation in `attach.c`.
- Integration role:
  - Included by `main.c` to conditionally start/stop BR/EDR controller attachment in init mode.
- Risks:
  - No parameterized API for device path/protocol/flags; callers cannot configure runtime behavior.
- Study notes:
  - Header stays minimal by design, exposing only top-level lifecycle hooks.
