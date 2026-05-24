# Research: sources/gaming/wine/tools/winedump/msmangle.c

Source group: `group-020503-a107291e77ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/tools/winedump/msc.c`

- **Purpose:** Core CodeView/MS debug-info dumper for `winedump`; decodes type records (TPI/IPI), symbol streams, line tables, inline annotations, and prints human-readable diagnostics.
- **Important symbols/config:**
  - Numeric/leaf parsing: `full_numeric_leaf`, `numeric_leaf`, `full_value_string`.
  - Attribute decoders: `get_attr`, `get_property`, `get_funcattr`, `get_varflags`, `get_machine`, `get_language`, `get_callconv`, `get_pubflags`.
  - Type decoding: `do_field`, `codeview_dump_one_type`, `codeview_dump_types_from_offsets`, `codeview_dump_types_from_block`.
  - Symbol decoding: `codeview_dump_symbols`, `symbol_dumper` stack helpers (`push/pop` for nested blocks/procs/inlines).
  - Line/debug subsections: `codeview_dump_linetab`, `codeview_dump_linetab2`.
  - Binary annotation stream: `binannot_uncompress`, `dump_binannot`.
- **Dependencies:** `winedump.h` and `cvconst.h` define CodeView structures/constants; uses helper APIs/macros like `dump_data`, `get_symbol_str`, `get_guid_str`, `pdb_get_string_table_entry`, `CV_*` record macros.
- **Integration role:** Main implementation behind `winedump`’s PDB/CodeView inspection path; this is the heavy parser/printer used for reverse engineering/debugging Wine compatibility issues.
- **Risks:** Many unsupported leaf/opcode cases only print warnings; extensive pointer arithmetic and manual length stepping can misparse malformed input; static temp buffers (`p_string`, attribute formatters) are non-reentrant.
- **Study notes:** Good entry points are `codeview_dump_symbols` and `codeview_dump_one_type`; follow record-length advancement rules (`len + 2`) and nesting via `S_END`/inline-site end markers.

## FILE: `sources/gaming/wine/tools/winedump/msmangle.c`

- **Purpose:** VC++ symbol demangler producing C-like signatures/prototypes from MS mangled names.
- **Important symbols/config:**
  - Parser state: `struct parsed_symbol` (`current`, `result`, name/arg/stack backrefs, demangle flags).
  - String/backref infra: `str_array_*`, `str_printf`.
  - Core grammar handlers: `demangle_datatype`, `get_args`, `get_qualifier`, `get_qualified_type`, `get_class[_name/_string]`, `get_function_signature`.
  - Top-level flow: `symbol_demangle`; public API: `demangle(const char*)`.
  - Behavior controlled by `UNDNAME_*` flags (MS keyword suppression, access/member formatting, return-type suppression, name-only mode).
- **Dependencies:** `winedump.h`, `winver.h`, `imagehlp.h` for UNDNAME semantics and surrounding tool integration.
- **Integration role:** Provides readable symbol names/signatures used by other winedump codegen/dump paths (notably export/spec generation and display).
- **Risks:** Hand-rolled recursive parser with many format branches; partial/heuristic handling for some mangling constructs (`FIXME` comments); memory strategy is custom and intentionally leak-like for short-lived process flow.
- **Study notes:** Start with `symbol_demangle` dispatch (operator/name/class/member), then trace into `handle_method`/`handle_data` and `demangle_datatype` recursion for type construction.

## FILE: `sources/gaming/wine/tools/winedump/ne.c`

- **Purpose:** Dumper for 16-bit NE (New Executable) binaries: headers, names, resources, exports, segments, and relocation fixups.
- **Important symbols/config:**
  - On-disk structures: `ne_segtable_entry`, `relocation_entry`, `NE_TYPEINFO`, `NE_NAMEINFO`.
  - Section dumpers: `dump_ne_header`, `dump_ne_names`, `dump_ne_resources`, `dump_ne_exports`, `dump_ne_segment`.
  - Resource-specific decoders: `dump_string_data`, `dump_version_data` (+ recursive `dump_version_children`).
  - Relocation decoding: `dump_relocations`, `get_reloc_name`, `NE_RELTYPE_*`, `NE_RADDR_*`.
  - Entrypoint: `ne_dump`.
- **Dependencies:** `winedump.h`, `verrsrc.h`, PE/OS2 headers from Wine; file reads via `PRD`, generic byte dump helpers.
- **Integration role:** Legacy format support in winedump for historical Windows binaries/drivers/installers.
- **Risks:** Trusts many offsets/counts from binary tables; malformed NE can trigger invalid traversal if bounds are inconsistent; some relocation semantics are lightly interpreted (OS fixups).
- **Study notes:** `ne_dump` shows dispatch by CLI flags (`globals.do_dumpheader`, `globals_dump_sect`); resource parsing is table-driven with size-shifted offsets.

## FILE: `sources/gaming/wine/tools/winedump/nls.c`

- **Purpose:** Comprehensive dumper for Windows `.nls` data files (case maps, code pages, normalization, sorting, locale/geography/script tables).
- **Important symbols/config:**
  - File-kind dispatch: `nls_dump` by basename (`l_intl.nls`, `c_*`, `norm*`, `ctype.nls`, `geo.nls`, `locale.nls`, `sort*`).
  - Mapping helpers: `mapchar`, `mapchar_high`, `dump_offset_table`.
  - Major dump paths: `dump_casemap`, `dump_codepage`, `dump_norm`, `dump_sort`, `dump_locale`, plus `dump_ctype`, `dump_geo`.
  - Locale table decoders: `get_locale_string`, `get_locale_strarray`, `get_locale_uints`, `dump_locale_table`.
  - Normalization/sort internals: decomposition/composition extraction (`get_decomposition`, composition sorting), exceptions/compression tables.
- **Dependencies:** `winedump.h`, `winnls.h`, `winternl.h`; heavy use of Wine NLS structs/constants and `PRD`/`dump_total_len`.
- **Integration role:** Specialized forensic/introspection tool for NLS binary assets used by Wine and Windows compatibility work.
- **Risks:** Very offset-sensitive binary walking; multiple format versions handled with heuristics (`old_version`, `offset_scale`); large outputs and static buffers may limit robustness/reentrancy.
- **Study notes:** Best mental model is “format family switchboard”: each filename maps to a dedicated parser; `dump_locale`/`dump_sort` are the densest and most version-branch-heavy.

## FILE: `sources/gaming/wine/tools/winedump/output.c`

- **Purpose:** Code/spec/header/makefile generator for winedump’s DLL reconstruction workflow.
- **Important symbols/config:**
  - Output lifecycle: `output_*_preamble`, per-symbol emitters, `*_postamble` via `atexit`.
  - Emitters: `output_spec_symbol`, `output_header_symbol`, `output_c_symbol`, `output_makefile`, `output_prototype`, `output_c_banner`.
  - Formatting helpers: `get_format_str`, `get_in_or_out`.
  - Global behavior toggles: `globals.do_code`, `globals.forward_dll`, `globals.do_trace`, `globals.do_documentation`, `SYM_*` flags (e.g., `SYM_DATA`, `SYM_THISCALL`).
- **Dependencies:** `winedump.h` for `parsed_symbol`, symbol type helpers (`symbol_get_call_convention`, `symbol_get_spec_type`), file creation (`open_file`), global CLI state.
- **Integration role:** Bridges parsed symbol metadata into generated Wine build artifacts (`.spec`, `_dll.h`, `_main.c`, `Makefile.in`) for stub or forwarding DLLs.
- **Risks:** String-based codegen can emit invalid code if symbol metadata is incomplete/odd; thiscall wrapper logic is arch-conditional and compatibility-oriented; forwarding path assumes runtime `LoadLibraryA/GetProcAddress` success.
- **Study notes:** Read in order `output_spec_symbol` → `output_header_symbol` → `output_c_symbol`; this shows how one parsed symbol fans into all generated artifact types.

