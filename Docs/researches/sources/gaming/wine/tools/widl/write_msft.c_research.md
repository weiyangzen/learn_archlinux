# Research: sources/gaming/wine/tools/widl/write_msft.c

Source group: `group-020495-d735d7ca4efc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/tools/widl/typetree.c`
- **Purpose**: Core type-system implementation for WIDL’s AST/type tree. Builds, defines, formats, specializes, and compares IDL types (basic/pointer/array/function/interface/runtimeclass/delegate/parameterized types).
- **Important symbols/config**:
  - Constructors: `make_type`, `type_new_*` family (`type_new_struct`, `type_new_interface`, `type_new_runtimeclass`, etc.).
  - Declaration/printing: `append_type_left/right`, `append_declspec`, `type_get_name`, `append_basic_type`.
  - WinRT specialization/signatures: `format_parameterized_type_*`, `append_type_signature`, `compute_interface_signature_uuid`.
  - Parameter replacement engine: `replace_type_parameters_in_type*`, `type_parameterized_type_specialize_*`.
  - Global behavior hooks: `parse_only`, `use_abi_namespace`.
- **Dependencies**:
  - Uses global type registry and helpers from parser/runtime (`find_type`, `reg_type`, `get_type`, attrs APIs, list macros, SHA1, namespace helpers).
  - Relies on error path via `error_at/error_loc` (fatal exits).
- **Integration role**:
  - Central semantic layer used by parser and code generators (header, typelib, metadata, stubs) to reason about types and emit canonical names/signatures.
  - Bridges classic COM IDL types with WinRT metadata naming/signature rules.
- **Risks/limitations**:
  - Many `assert(0)`/“unimplemented type signature” paths; malformed or unsupported shapes hard-fail.
  - `duptype` is shallow except optional name duplication; aliasing/shared substructures can be subtle.
  - Dynamic string creation (`strmake`) in name/signature functions can leak if lifetime assumptions are wrong.
  - `type_is_equal` is shallow (name/namespace/type kind), not structural equality.
- **Study notes**:
  - Read alongside `widltypes.h` for layout guarantees.
  - Follow `type_parameterized_type_specialize_define` to understand WinRT generic instantiation and UUID derivation.
  - Track `TYPE_PARAMETERIZED_TYPE` flow carefully; it recurses through template and replacement lists.

## FILE: `sources/gaming/wine/tools/widl/typetree.h`
- **Purpose**: Public interface and inline accessors for the type tree layer.
- **Important symbols/config**:
  - API surface for type creation/definition/specialization and formatting (`type_new_*`, `append_declspec`, `format_namespace`).
  - Inline canonicalizers: `type_get_real_type`, `type_get_type`, pointer/array/interface/runtimeclass/delegate accessors.
  - Validation helpers: `type_is_complete`, `type_runtimeclass_get_default_iface`.
- **Dependencies**:
  - Depends on `widltypes.h` structures and list/assert utilities.
- **Integration role**:
  - Contract consumed broadly by parser and emitters (header/proxy/typelib/metadata generation).
  - Encapsulates alias-stripping and safe field access patterns.
- **Risks/limitations**:
  - Extensive `assert`-based preconditions; callers must ensure correct type kind first.
  - Some APIs expose mutable internals directly (lists/details), so misuse can corrupt AST state.
- **Study notes**:
  - Use inline getters instead of direct `details.*` access to preserve alias semantics.
  - `type_get_type_detect_alias` vs `type_get_type` distinction is critical in control flow.

## FILE: `sources/gaming/wine/tools/widl/utils.c`
- **Purpose**: Common utility runtime for diagnostics, dynamic string building, line reading, and binary output/resource buffering.
- **Important symbols/config**:
  - Fatal diagnostics: `error_at`, `error`.
  - Non-fatal diagnostics: `warning`, `warning_at`, debug `chat` gated by `DEBUGLEVEL_CHAT`.
  - String builder: `strappend(struct strbuf*)`.
  - Output/resource pipeline: `output_buffer*`, `add_output_to_resources`, `flush_output_resources`, `put_str`, `put_pword`.
- **Dependencies**:
  - Parser hooks (`parser_error`, `parser_warning`), global `debuglevel`, `pointer_size`, and low-level output helpers (`put_dword`, `check_output_buffer_space`, etc.).
- **Integration role**:
  - Shared infrastructure used by most generators (typelib/resource/header/stub outputs).
  - Provides consistent fatal behavior (immediate process exit).
- **Risks/limitations**:
  - `error*` exits immediately; no recovery path.
  - Global output/resource state is process-global and not thread-safe.
  - Resource array is fixed-size (`resources[16]`), guarded by assert.
- **Study notes**:
  - Understand `strappend` growth behavior; used pervasively in type/name formatting.
  - Resource wrapping logic matters for `.res` outputs in typelib/regscript flows.

## FILE: `sources/gaming/wine/tools/widl/utils.h`
- **Purpose**: Declarations for shared utility and output APIs.
- **Important symbols/config**:
  - Diagnostics prototypes and convenience macros `error_loc`, `warning_loc`.
  - `struct strbuf` and `strappend`.
  - Output/resource APIs (`add_output_to_resources`, `flush_output_resources`, `put_str`, `put_pword`).
- **Dependencies**:
  - Includes `widltypes.h` and `parser.h` for shared types.
- **Integration role**:
  - Common include across compiler front-end and emitters.
- **Risks/limitations**:
  - `__attribute__((noreturn))` on `error*` means callers must not expect continuation.
- **Study notes**:
  - Use `strbuf` consistently (`buf/pos/len` invariants enforced in `strappend` assertions).

## FILE: `sources/gaming/wine/tools/widl/widl.c`
- **Purpose**: Main executable entry for WIDL; parses CLI options, configures target/preprocessor, runs parser, and orchestrates outputs.
- **Important symbols/config**:
  - Global mode flags: `do_header`, `do_typelib`, `do_proxies`, `do_client`, `do_server`, `do_idfile`, `do_dlldata`, `do_metadata`, `winrt_mode`, `use_abi_namespace`.
  - CLI handling: `short_options`, `long_options`, `option_callback`.
  - Output naming/tokenization: `dup_basename_token`, default name assignment.
  - File generation helpers: `write_dlldata`, `write_id_data`, `write_dlldata_list`.
  - Cleanup: `rm_tempfile` registered via `atexit`.
- **Dependencies**:
  - Preprocessor (`wpp_*`), parser (`parser_parse`), type init (`init_types`), target helpers, output writers in other modules.
- **Integration role**:
  - Top-level coordinator connecting parsing + semantic analysis + backend emitters.
  - Implements compatibility/behavior policy for Wine’s MIDL-like CLI.
- **Risks/limitations**:
  - Many globals; ordering effects matter (flags/options/output names).
  - `write_dlldata` parsing logic is text-based and heuristic.
  - Cleanup removes outputs on failure paths based on mode flags.
- **Study notes**:
  - Follow `main` in order: parse options → include/lib setup → target pointer size → output inference → parse/run.
  - `--winmd` implies WinRT mode and changes output selection.

## FILE: `sources/gaming/wine/tools/widl/widl.h`
- **Purpose**: Cross-module global interface for WIDL front-end state and writer entry points.
- **Important symbols/config**:
  - Extern globals for build modes, filenames/tokens, architecture (`target`, `pointer_size`, `packing`), and debug bits.
  - Writer APIs (`write_header`, `write_typelib`, `write_metadata`, etc.).
  - Attr utility contracts (`check_*_attrs`, `get_attrp/get_attrv`, append/map functions).
- **Dependencies**:
  - Includes shared tooling/types (`tools.h`, `widltypes.h`).
- **Integration role**:
  - Central “shared context” header linking parser, semantic checks, and emitters.
- **Risks/limitations**:
  - Heavy global mutable state can complicate reuse/testing and makes execution single-context.
- **Study notes**:
  - Treat this as the module dependency map for the tool.

## FILE: `sources/gaming/wine/tools/widl/widl.man.in`
- **Purpose**: Manpage template documenting CLI behavior/options for widl.
- **Important symbols/config**:
  - Documents generation modes (`-h/-t/-p/-c/-s/-u/--dlldata-only/--winmd`), preprocessing options, debug bitmask semantics, and compatibility options.
- **Dependencies**:
  - Autotools substitution (`@PACKAGE_STRING@`); generated into final manpage at build/install time.
- **Integration role**:
  - User-facing spec; should track `widl.c` option behavior.
- **Risks/limitations**:
  - Potential drift from actual implementation as options evolve.
- **Study notes**:
  - Useful for validating expected CLI semantics during bug triage.

## FILE: `sources/gaming/wine/tools/widl/widltypes.h`
- **Purpose**: Master type/model definitions for WIDL AST, attributes, expressions, namespaces, type descriptors, and statement forms.
- **Important symbols/config**:
  - Core enums: `attr_type`, `expr_type`, `type_type`, `type_basic_type`, `statement_type`.
  - Core structs: `type_t`, `var_t`, `expr_t`, `attr_t`, `typeref_t`, `statement_t`, `typelib_t`, `namespace`.
  - List typedefs and iteration macros (`STATEMENTS_FOR_EACH_FUNC`).
  - Registry/type APIs declarations (`find_type`, `reg_type`, `alloc_type`, etc.).
- **Dependencies**:
  - `ndrtypes.h`, Wine list macros, std headers.
- **Integration role**:
  - Foundational schema consumed by parser, semantic/type tree logic, and all codegen backends.
- **Risks/limitations**:
  - Bitfields and unions require strict discipline; invalid kind/details combinations can crash via assertions.
  - Commented semantics (e.g., name fields, metadata fields) imply conventions that callers must respect.
- **Study notes**:
  - Start here before reading emitters; nearly every subsystem depends on these invariants.

## FILE: `sources/gaming/wine/tools/widl/write_msft.c`
- **Purpose**: Backend to generate MSFT v2 typelibs (`.tlb` or embedded `.res`) from WIDL AST.
- **Important symbols/config**:
  - Segment model and container structs: `MSFT_segment_index`, `msft_typelib_t`, `msft_typeinfo_t`.
  - Encoders/allocators: `ctl2_alloc_segment`, `ctl2_alloc_name/string/guid/typeinfo`, `encode_type`, `encode_var`.
  - Typeinfo builders: `add_interface_typeinfo`, `add_dispinterface_typeinfo`, `add_structure_typeinfo`, `add_enum_typeinfo`, `add_union_typeinfo`, `add_coclass_typeinfo`, `add_typedef_typeinfo`, `add_module_typeinfo`.
  - Finalization/output: `save_all_changes`, `ctl2_write_typeinfos`, `create_msft_typelib`.
- **Dependencies**:
  - Uses typetree/query helpers, attribute helpers, output buffer/resource helpers, typelib structs, and parser/typegen utilities.
  - Depends on global `pointer_size`, `typelib_name`.
- **Integration role**:
  - Primary typelib writer for modern MSFT format, including importlib resolution, GUID/name hashing, custom data, and type descriptor serialization.
- **Risks/limitations**:
  - Marked incomplete in header comment; many hardcoded/legacy constants and TODO/FIXME paths.
  - Endianness assumption: explicitly little-endian only.
  - Complex manual binary layout and offset patching; high regression risk on changes.
  - Some behaviors are heuristic/compat emulation of midl, not fully spec-driven.
- **Study notes**:
  - Trace flow: `create_msft_typelib` → `add_entry` per statement → `save_all_changes`.
  - Validate with binary diff tests against known-good typelibs when modifying encode/allocation logic.

