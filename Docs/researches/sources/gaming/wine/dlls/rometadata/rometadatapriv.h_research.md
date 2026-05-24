# Research: sources/gaming/wine/dlls/rometadata/rometadatapriv.h

Source group: `group-019381-9fef1f5dd4c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/rometadata/Makefile.in`
- **Purpose:** Build definition for Wine’s `rometadata.dll` module.
- **Important config/symbols:**  
  - `MODULE = rometadata.dll`  
  - `IMPORTLIB = rometadata`  
  - `IMPORTS = combase`  
  - `SOURCES = assembly.c, main.c, mdtables.c`
- **Dependencies:** Links against Wine/COM base support via `combase`.
- **Integration role:** Registers the DLL build unit and its source composition in Wine’s build system.
- **Risks:** Minimal; dependency list is narrow, so missing future runtime deps may surface at link/runtime if code expands.
- **Study notes:** This file is the authoritative “module boundary” for what code participates in `rometadata.dll`.

### `sources/gaming/wine/dlls/rometadata/assembly.c`
- **Purpose:** Low-level parser for CLR metadata in PE assemblies (`IMAGE_COR20_HEADER`, metadata streams, metadata tables).
- **Important symbols/configuration:**  
  - PE/CLR parsing: `pe_rva_to_offset`, `assembly_parse_headers`, `assembly_parse_metadata_tables`  
  - Stream structs: `metadata_hdr`, `stream_hdr`, `stream_tables_hdr`  
  - Table model: `table_schema`, `table_column`, `table_info`, global `table_schemas[]`  
  - Heap/table index sizing: `assembly_heap_idx_size`, `assembly_get_table_index_size`, `assembly_get_coded_index_size`  
  - Public helpers: `assembly_open_from_file/data`, `assembly_get_table`, `assembly_get_column`, `assembly_get_string/blob/guid`, `metadata_coded_value_as_token`
- **Dependencies:** Wine/Win32 headers (`winnt`-style PE structs), CLR token macros (`TokenFromRid`, `TypeFromToken` via included metadata headers), C runtime memory/string ops.
- **Integration role:** Backend data provider for `IMetaDataTables`/`IMetaDataImport` in `mdtables.c`.
- **Risks:**  
  - Likely index-size bug: in `assembly_calculate_table_sizes`, `COLUMN_TABLE_IDX` uses `assembly_get_table_index_size(assembly, table)` (current table) instead of referenced table (`column->size.table`), which can miscompute row layouts.  
  - Stream handling is strict: unknown metadata stream names appear to be treated as corruption, which may reject valid assemblies containing extra streams.  
  - Heavy reliance on `assert` for invariants; release behavior may differ from debug expectations.
- **Study notes:** This file implements most ECMA-335 table layout logic; focus on row-size computation and coded index encoding first when debugging metadata misreads.

### `sources/gaming/wine/dlls/rometadata/main.c`
- **Purpose:** COM entrypoint layer exposing `MetaDataGetDispenser` and a partial `IMetaDataDispenserEx`.
- **Important symbols/configuration:**  
  - `struct metadata_dispenser` with COM refcounting  
  - `MetaDataDispenserExVtbl` methods  
  - Implemented paths: `OpenScope`, `OpenScopeOnMemory` (delegating to `IMetaDataTables_create_*`)  
  - Exported function: `MetaDataGetDispenser` validates `CLSID_CorMetaDataDispenser`
- **Dependencies:** COM/OBJBASE, CLR metadata interfaces (`cor.h`, `rometadataapi.h`), backend constructors in `rometadatapriv.h`.
- **Integration role:** Front door for consumers; bridges CLSID-based activation to table/import objects.
- **Risks:**  
  - Large surface is `E_NOTIMPL`; callers expecting full .NET metadata dispenser semantics may fail.  
  - Logs “semi-stub” on key methods, signaling partial compatibility.
- **Study notes:** Treat this as a thin factory/adapter; real metadata behavior is in `mdtables.c` + `assembly.c`.

### `sources/gaming/wine/dlls/rometadata/mdtables.c`
- **Purpose:** Core implementation of `IMetaDataTables` and substantial parts of `IMetaDataImport`.
- **Important symbols/configuration:**  
  - Object: `struct metadata_tables` (dual-interface COM object + `assembly_t *`)  
  - `IMetaDataTables` implemented APIs: heap sizes, table info, column info, row/column reads, string/blob/guid access  
  - Enumeration framework: `token_enum` (`TOKEN_ENUM_RANGE`/`TOKEN_ENUM_LIST`), `token_enum_*` helpers  
  - Implemented import operations include: `EnumTypeDefs`, `FindTypeDefByName`, `EnumMethods`, `EnumFields`, `FindMethod`, `FindField`, `GetTypeDefProps`, `GetMethodProps`, `GetFieldProps`, `EnumProperties`, `GetPropertyProps`, `GetCustomAttributeByName`
  - Many `IMetaDataImport` methods remain stubs (`E_NOTIMPL`)
- **Dependencies:** `assembly.c` accessors, CLR token semantics (`mdToken`, `CorTokenType`, `TypeFromToken`, `RidFromToken`), Win32 charset conversion (`MultiByteToWideChar`/`WideCharToMultiByte`).
- **Integration role:** Main consumer-facing metadata API layer for Wine; translates raw table rows into COM metadata queries.
- **Risks:**  
  - Partial API coverage: many reflection scenarios will break on unimplemented methods.  
  - Performance: several lookups are linear scans over tables/enums (e.g., attribute lookup, parent resolution).  
  - Pointer API oddity: `tables_GetRow` writes through a `const BYTE *row` parameter by cast; fragile if callers misuse expected calling pattern.
- **Study notes:** Start with enum + property/method/field prop paths to understand supported scenarios; stubs define missing compatibility scope.

### `sources/gaming/wine/dlls/rometadata/rometadata.spec`
- **Purpose:** Wine spec export declaration.
- **Important symbols/configuration:** Exports `MetaDataGetDispenser` as `stdcall` with signature `(ptr ptr ptr)`.
- **Dependencies:** Must match function implemented in `main.c`.
- **Integration role:** Connects DLL symbol export to Wine loader/ABI layer.
- **Risks:** ABI mismatch risk if implementation signature/calling convention changes without spec update.
- **Study notes:** Single-export DLL currently centered on dispenser creation.

### `sources/gaming/wine/dlls/rometadata/rometadatapriv.h`
- **Purpose:** Internal shared header for rometadata components.
- **Important symbols/configuration:**  
  - Constructors: `IMetaDataTables_create_from_file/data`  
  - Opaque `assembly_t` + metadata structs (`metadata_table_info`, `metadata_column_info`)  
  - Core enums: `heap_type`, `table` (ECMA table IDs), `TABLE_MAX`, `RID_MAX`  
  - Parser accessor prototypes (`assembly_get_*`, `metadata_coded_value_as_token`)
- **Dependencies:** Public `rometadataapi.h`; CLR/Wine type system (`ULONG`, `GUID`, etc.).
- **Integration role:** Contract between parsing backend (`assembly.c`) and COM facade (`mdtables.c`, `main.c`).
- **Risks:** Central enum/table mapping must stay in lockstep with `assembly.c` schemas; divergence would corrupt token/table interpretation.
- **Study notes:** This header is the key index for table IDs and parser API surface; keep it synced with ECMA table coverage and schema array size assumptions.

