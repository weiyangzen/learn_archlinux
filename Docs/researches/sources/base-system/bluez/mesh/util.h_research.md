## Purpose
`util.h` declares mesh utility helpers shared across modules.

## Important Symbols And Config
- Time/encoding/log helpers:
  - `get_timestamp_secs`, `str2hex`, `hex2str`, `print_packet`.
- Filesystem/debug helpers:
  - `create_dir`, `del_path`, `enable_debug`.
- Basename abstraction:
  - `mesh_basename(...)` fallback declaration when needed.

## Dependencies
- Standard scalar types (`uint8_t`, `uint16_t`, `size_t`).
- Used broadly by mesh node, provisioning, and storage-related modules.

## Integration Role
- Provides a stable utility API surface for non-domain-specific helper logic.

## Risks And Edge Cases
- Function names are generic; avoiding collisions and preserving semantics is important.
- Callers should not infer strong error semantics from all helpers (e.g., directory operations).

## Study Notes
- `print_packet` behavior depends on `enable_debug`; useful for tracing provisioning/remote provisioning paths.

