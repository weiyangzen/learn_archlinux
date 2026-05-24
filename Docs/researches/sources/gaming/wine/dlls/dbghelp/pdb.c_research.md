# Research: sources/gaming/wine/dlls/dbghelp/pdb.c

Source group: `group-018715-40845dd2f33a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/dbghelp/pdb.c`

### Purpose
New Wine `dbghelp` PDB reader (MSF 7.00 / “DS” signature) that parses symbols/types/line info mostly on-demand instead of materializing full internal symbol trees up front. It also provides fallback FPO virtual unwind support via PDB FPO extension commands.

### Important Symbols / Configuration
- Core state: `struct pdb_reader`  
  - File/stream layout: `block_size`, `toc`, `streams[]`, stream-name table.
  - Type systems: TPI (`tpi_header`, hash/remap, typemap), IPI (`ipi_header`).
  - DBI/global symbol state: `dbi_header`, hash buckets, `action_store`, global RVA map, compiland metadata/shadow tables.
  - IO/cache: block fetch callback + small LRU cache (`cache[16]`).
- Stream IDs/constants: `PDB_STREAM_TPI=2`, `PDB_STREAM_DBI=3`, `PDB_STREAM_IPI=4`.
- Result plumbing: `enum pdb_result` mapped to module-facing `enum method_result`.
- Symref encoding: `symref_code_*` + `pdb_reader_encode_symref`/`decode` unifies top/compiland/type/action namespaces.
- Vtable export: `pdb_module_format_vtable` wires lookup/enumeration/type/line APIs into dbghelp module format ops.
- Init entrypoint: `pdb_init_modfmt(...)` allocates format object, opens file, initializes reader.

### Dependencies
- Windows/Wine APIs: `ReadFile`, `OVERLAPPED`, `CreateFileW`, `CloseHandle`, heap functions.
- Wine dbghelp internals: `dbghelp_private.h` (`module_format`, `symt_*`, lineinfo helpers, source table, stack walk helpers).
- CodeView/PDB layouts: `wine/mscvpdb.h` types (`PDB_DS_*`, `PDB_SYMBOLS*`, CodeView symbol/type unions, subsection headers, hash records, inlinee data).
- Utility infra: Wine pool/vector/hash table code used for incremental allocation and postfix evaluator.

### Integration Role
- Acts as the PDB-backed symbol provider for a module (`DFI_PDB`), serving:
  - symbol lookup by name/address,
  - symbol/type metadata queries (`TI_*`),
  - type enumeration,
  - line/source enumeration and address-to-line mapping (including inline sites),
  - variable location evaluation (`S_DEFRANGE*` handling),
  - optional x86-style FPO unwind command interpretation.
- Coexists with older implementation (`msc.c`), but this file is the newer reader path.

### Key Flows
- **File/stream bootstrap:** validate DS signature, load TOC, map per-stream block lists, init DBI + TPI.
- **DBI init:** count/load compilands, parse DBI hash stream, build “action” entries for globals/types, build sorted global RVA map.
- **Type resolution:** TPI hash/search tables + remap/forward-decl resolution to stable `cv_typeid`.
- **On-demand symbol materialization:** compiland shadow table indexes top-level compiland symbols by RVA/offset; concrete `symt_*` created lazily.
- **Line info:** navigates `DEBUG_S_LINES` + `DEBUG_S_FILECHKSMS`; supports inlinee annotations (`BA_OP_*`) for inlined callsite line mapping.
- **Unwind extension:** parses PDB FPO command strings with a postfix evaluator over pseudo-register variables.

### Risks / Edge Cases
- Many unimplemented/partial paths are explicit (`FIXME`/`WARN`), especially uncommon CodeView records and some C++ method/class detail handling.
- Heavy reliance on strict binary layout assumptions; malformed/variant PDBs can trigger `R_PDB_INVALID_PDB_FILE`.
- Mixed lazy/eager state and mutable caches (`action_store`, shadow tables, TPI hash) increase complexity and potential ordering bugs.
- Some searches are linear where comments note binary/optimized alternatives (performance on large PDBs).
- FPO evaluator is token-based with limited operators/types; bad command strings fail unwind.
- Not thread-safe by design (shared mutable reader state, no locking).

### Study Notes
- Start from `pdb_init_modfmt` → `pdb_reader_init` → `pdb_reader_init_DBI`/`pdb_reader_read_TPI_header`.
- For type queries, trace `pdb_method_request_symref_t` → `pdb_reader_request_symref_t` → `pdb_reader_TPI_request`.
- For symbol-by-address, trace `pdb_method_lookup_symbol_by_address` → `pdb_reader_lookup_top_symbol_by_segment_offset` (global map → compiland shadow → fallback symt table).
- For inlined lines, trace `pdb_method_get_line_from_inlined_address` path and `BA_OP_*` handling.
- For unwind behavior, read `pdb_virtual_unwind` + `pdb_fpo_unwind_parse_cmd_string` and postfix evaluator helpers.

