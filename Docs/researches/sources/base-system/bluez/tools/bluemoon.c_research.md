# Research: sources/base-system/bluez/tools/bluemoon.c

## Purpose
`bluemoon` is an Intel controller configuration/firmware utility supporting version queries, manufacturer mode operations, BD data/address tasks, firmware loading, and offline firmware image analysis.

## Important Symbols and Config
- Intel vendor opcodes: `CMD_READ_VERSION`, `CMD_MANUFACTURER_MODE`, `CMD_MEMORY_WRITE`, etc.
- Firmware paths: default `/lib/firmware/intel/...bseq` synthesis from version tuple.
- Analysis entrypoints: `analyze_firmware()`, `analyze_firmware_bseq()`, `analyze_ddc()`.
- Runtime flags: `--bdaddr`, `--bddata`, `--firmware`, `--check`, `--traces`, `--exception`, `--coldboot`, `--reset`.

## Dependencies
- BlueZ shared HCI/mainloop helpers.
- Local firmware filesystem access.

## Integration Role
- Key vendor-specific tool for Intel Bluetooth bring-up, patch activation, and artifact validation.

## Risks
- Manufacturer mode and firmware writes are high impact.
- Firmware parser assumes expected container layouts (`.bseq`, `.sfi`, `.ddc`).
- Some option paths are intentionally restricted or unsupported on newer variants.

## Study Notes
- Firmware load sends sequential HCI commands and consumes expected command-complete events.
- Supports both live controller operations and offline metadata verification.
- Uses explicit shutdown choreography: leave manufacturer mode, optional reset, quit.
