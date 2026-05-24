# Research: sources/gaming/wine/tools/winapi/winapi_extract_options.pm

Source group: `group-020498-40e955f36c7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/tools/winapi/win32.api`
- **Purpose**: Declarative type-kind map for Win32 API analysis (`%long`, `%ptr`, `%str`, `%wstr`, etc.), scoped per module (`%%kernel32.dll`, etc.).
- **Important symbols/config**: Module blocks (`%%...`), kind blocks (`%long`, `%ptr`, `%long --pointer`, `%long --forbidden`, `%long --format=...`), and per-kind type lists.
- **Dependencies**: Consumed by `winapi.pm::parse_api_file`; module allow-list comes from `modules`.
- **Integration role**: Drives argument/return-kind translation, allowed-type checks, and debug-format validation used by `winapi_check` / `winapi_local`.
- **Risks**: Large manual registry; drift/duplicates/respecification are easy. Many `long`-based entries are intentionally flagged as Win64-risky by parser warnings.

### `sources/gaming/wine/tools/winapi/winapi.pm`
- **Purpose**: Core model loader/DB for Win16+Win32 API metadata from `.spec` + `win16.api`/`win32.api`.
- **Important symbols/config**: `new`, `parse_spec_file`, `parse_api_file`, function/type query APIs, forward resolution, shared-function marking.
- **Dependencies**: `modules`, `config`, `options`, `output`; reads spec files and `winapi_dir/*.api`.
- **Integration role**: Central backend used by check/extract/local/global/documentation layers for type policies and exported-function truth.
- **Risks**: Regex-heavy parsing with many kludges; forward and multi-module joins use `" & "` strings (fragile). In `import`, `$module32` is fetched via `$win16api->function_internal_module(...)` (likely typo/logic bug).

### `sources/gaming/wine/tools/winapi/winapi_check`
- **Purpose**: Main static-analysis driver for Wine C/H sources against API/spec/type rules.
- **Important symbols/config**: Option-gated passes (`local`, `global`, `headers`, `config`, `cross_call`, etc.); callback-driven parsing via `winapi_parser::parse_c_file`.
- **Dependencies**: `winapi`, `modules`, `nativeapi`, `winapi_local`, `winapi_global`, `winapi_documentation`, `preprocessor`.
- **Integration role**: Orchestrates file scanning, declaration tracking, include graph usage, function checks, and final global reports.
- **Risks**: Heuristic by design (explicitly documented); potential false positives. Large control flow and many option interactions increase maintenance cost.

### `sources/gaming/wine/tools/winapi/winapi_check_options.pm`
- **Purpose**: Defines CLI/config matrix for `winapi_check`.
- **Important symbols/config**: `%options_long`, `%options_short`; custom filters (`module`, `argument-forbidden`, `argument-kind`) with `parse_comma_list`.
- **Dependencies**: Base `options` framework.
- **Integration role**: Enables hierarchical option gating (parent/child flags) used throughout `winapi_check` and submodules.
- **Risks**: Dense option tree; defaults strongly affect output volume/false-positive profile.

### `sources/gaming/wine/tools/winapi/winapi_documentation.pm`
- **Purpose**: Validates API documentation blocks against spec/module/ordinal reality and style rules.
- **Important symbols/config**: `check_documentation`, `report_documentation`; regex for `* Name (MODULE.ordinal)` lines; comment width/indent stats.
- **Dependencies**: `winapi`, `modules`, `options`, `output`, `nativeapi`.
- **Integration role**: Called per function from local checks; contributes global documentation statistics.
- **Risks**: Format matching is strict and regex-based; special-case kludges (`krnl386 -> kernel`, extension handling) can miss edge cases.

### `sources/gaming/wine/tools/winapi/winapi_extract`
- **Purpose**: Extraction/reporting tool for implementation status, stubs, pseudo-stubs, struct info, and winetest metadata generation.
- **Important symbols/config**: `documentation_specifications`, `statements_pseudo_stub`, `output_function`, stub-statistics aggregation, winetest `.pm` generation.
- **Dependencies**: `c_parser`, `winapi_function`, optional `winapi` metadata (when implemented/stub/winetest modes enabled).
- **Integration role**: Produces derived artifacts/reports from parsed source+spec state.
- **Risks**: Pseudo-stub detection is text heuristic (`FIXME...stub`), so classification can drift. Multiple modes share parsing path, increasing coupling.

### `sources/gaming/wine/tools/winapi/winapi_extract_options.pm`
- **Purpose**: Option definitions for `winapi_extract`.
- **Important symbols/config**: Flags for `implemented`, `pseudo-implemented`, `stub-statistics`, `winetest`, `headers`, `struct`.
- **Dependencies**: Base `options`.
- **Integration role**: Controls which extraction/report pipeline sections execute.
- **Risks**: Parent-linked options can be non-obvious (`pseudo-implemented` under `implemented`, etc.).

### `sources/gaming/wine/tools/winapi/winapi_function.pm`
- **Purpose**: Enriched function model (extends `function`) that maps parsed C functions to winapi spec metadata.
- **Important symbols/config**: Module/external/ordinal resolvers (`module16/32`, `external_name16/32`, `ordinal16/32`), calling-convention mapping, `return_kind*`, `argument_kinds*`.
- **Dependencies**: Lazy imports `modules` + `winapi`; uses file path to filter allowed modules.
- **Integration role**: Core bridge object passed through local/global/documentation checks and extract flows.
- **Risks**: Uses concatenated `" & "` multi-values; partial ambiguity when same internal appears in multiple modules/files.

### `sources/gaming/wine/tools/winapi/winapi_global.pm`
- **Purpose**: Cross-module/global checks and final reporting.
- **Important symbols/config**: `check_modules` (declared-not-implemented, unused forbidden types), `check_all_modules` (include-unused + global reports).
- **Dependencies**: `winapi`, `modules`, `nativeapi`, `options`, `output`.
- **Integration role**: End-of-run aggregator invoked by `winapi_check` when global mode is on.
- **Risks**: Depends on “complete module” determination; incomplete scan sets can suppress/shift findings.

### `sources/gaming/wine/tools/winapi/winapi_local.pm`
- **Purpose**: Per-function/per-file semantic checks (types, calling conventions, argument kinds/count, debug format, cross-calls).
- **Important symbols/config**: `_check_function`, `_check_statements`, `check_file`; Win16/Win32 branch logic and segmented/shared checks.
- **Dependencies**: `winapi`, `nativeapi`, `options`, `output`.
- **Integration role**: Main rule engine called by `winapi_check` during function traversal.
- **Risks**: Heavy heuristics/kludges; sensitive to parsing quality. Contains a suspicious call typo `allow_type_in_module($argument_types[$n],, $module)` (likely defect).

### `sources/gaming/wine/tools/winapi/winapi_module_user.pm`
- **Purpose**: USER-message metadata table (`WM_*`) and helpers for expected result/wParam/lParam type-kind inference.
- **Important symbols/config**: Large `%message` map; `_get_kind` classifier; `get_message_*` accessors; internal parsers for `windowsx.h`/`winuser.h` consistency scripts.
- **Dependencies**: `c_parser`, `output`, `config`.
- **Integration role**: Supports message-related validation logic and potential table regeneration checks.
- **Risks**: Manually curated map with many blank/approximate entries; `is_user_function` is effectively stubbed (no explicit return behavior).

### `sources/gaming/wine/tools/winapi/winapi_parser.pm`
- **Purpose**: Custom C-ish parser that extracts functions/types/comments/preprocessor directives for winapi tools.
- **Important symbols/config**: `parse_c_file` callback API; calling-convention regex set; comment stripping; function signature parsing; typedef parsing.
- **Dependencies**: `output`, `options`.
- **Integration role**: Fundamental parser used by `winapi_check`; parallel but separate from `c_parser` used by other tools.
- **Risks**: Regex parser, not full C parser; known skips/limitations for complex declarations/macros; potential silent misses.

### `sources/gaming/wine/tools/winapi/winapi_test`
- **Purpose**: Generates Wine tests for structure size/alignment/field layout from headers and `tests.dat`.
- **Important symbols/config**: `_find_align_kind_size` kludge table, 32/64-bit dual-pass parse, pack-stack handling (`pshpack*/poppack`), `output_*` codegen helpers.
- **Dependencies**: `c_parser`, `tests`, `type`, `util::replace_file`, config/test metadata.
- **Integration role**: Produces `generated.c` test files under test dirs; validates ABI/layout assumptions.
- **Risks**: Many hardcoded size/alignment heuristics and special cases; can diverge from compiler/platform behavior.

### `sources/gaming/wine/tools/winapi/winapi_test_options.pm`
- **Purpose**: CLI options for `winapi_test`.
- **Important symbols/config**: Minimal flags (`progress`, `pack`, debug/help/verbose).
- **Dependencies**: Base `options`.
- **Integration role**: Enables/disables packing test generation path.
- **Risks**: Narrow scope is low risk; behavior mostly dictated by `pack` default-on.

