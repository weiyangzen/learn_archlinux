# Research: sources/gaming/wine/tools/widl/metadata.c

Source group: `group-020492-8119cfdb2313`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/tools/widl/metadata.c`

- **Purpose**: Emits WinRT metadata (`.winmd`) from WIDL’s parsed type tree by constructing a minimal PE/CLR container plus ECMA-335 metadata streams (`#~`, `#Strings`, `#US`, `#GUID`, `#Blob`).
- **Core flow**: `write_metadata()` gates on `do_metadata && winrt_mode`, then `build_streams()` -> `write_headers()` -> `write_streams()` -> file padding -> `flush_output_buffer(metadata_name)`.
- **PE/CLR scaffolding**: Static `dos_header`, `nt_header`, `section_header`, `cor_header`, and `metadata_header` define a one-section image with COM descriptor and metadata RVA/size wiring.
- **Metadata table engine**:  
  - Row builders: `add_*_row()` for Module/TypeRef/TypeDef/Field/Method/Param/etc.  
  - Serializers: `serialize_*_table()` emit encoded table data with variable-width indices (`serialize_*_idx`).  
  - Coded-index helpers map tag bits to tables and back (`typedef_or_ref_to_table`, `has_customattribute`, etc.).
- **Heap/index management**: Custom deduplicating buffers (`strings`, `userstrings`, `blobs`, `tables[]`) with sorted index side-buffers and binary search (`find_index`, `insert_index`).
- **Signature/value builders**: `make_type_sig`, `make_method_sig`, `make_property_sig`, plus many attribute payload builders (`make_contract_value`, `make_activatable_value`, `make_composable_value`, etc.).
- **Two-pass type build strategy**: `build_tables()` runs `*_step1` then `*_step2` per type kind to resolve references before materializing dependent rows/attributes.
- **WinRT-specific integration**: Handles WinRT attributes (`activatable`, `composable`, `static`, `threading`, `marshaling_behavior`, `contract`, `version`, `deprecated`, etc.) and maps WIDL AST (`type_t`, `var_t`, attrs/statements) into CLR metadata rows.
- **Dependencies**: Relies on WIDL internals (`typetree.h`, `widl.h`, list/attr/type helpers), Wine PE/NT definitions (`windef.h`, `winnt.h`), crypto constants (`wincrypt.h`), and output/memory helpers (`put_data`, `xmalloc/xrealloc`, `format_namespace`).
- **Risks / fragility**:  
  - Many hard `assert()`/`exit(1)` paths for unexpected tokens/types; malformed or new syntax can hard-fail compilation.  
  - Several fixed-size local buffers (`MAX_NAME`, `sig[256]`, etc.) are manually managed and easy to overflow if assumptions drift.  
  - Ordering-sensitive behavior (e.g., comments about enclosing class ordering, manual sort choices) can cause metadata compatibility edge cases.
- **Study notes**: Start from `write_metadata()` and trace `build_table_stream()` for table population order; then inspect `create_typeref()` and `add_runtimeclass_type_step2()` to understand WinRT attribute/class/interface synthesis.

## `sources/gaming/wine/tools/widl/parser.h`

- **Purpose**: Public parser/lexer interface contract for WIDL parsing pipeline.
- **Important symbols**:  
  - Entry: `int parser_parse(void);`  
  - Diagnostics: `parser_warning`, `parser_error`, `init_location`  
  - Lexer/parser globals: `parser_in`, `parser_debug`, `yy_flex_debug`, `parse_only`  
  - Semantic helpers: `is_type`, warning controls (`do_warning`, `is_warning_enabled`)  
  - Input stack/file management: `find_input_file`, `open_input_file`, `close_all_inputs`.
- **Integration role**: Shared boundary between generated parser/lexer and the rest of WIDL driver logic; defines what external modules can invoke/control.
- **Dependencies**: `widltypes.h` for `location`, warning list types, and parser-related shared structs.
- **Risks**: Heavy global-state API (`parse_only`, debug/input globals) can complicate reentrancy and concurrent parsing.
- **Study notes**: Use as a map when reading `parser.l`/`parser.y`; most runtime behavior declared here is implemented in `parser.l` (imports, diagnostics, warning toggles).

## `sources/gaming/wine/tools/widl/parser.l`

- **Purpose**: Flex lexer for WIDL/IDL, including preprocessor-line handling, import stack switching, WinRT keyword gating, tokenization, and diagnostics.
- **Lexer configuration**: `bison-bridge`, `bison-locations`, start conditions (`ATTR`, `PP_LINE`, `PP_FILE`, `PP_PRAGMA`), non-interactive/no-wrap mode, prefixed symbols (`parser_`).
- **Tokenization highlights**:  
  - Attribute context (`[...]`) has large keyword table mapping to `t*` tokens.  
  - WinRT-only words routed through `token_winrt()` so they degrade to identifiers when `winrt_mode` is off.  
  - Numeric/string/UUID token constructors (`token_num`, `token_str`, `token_uuid`) normalize values and attach semantic payloads.
- **Location/diagnostics pipeline**: `YY_USER_ACTION` updates columns; `end_of_line` updates lines; `diagnostic()` prints include stack and source caret ranges; `parser_error/warning` wrap it.
- **Import/include integration**: `push_import`/`pop_import` maintain buffer stack and `parse_only`; avoids duplicate imports via `imports` list; supports ACF switching (`switch_to_acf`).
- **Warning toggles**: `do_warning`, `warning_disable/enable`, `is_warning_enabled` manage dynamic warning suppression lists (e.g., pragma-like flows).
- **Dependencies**: WIDL runtime (`widl.h`, `utils.h`, `parser.h`), preprocessor internals (`wpp_private.h`), generated parser header (`parser.tab.h`), list/memory helpers from shared infrastructure.
- **Risks / edge cases**:  
  - Global mutable state (`input_name`, `previous_location`, warning/import lists) is not thread-safe.  
  - Import recursion/duplicate handling depends on exact string matches of resolved names.  
  - Identifier truncation to 255 chars warns but silently mutates tokens.
- **Study notes**: Read in this order: state rules (`%%`), then `push_import/pop_import`, then `diagnostic`; this reveals how lexical states, file stacking, and user-facing errors are tied together.

