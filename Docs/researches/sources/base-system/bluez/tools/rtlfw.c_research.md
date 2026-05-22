# Research: `sources/base-system/bluez/tools/rtlfw.c`

## Purpose
Realtek Bluetooth firmware config analyzer that parses config blobs and prints entry offsets/payloads.

## Important Symbols / Config
- Signature constant: `CONFIG_MAGIC = 0x8723ab55`.
- `offset_to_str(offset)`: labels selected known config offsets (e.g., `BD_ADDR`, `UART_CONFIG`, `PCM_SETTING`).
- `analyze_memory(buf, len)`:
  - Validates header (`magic`, `datalen`).
  - Iterates entries as `[offset:u16][len:u8][payload...]`.
- `analyze_file(path)`: memory-maps input and calls parser.
- CLI: `--version`, `--help`, accepts one or more file inputs.

## Dependencies
- BlueZ shared util for little-endian getters.
- POSIX file and `mmap` APIs.

## Integration Role
- Developer tool for inspecting Realtek config files used during controller initialization.

## Risks / Caveats
- Limited semantic decoding; unknown offsets are raw hex dumps.
- Relies on well-formed `datalen`; malformed files may terminate parse early.

## Study Notes
- Extend `offset_to_str` when documenting new Realtek config fields.
- Keep endian parsing helpers consistent with on-device format specs.
