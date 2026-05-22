## Purpose
`util.c` provides common utility helpers for mesh daemon modules: packet debug logging, timestamping, hex conversion, directory creation/deletion, and optional basename compatibility.

## Important Symbols And Config
- Debug control:
  - `static bool debug_enabled`
  - `enable_debug()` and `print_packet(...)`.
- Data helpers:
  - `str2hex`, `hex2str`, `get_timestamp_secs`.
- Filesystem helpers:
  - `create_dir(...)` recursive-ish path creation logic.
  - `del_path(...)` recursive delete via `nftw` + `del_fobject`.
- Compatibility:
  - `mesh_basename` fallback when `basename` declaration unavailable.

## Dependencies
- Standard POSIX filesystem/time APIs (`mkdir`, `nftw`, `clock_gettime`, etc.).
- ELL logging and util helpers (`l_debug`, `l_util_hexstring`, allocation helpers).

## Integration Role
- Shared foundational helper module consumed by many mesh components.
- Centralizes logging format for packet traces and utility conversion routines used in config/storage paths.

## Risks And Edge Cases
- `create_dir` error handling logs failures but returns success code (`0`) regardless; callers may assume success.
- `del_path` can remove entire directory trees; misuse can be destructive.
- `str2hex` requires exact length discipline from caller.

## Study Notes
- Packet logging only emits when `enable_debug()` was called.
- `del_path` is used by RPL cleanup; review carefully before modifying recursion semantics.

