# Research: sources/base-system/bluez/tools/mesh-gatt/util.c

## Purpose
Implements shared helpers for shell prompt updates, byte printing, hex conversion, opcode encode/decode, status strings, publication formatting, and 256-bit byte-order swapping.

## Important Symbols / Config
- Conversion helpers: `str2hex`, `hex2str`.
- Opcode helpers: `mesh_opcode_set`, `mesh_opcode_get`.
- Status mapper: `mesh_status_str` for config model statuses.
- `swap_u256_bytes` used by provisioning key exchange byte-order conversion.

## Dependencies
- GLib and BlueZ shell/util helpers; mesh status constants from `mesh-net.h`.

## Integration Role
Provides low-level formatting/parsing used throughout provisioning, config, and model handlers.

## Risks
- `print_byte_array` line reset logic assumes prefix presence in some branches.
- Conversion APIs rely on caller-provided lengths and do not allocate output buffers.

## Study Notes
Small but foundational; many higher-layer parse bugs manifest first through these helpers.
