# Research: sources/gaming/wine/tools/winedump/winedump.man.in

Source group: `group-020505-1eca160ca669`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/tools/winedump/search.c`
- **Purpose**: Prototype discovery/parsing for `winedump spec` codegen. It locates candidate declarations via shell tools, then converts a C-like prototype into `parsed_symbol`.
- **Important symbols/config**:
  - `symbol_search()` orchestrates external lookup (`grep`, `function_grep.pl`) with two query passes.
  - `symbol_from_prototype()` parses return type, calling convention, function name, args, varargs.
  - `get_type()` tokenizes qualifiers (`const`, `volatile`, `struct/union`, `signed/unsigned`) and maps to internal `ARG_*` via `symbol_get_type()`.
  - Uses global defaults via `CALLING_CONVENTION`, `VERBOSE`, `globals.directory`, `globals.do_code`.
- **Dependencies**:
  - Internal helpers from `winedump`: `str_match`, `str_find_set`, `str_substring`, `strmake`, `symbol_clean_string`, `symbol_get_type`, alloc/free helpers.
  - External tools at runtime: system `grep`, `function_grep.pl` in PATH.
- **Integration role**: Feeds normalized prototype metadata into output generators (`output_*`) through `parsed_symbol`; critical when mangling decode fails.
- **Risks**:
  - Shell command construction is string-based; symbol/path quoting edge cases can break lookup or be unsafe in hostile input contexts.
  - Parser is heuristic and C-fragile (function pointers, macro-heavy signatures, complex declarators).
  - Fixed buffer (`1024`) may truncate long lines/prototypes.
- **Study notes**:
  - Trace failure modes from `symbol_search -> symbol_from_prototype -> get_type`.
  - Compare with manpage expectations around `-I`, `-c`, `-t`, `-f`.
  - Good candidate for future hardening: safer process invocation and richer declarator parser.

## `sources/gaming/wine/tools/winedump/symbol.c`
- **Purpose**: Lifecycle and type-classification logic for `parsed_symbol`; normalizes type strings and maps them to `.spec` argument categories.
- **Important symbols/config**:
  - `symbol_init()`, `symbol_clear()`, `symbol_is_valid_c()`, `symbol_get_call_convention()`.
  - `symbol_get_spec_type()` converts internal `ARG_*` to textual spec types (`str`, `wstr`, `ptr`, `long`, etc.).
  - `symbol_get_type()` heuristic classifier for pointers, ANSI/Wide string-like tokens, scalars, structs, floats/doubles.
  - `symbol_clean_string()` applies normalization rules from `swap_after[]`.
- **Dependencies**:
  - `winedump.h` constants (`ARG_*`, `SYM_*`, `CALLING_CONVENTION`, `VERBOSE`).
  - string utility `str_replace`.
- **Integration role**: Central normalization layer used by prototype parsing and final spec/code emission.
- **Risks**:
  - Substring heuristics (`"STR"`, `"CHAR"`, `"WCHAR"`) can misclassify domain-specific typedefs.
  - By-value unknown types default to `ARG_LONG`, with only verbose FIXME output.
  - Manual memory management in `symbol_clear()` assumes consistent `argc`/allocation state.
- **Study notes**:
  - Audit false positives/negatives in `symbol_get_type()` against modern Windows SDK typedefs.
  - `known_longs[]` is maintenance-sensitive and can drift as APIs evolve.

## `sources/gaming/wine/tools/winedump/tlb.c`
- **Purpose**: Binary dumper for COM type libraries (`.tlb`) supporting both MSFT and SLTG formats; prints decoded structures for inspection.
- **Important symbols/config**:
  - Entry points: `tlb_dump()`, `tlb_dump_resource()`, `get_kind_tlb()`.
  - Format signatures: `MSFT_MAGIC`, `SLTG_MAGIC`.
  - Shared reader state: global `offset`, `indent`, `msft_eof`, per-typeinfo arrays (`msft_typeinfo_*`).
  - MSFT path: segment directory (`segdir`), per-segment dump handlers, typeinfo/function/var decoding.
  - SLTG path: packed structs (`sltg_*`), compressed helpstring decoder (`lookup_code`, `decode_string`), block walking.
- **Dependencies**:
  - Core binary-read primitives from `winedump`: `PRD`, `dump_data_offset`, global `dump_base/dump_total_len`.
  - Windows types/macros (`GUID`, `DWORD`, `LOWORD/HIWORD`, etc.).
- **Integration role**: Implements `winedump dump` support for typelib resources/files, useful for reverse engineering and validation of COM metadata.
- **Risks**:
  - Heavy reliance on asserts and implicit bounds assumptions; malformed input may trigger abrupt termination.
  - Extensive global mutable state reduces reentrancy/thread safety.
  - Several `FIXME`/raw binary fallbacks indicate incomplete semantic parsing in some segments.
  - Uses many offset arithmetic paths; subtle overflow/offset validation bugs are possible.
- **Study notes**:
  - Map call graph separately for MSFT vs SLTG branches; they are largely independent.
  - Validate behavior on corrupted samples (fuzzing-friendly target).
  - Candidate refactor: encapsulate parse state in a context struct instead of file-level globals.

## `sources/gaming/wine/tools/winedump/winedump.h`
- **Purpose**: Central API/types header for winedump modes (dump/spec/demangle), symbol parsing, and file-format dumper dispatch.
- **Important symbols/config**:
  - `parsed_symbol`, `_globals`, mode enum, `ARG_*`, `CT_*`, `SYM_*`.
  - Global controls/macros: `globals`, `VERBOSE/QUIET`, `CALLING_CONVENTION`, output DLL naming macros.
  - Public interfaces for symbol handling, output generation, format detectors (`get_kind_*`) and dumpers.
- **Dependencies**:
  - Wine/common headers (`tools.h`, `windef.h`, `winbase.h`, `wine/mscvpdb.h`) and standard C headers.
- **Integration role**: Contract surface binding all `winedump` modules; governs CLI behavior and cross-module state sharing.
- **Risks**:
  - Large global-state surface (`globals`, `dump_base`, `dump_total_len`) couples modules tightly.
  - Fixed limits like `MAX_FUNCTION_ARGS` may truncate unusual prototypes.
- **Study notes**:
  - Use this file first to understand subsystem boundaries and expected symbol lifecycle.
  - Good place to locate extension points for new file signature handlers.

## `sources/gaming/wine/tools/winedump/winedump.man.in`
- **Purpose**: User-facing manual template defining modes, options, workflows, outputs, and caveats.
- **Important symbols/config**:
  - Modes: `dump`, `spec`, `sym`.
  - Key spec-mode options: `-I`, `-c`, `-t`, `-f <dll>`, `-D`, `-o`, `-C`, `-s/-e`, `-S`, `-q`, `-v`.
  - Notes dependency on `function_grep.pl`.
- **Dependencies**:
  - Installed manpage toolchain substitution via `@PACKAGE_STRING@`.
  - Behavior descriptions must match implementation in parser/output modules.
- **Integration role**: Operational contract for users; aligns CLI semantics with code paths in `search.c`, symbol/output modules, and dumpers.
- **Risks**:
  - Potential documentation drift (supported dump targets/options may evolve faster than manpage edits).
  - Mentions historical scope (e.g., formats/features) that may not fully reflect current parser maturity.
- **Study notes**:
  - Cross-check this against option parsing code when investigating user-reported behavior mismatches.
  - Useful for deriving expected end-to-end flows during regression tests.

