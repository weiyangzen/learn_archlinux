# Research: sources/gaming/wine/tools/winedump/pdb.c

Source group: `group-020504-b10d77fc3a85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/tools/winedump/pdb.c`
- **Purpose:** Implements Wine `winedump` support for Microsoft PDB containers, including legacy JG (`PDB 2.00`) and DS/MSF7 (`MSF 7.00`) layouts; reads streams and prints type/symbol/debug metadata.
- **Important symbols/configuration:** `struct pdb_reader` (format-agnostic reader state), `pdb_jg_*` / `pdb_ds_*` (format-specific stream IO), `pdb_dump_types()` (TPI/IPI), `pdb_dump_symbols()` (DBI/modules/public/global symbols), `read_string_table()` (`/names` stream), stream tracking via `stream_used` bitset and `globals_dump_sect*` filters.
- **Dependencies:** Heavy reliance on `winedump.h` types/helpers (`PDB_*`, `codeview_dump_*`, `dump_data`, `globals_dump_sect`, `get_machine_str`), plus PE helpers like `dump_section_characteristics`.
- **Integration role:** Core symbol-debug introspection path for `.pdb` inputs in `winedump`; complements PE dumping by decoding CodeView/PDB internals unavailable from PE alone.
- **Risks / fragility:** Trusts many on-disk offsets/sizes with pointer arithmetic; malformed PDBs can stress bounds assumptions. Notable leaks: `pdb_dump_types_hash()` returns early on incoherent sizes without freeing `hash`; `pdb_dump_symbols()` leaks global-symbol stream if DBI range filter disables printing.
- **Study notes:** Good reference for practical MSF stream directory handling and cross-version DBI/TPI quirks (hash layouts, FPO/FPO-ext, section contrib versions, compiland records).

### `sources/gaming/wine/tools/winedump/pe.c`
- **Purpose:** Main PE/DBG dumper for `winedump`: headers, sections, imports/exports, debug directories, resources, TLS, load config, CLR metadata, relocations (incl. dynamic/ARM64X), exceptions/unwind info across x86_64/ARMNT/ARM64, plus DLL export symbol harvesting.
- **Important symbols/configuration:** Global `PE_nt_headers`; address translation via `RVA()`/`get_dir_and_size()`; top-level `pe_dump()` section dispatcher keyed by `globals_dump_sect()`. Export parsing helpers (`find_export_from_rva`, `dump_export_flags`), unwind decoders (`dump_x86_64_unwind_info`, `dump_armnt_unwind_info`, `dump_arm64_unwind_info`), CLR table printers, hybrid/CHPE metadata handling, and DLL symbol API (`dll_open`, `dll_next_symbol`).
- **Dependencies:** `winedump.h` core I/O helpers (`PRD`, `Offset`, `dump_data`, `dump_coff`, `dump_codeview`, `get_time_str`, etc.), Win32 PE/CLR structs from Wine headers, and `verrsrc.h` for VERSION resource constants.
- **Integration role:** Central executable analysis backend in this toolset; also provides reusable machine-name helper (`get_machine_str`) consumed by other dumpers (e.g., PDB path).
- **Risks / fragility:** Large attack surface from untrusted binaries; many manual bounds-sensitive decoders. Global mutable state makes logic non-reentrant/thread-unsafe. `symbol_cmp()` returns boolean instead of strict negative/zero/positive, which can violate `qsort` comparator requirements.
- **Study notes:** Strong single-file map of modern PE ecosystem features (ARM64EC/ARM64X, dynamic reloc v1/v2, CLR metadata tables) and architecture-specific unwind encodings.

### `sources/gaming/wine/tools/winedump/reg.c`
- **Purpose:** Adds `winedump` support for Windows NT registry hive (`REGF`) files; prints header + recursively emits keys/values in `.reg`-style text.
- **Important symbols/configuration:** `header`, `named_key`, `value_key`, `key_list` structs; `get_kind_reg()` signature probe; recursive `dump_key()` / `dump_subkeys()` traversal; `dump_value()` type-specific formatting; FILETIME conversion helpers and checksum verifier.
- **Dependencies:** `winedump.h` primitives (`PRD`, `get_time_str`, `get_unicode_str`) and Windows registry constants (`REG_*` types).
- **Integration role:** Specialized parser path parallel to PE/PDB dumpers, extending `winedump` to offline registry hive inspection.
- **Risks / fragility:** `reg_dump()` calls `PRD(0, sizeof(BLOCK_SIZE))` (likely typo; reads 4 bytes), then dereferences full header fields; safety depends on `PRD` behavior. Fixed-size global `path` buffer has no explicit bounds checks during recursion. Limited format support (compressed key names required, large data-block format not supported).
- **Study notes:** Clear minimal model of hive traversal (`nk`/`vk`/`lf|lh|li|ri`) and useful starting point for extending REGF coverage (Unicode keys, fragmented value data, robust bounds validation).

