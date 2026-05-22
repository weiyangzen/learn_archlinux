# Research: sources/base-system/bluez/tools/mesh-gatt/util.h

## Purpose
Utility API declarations for formatting, hex conversion, opcode encoding/decoding, status text, publication printing, and byte swapping.

## Important Symbols / Config
- Conversion helpers: `str2hex`, `hex2str`.
- Opcode helpers: `mesh_opcode_set`, `mesh_opcode_get`.
- Debug/helper functions: `print_byte_array`, `mesh_status_str`, `print_model_pub`, `swap_u256_bytes`.

## Dependencies
- Shared by most mesh-gatt C files.

## Integration Role
Common utility layer reducing duplicate serialization/parsing logic.

## Risks
- Function contracts are low-level; callers must validate lengths and buffers.

## Study Notes
`mesh_opcode_get` behavior controls many receive paths; malformed opcodes are rejected early here.
