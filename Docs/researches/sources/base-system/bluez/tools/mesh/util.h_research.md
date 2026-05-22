# Research: sources/base-system/bluez/tools/mesh/util.h

## Purpose
Public declarations for shared mesh CLI utilities used across the tool modules.

## Important Symbols
- Prompt helper: `set_menu_prompt`.
- Byte/debug helper: `print_byte_array` declaration.
- Opcode helpers: `mesh_opcode_set`, `mesh_opcode_get`.
- Status/model text helpers: `mesh_status_str`, `sig_model_string`.
- `swap_u256_bytes` helper.

## Dependencies
- Includes `<stdbool.h>` and forward-declares `struct mesh_publication`.

## Integration Role
Small cross-module utility interface consumed by config client and remote state display code.

## Risks
- Declares `print_byte_array` not implemented in this file set; definition must come from other compilation units.

## Study Notes
- This header captures the common protocol/UI helper layer for mesh tool code.
