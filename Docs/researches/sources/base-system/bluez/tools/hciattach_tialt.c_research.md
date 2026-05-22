# Research: sources/base-system/bluez/tools/hciattach_tialt.c

## Purpose
Alternative TI initialization backend that uploads a legacy `.bin` firmware command stream and attempts UART speed switch.

## Important Symbols / Config
- `read_command_complete()`: strict command-complete validator for expected opcode.
- `texas_load_firmware()`: reads command records (H4+HCI header+payload) and writes each, waiting for completion event.
- `texasalt_init()`:
- Reads local version/manufacturer and prints TI chip details from subversion fields.
- Selects firmware filename by chip family (`brf6100`, `brf6150`, `brf6300`, `brf6350`, `wl1271`, ...).
- Uploads firmware and calls `texas_change_speed()`.
- `texas_change_speed()` currently stubbed to `return 0`.

## Dependencies
- Shared attach infrastructure and `FIRMWARE_DIR` macro.

## Integration Role
- Legacy/fallback TI path (`texasalt`) exposed by `hciattach` for older workflows.

## Risks
- Speed-change function is unimplemented, so requested baud transition may not actually occur.
- Write-length check in firmware upload compares against `sizeof(cmd)` pointer size semantics in one path, reducing robustness.
- Legacy hardcoded chip mapping may miss modern variants.

## Study Notes
- Useful historical reference for TI firmware record streaming but not feature-complete versus `hciattach_ti.c`.
