# sources/base-system/bluez/peripheral/gatt.h

- Purpose: Public interface for GATT server identity injection and lifecycle.
- Important symbols/config:
  - `gatt_set_static_address(uint8_t addr[6])`.
  - `gatt_set_device_name(uint8_t name[20], uint8_t len)`.
  - `gatt_server_start(void)`, `gatt_server_stop(void)`.
- Dependencies:
  - Includes `<stdint.h>`.
- Integration role:
  - Called by `gap.c` once controller properties are ready, then kept active until `gap_stop()`.
- Risks:
  - Function signature implies fixed 20-byte name transport; caller length discipline is required but not enforced.
- Study notes:
  - Header mirrors implementation’s strict embedded-style API with static buffers and no dynamic config object.
