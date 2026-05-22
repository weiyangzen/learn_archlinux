# Research: sources/base-system/bluez/tools/mesh/util.c

## Purpose
Utility helpers for mesh CLI/model code: prompt formatting, opcode encode/decode, status text mapping, byte-swap helper, and SIG model name lookup.

## Important Symbols
- `set_menu_prompt(name, id)` for contextual shell prompt.
- `mesh_opcode_set` / `mesh_opcode_get` for variable-length mesh opcode packing/parsing.
- `mesh_status_str(status)` textual decode of mesh status values.
- `swap_u256_bytes` end-to-end 32-byte reflection.
- `sig_model_string(sig_model_id)` maps many SIG model IDs to friendly names.

## Dependencies
- `src/shared/shell.h`, `src/shared/util.h`.
- Mesh constants from `mesh/mesh-defs.h` and `mesh/prv-beacon.h`.

## Integration Role
Shared low-level support used heavily by `cfgcli.c` and display/debug paths in other mesh tool modules.

## Risks
- Model-name map is static and finite; newer SIG models resolve to `"Unknown"` until updated.
- `swap_u256_bytes` uses XOR-swap pattern, which is less readable than temp-buffer swap.

## Study Notes
- Opcode helpers encode spec rules for 1/2/3-octet opcodes and reject RFU `0x7f`.
