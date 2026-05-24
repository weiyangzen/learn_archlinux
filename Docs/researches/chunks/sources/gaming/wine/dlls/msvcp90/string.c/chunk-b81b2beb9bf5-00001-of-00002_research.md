## CHUNK Notes: `sources/gaming/wine/dlls/msvcp90/string.c` (bytes 0–262144)

### Purpose
Implements a large part of Wine’s `msvcp90` string runtime ABI: `char_traits` helpers, `basic_string` core logic (`char`, `wchar_t`, `unsigned short` variants), `_Yarn` helpers, exception/validation shims, and iterator-era compatibility wrappers across MSVC versions.

### Important symbols and configuration
- `STRING_ALLOCATOR(this)` macro varies by `_MSVCP_VER` (layout/ABI differences across runtime versions).
- `size_t_noverify`: wrapper used by “no-verify” indexer overloads.
- Small-string optimization pattern:
  - `basic_string_*_ptr()` / `*_const_ptr()` choose inline buffer vs heap by `res < BUF_SIZE_*`.
  - `*_tidy()`, `*_grow()`, `*_eos()` maintain storage, capacity (`res`), size, null terminator.
- Exception shims:
  - `MSVCP__String_base_Xlen`, `MSVCP__String_base_Xran`, `MSVCP__String_base_Xinvarg`.
- Major operation families (for char/wchar/ushort):
  - assign/append/erase/replace/insert/resize/clear
  - compare and relational operators
  - find/rfind/find_first_of/find_last_not_of, etc.
- Iterator ABI split:
  - `_MSVCP_VER < 80`: old iterator structs.
  - `_MSVCP_VER >= 80`: new iterator structs with container pointer checks and `_invalid_parameter` paths.

### Dependencies
- Internal runtime header: `msvcp90.h` (types/macros/allocator APIs/wrappers).
- CRT/memory/string helpers: `memcmp`, `strlen`, `wcslen`, `memcpy_s`, `memmove_s`, etc.
- Wine infra: `TRACE`, `ERR`, debug string helpers.
- Allocator hooks: `MSVCP_allocator_*_allocate/deallocate/max_size`.
- Exception/validation hooks: `_Xlength_error`, `_Xout_of_range`, `_Xinvalid_argument`, `_invalid_parameter`, `operator_new/delete`.

### Integration role
This file is a central ABI surface for Windows C++ runtime string behavior in Wine. It maps many mangled MSVC exports to C implementations and wrappers (`DEFINE_THISCALL_WRAPPER`) so Windows binaries (games/installers/tools) can link and behave as expected against `msvcp90`.

### Risks / correctness concerns seen in this chunk
- `*_assignn()` paths call `*_grow()` but do not check failure before writing, which can become unsafe after OOM cleanup.
- Reverse-search loops use pointer decrement patterns (`for(p=...; p>=beg; p--)`) that can be UB-prone at boundary decrement in strict C terms.
- `MSVCP_char_traits_wchar_compare` uses `memcmp` on `wchar_t` bytes; ordering semantics can be endian-sensitive.
- `_Yarn_*_op_assign_cstr` only guards exact pointer equality; aliasing via interior pointers could lead to use-after-free style reads after tidy.
- Some allocator-taking overloads ignore allocator argument (likely ABI stubs), worth validating against expected MSVC behavior.
- Chunk ends mid-file (in `rbegin`-related section), so later logic/exports are not yet covered.

### Study notes
- Best mental model: treat `char` and `wchar/ushort` implementations as mirrored templates with ABI-specific wrappers.
- Focus first on shared primitives (`*_grow`, `*_tidy`, `*_replace_cstr_len`, iterator `_Pdif`) because most high-level methods delegate to them.
- Version-gated iterator code is critical for compatibility debugging between older/newer MSVC-targeted binaries.
