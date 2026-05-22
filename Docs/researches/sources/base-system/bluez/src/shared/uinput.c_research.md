# uinput.c Research

## Purpose
Implements lightweight Linux uinput wrapper for synthesizing key events from Bluetooth-originated controls.

## Important Symbols and Config
- `struct bt_uinput` stores input id metadata, synthesized device name, adapter address, device fd, debug callback.
- `bt_uinput_create()` probes `/dev/uinput`, `/dev/input/uinput`, `/dev/misc/uinput`; sets key capabilities from provided key map.
- `bt_uinput_send_key()` emits `EV_KEY` and `EV_SYN/SYN_REPORT` events.
- `bt_uinput_new()` composes device name with optional suffix and sets bus/vendor/product/version defaults.

## Dependencies
- Linux uinput API (`<linux/uinput.h>`), BlueZ util debug helpers, Bluetooth address helpers.

## Integration Role
Used for virtual keyboard/media-button style integration where Bluetooth inputs should appear as native Linux input events.

## Risks and Edge Cases
- No retry/backpressure handling for `write()` of input events.
- `ioctl` return values for capability setup are not validated individually.

## Study Notes
- Name suffix insertion logic trims safely to `UINPUT_MAX_NAME_SIZE`.
