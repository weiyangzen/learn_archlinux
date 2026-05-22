# Research: sources/base-system/bluez/tools/hciattach_qualcomm.c

## Purpose
Qualcomm UART backend that probes controller identity, derives firmware filename from vendor response bytes, streams firmware commands, and resets the controller.

## Important Symbols / Config
- `read_command_complete()` validates vendor/event sequence after each firmware command write.
- `qualcomm_load_firmware()`: reads H4+HCI command records from firmware `.bin`, optionally patches BDADDR payload command, sends via `writev`.
- `qualcomm_init()`:
- Reads local version and validates manufacturer (`0x1d` warning if not).
- Sends vendor `0xFC00` query for SoC data.
- Builds firmware name as `<FIRMWARE_DIR>/<id>_<id>.bin` from event bytes.
- Calls firmware upload then issues HCI reset.

## Dependencies
- Shared attach helpers (`read_hci_event`) and BlueZ HCI structures.
- `FIRMWARE_DIR` from `hciattach.h` macro context.

## Integration Role
- Vendor bring-up implementation selected by `hciattach` `qualcomm` type.

## Risks
- Firmware filename derivation uses fixed event byte offsets; format drift breaks lookup.
- Command/event parsing uses ad-hoc assumptions and double-event reads around vendor query.
- Limited validation around firmware upload completion status.

## Study Notes
- Includes explicit manufacturer/LMP telemetry prints useful during manual troubleshooting.
