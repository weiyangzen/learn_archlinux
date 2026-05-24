# Research: sources/gaming/wine/dlls/dbghelp/type.c

Source group: `group-018717-09589760e7ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/dbghelp/type.c`

### Purpose
Implements Wine `dbghelp` type/symbol metadata handling: creation of internal type nodes (`symt_*`), querying type info (`symt_get_info*`), and public APIs (`SymEnumTypes*`, `SymEnumTypesByName*`, `SymGetTypeInfo`, `SymGetTypeFromName`) that emulate Windows DbgHelp behavior.

### Important symbols/configuration
- `symt_get_name`, `symt_get_nameW`, `symt_get_address`: core helpers for name/address extraction by `SymTag`.
- Constructors/builders: `symt_new_udt`, `symt_add_udt_element`, `symt_new_enum`, `symt_add_enum_element`, `symt_new_array`, `symt_new_function_signature`, `symt_add_function_signature_parameter`, `symt_new_pointer`, `symt_new_typedef`.
- Type lookup/cache: `symt_find_type_by_name`, `symt_get_basic` (fixed-size static cache of 32 basic types).
- Query dispatcher: `symt_get_info` handles many `IMAGEHLP_SYMBOL_TYPE_INFO` requests (`TI_GET_*`, `TI_FINDCHILDREN`, etc.).
- Backend abstraction points: `module_format_vtable_iterator_next`, `enumerate_types`, `find_type`, `loc_compute`, `request_symref_t`.
- Debug channels: `dbghelp` and `dbghelp_symt` traces/FIXMEs/WARNs indicate partial implementation areas.

### Dependencies
- Windows APIs/types: `MultiByteToWideChar`, `WideCharToMultiByte`, `HeapAlloc/HeapFree`, `GetProcessHeap`, `SetLastError`, `VARIANT`, `SYMBOL_INFO`.
- Wine internals (`dbghelp_private.h`): module/symbol structures, hash table/vector/pool allocators, symref/index conversion, module iteration/debug loading.
- Relies on tag-specific struct layouts (`symt_data`, `symt_function`, `symt_udt`, etc.) and `SymTag*`/`DataIs*` enums.

### Integration role
- Sits between raw debug format providers (PDB/DWARF/etc. via modfmt vtables) and DbgHelp-facing APIs.
- Supports hybrid resolution: direct in-memory `symt` graph plus delegated backend queries via `ops_symref_modfmt`.
- Provides module-scoped and cross-module type enumeration with optional wildcard filtering (`SymMatchStringA/W`), including `module!type` syntax.

### Risks and limitations
- Multiple explicit `FIXME` paths: unsupported tags/requests, placeholder `SYMBOL_INFO` fields (`Flags/Value/Address/Register/Scope`), incomplete C++ semantics (virtual/base-related TI queries return `FALSE`).
- Potential leaks on vector insertion failure (`symt_add_enum_element`, `symt_add_function_signature_parameter` comments acknowledge leak).
- `symt_get_basic` has hard slot limit (32); overflow degrades to `btNoType` fallback with FIXME.
- `symt_get_info(TI_GET_LENGTH)` for multi-range blocks returns only first range (intentional but incomplete).
- Some behavior diverges/heuristic vs native (`TI_GET_SYMINDEX` comment, UDT member container set to module top).

### Study notes
- Read this alongside `dbghelp_private.h` to map all `symt_*` structs and `symref_t` encoding.
- For behavior parity work, focus first on `symt_get_info` switch coverage and FIXMEs.
- For backend integration, trace `module_format_vtable_iterator_*` and each vtable method contract (`enumerate_types`, `find_type`, `request_symref_t`, `loc_compute`).
- Error semantics are mixed (often `FALSE` without `SetLastError`); check callers before changing.

