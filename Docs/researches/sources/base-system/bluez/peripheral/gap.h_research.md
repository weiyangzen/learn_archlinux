# sources/base-system/bluez/peripheral/gap.h

- Purpose: Public control surface for GAP/management orchestration module.
- Important symbols/config:
  - `gap_set_static_address(uint8_t addr[6])`.
  - `gap_start(void)` and `gap_stop(void)`.
- Dependencies:
  - Includes `<stdint.h>` for fixed-size address parameter.
- Integration role:
  - Consumed by `main.c`; static address is injected before startup, and lifecycle follows process mainloop.
- Risks:
  - API exposes only coarse lifecycle controls, no explicit status/error propagation to caller.
- Study notes:
  - Header intentionally separates controller-management concerns from GATT/socket implementation.
