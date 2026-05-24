# Research: sources/gaming/wine/tools/winapi/make_filter_options.pm

Source group: `group-020497-cdb3159d7429`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/tools/winapi/c_function.pm`
- **Purpose:** Lightweight container for parsed C function metadata (location, signature, body position/body text).
- **Important symbols/config:** `new`; dual setter/getters: `file`, `begin_line`, `begin_column`, `end_line`, `end_column`, `linkage`, `return_type`, `calling_convention`, `name`, `argument_types`, `argument_names`, `statements_*`.
- **Dependencies/integration:** Used by `c_parser.pm` via `CREATE_FUNCTION` callback to represent parsed declarations.
- **Risks/study notes:** No validation or defaults; consumers must tolerate undefined fields and enforce schema consistency.

## FILE: `sources/gaming/wine/tools/winapi/c_parser.pm`
- **Purpose:** Core regex-driven C parser for declarations, functions, variables, typedefs, preprocessor lines, and statement/function-call traversal.
- **Important symbols/config:** `parse_c_file`, `parse_c_declaration`, `parse_c_function`, `parse_c_variable`, `parse_c_typedef`, `parse_c_tuple`, `parse_c_statements`; callback hooks (`FOUND_*`); `$CALL_CONVENTION` regex; `CREATE_FUNCTION`/`CREATE_TYPE` factories.
- **Dependencies/integration:** Depends on `options`, `output`, `c_function`, `c_type`; central producer of structured parse events for winapi analysis tools.
- **Risks/study notes:** Many toolchain/Wine-specific “kludge” branches; parsing is heuristic, not grammar-based. Notable defects visible in snippet: `set_found_declaration_callback` writes `FOUND_DEClARATION` (typo), `parse_c_variable` contains an apparently unreachable fallback block after `last finished`, and conditional negation in `parse_c_file` uses regex syntax (`=~`) where assignment/intended transform is unclear.

## FILE: `sources/gaming/wine/tools/winapi/c_type.pm`
- **Purpose:** Type layout engine computing field alignments, offsets, and total size using callback-provided ABI facts.
- **Important symbols/config:** Callbacks `set_find_align_callback`, `set_find_kind_callback`, `set_find_size_callback`, `set_find_count_callback`; lazy recomputation via `DIRTY` and `_refresh`; nested `c_type_field` view class.
- **Dependencies/integration:** Consumed by parser/type-analysis flows to model typedef/struct data for packing/ABI checks.
- **Risks/study notes:** Relies entirely on external callbacks for correctness; complex bitfield/array handling is heuristic. Union behavior should be reviewed carefully (offset accumulation logic appears struct-like in loop).

## FILE: `sources/gaming/wine/tools/winapi/config.pm`
- **Purpose:** Path normalization/classification helpers and recursive file discovery utilities for Wine source trees.
- **Important symbols/config:** `file_normalize`, `file_absolutize`, `file_type`, `file_skip`, `files_filter`, `files_skip`, `file_directory`, `_get_files`, `get_*_files`.
- **Dependencies/integration:** Uses `setup` globals (`$current_dir`, `$wine_dir`, `$winapi_dir`) and `output` progress; foundational for module/test generators.
- **Risks/study notes:** Hardcoded directory heuristics (`dlls/include` focus, skip rules) can drift as tree layout changes.

## FILE: `sources/gaming/wine/tools/winapi/function.pm`
- **Purpose:** Another function metadata object (older/parallel model vs `c_function.pm`) with fields for docs, args, and statements.
- **Important symbols/config:** Accessors like `documentation`, `internal_name`, `argument_documentations`, etc.
- **Dependencies/integration:** Likely used by other winapi scripts expecting richer semantic metadata than raw parser output.
- **Risks/study notes:** Accessors use `\${$self->{...}}` pattern (double dereference), which is fragile and likely error-prone unless fields are always pre-initialized as scalar refs.

## FILE: `sources/gaming/wine/tools/winapi/make_filter`
- **Purpose:** Wrapper around `make` that normalizes/build-parses stderr/stdout and emits structured diagnostics/progress.
- **Important symbols/config:** Runs `$options->make` with passthrough args; consumes `make_parser::line`; formats messages with directory/file/line context.
- **Dependencies/integration:** Depends on `setup`, `config`, `output`, `make_filter_options`, `make_parser`; used as build log normalizer for tooling.
- **Risks/study notes:** Shell command construction is simple string concatenation; quoting/space robustness depends on option inputs.

## FILE: `sources/gaming/wine/tools/winapi/make_filter_options.pm`
- **Purpose:** CLI option definitions for `make_filter`.
- **Important symbols/config:** Options include `progress`, `make`, `pedantic`, plus common `debug/help/verbose`; parser for `make` uses `parse_value`.
- **Dependencies/integration:** Extends base `_options` framework from `options.pm`.
- **Risks/study notes:** Minimal surface; behavior depends heavily on shared `options.pm` semantics.

## FILE: `sources/gaming/wine/tools/winapi/make_parser.pm`
- **Purpose:** Stateful parser for build command lines and compiler/linker/make diagnostics.
- **Important symbols/config:** Global exported state `$directory/$tool/$file/$line/$message`; `command` dispatch (`gcc`, `ld`, `wmc`, `wrc`, etc.); `gcc_output`, `ld_output`, `make_output`.
- **Dependencies/integration:** Used directly by `make_filter`; depends on `setup`, `output`, `options`.
- **Risks/study notes:** Highly pattern-coupled to old tool output formats. Visible defects include suspicious condition `elsif($tool eq "ld"/)` and call to `parse_cd_output` while function defined as `cd_output`; review for runtime/syntax issues.

## FILE: `sources/gaming/wine/tools/winapi/modules.pm`
- **Purpose:** Builds module/spec-file mapping and validates directory-to-module usage constraints.
- **Important symbols/config:** Singleton `$modules`; `find_spec_files`, `read_spec_files`, `is_allowed_module_in_file`, `allowed_modules_in_file`, `complete_modules`, `global_report`.
- **Dependencies/integration:** Uses `config` discovery helpers and `options->directories`; central policy layer for “which module is valid in which path”.
- **Risks/study notes:** Contains hardcoded exceptions (e.g., `gdi32` subdirs), so maintenance burden rises with tree structure changes.

## FILE: `sources/gaming/wine/tools/winapi/msvcmaker`
- **Purpose:** Generates VC6-era `.dsp/.dsw` projects plus helper C files for building Wine/winetest in MSVC environments.
- **Important symbols/config:** Parses `Makefile.in`/`.spec`, builds `%modules`, emits via `_generate_dsp`, `_generate_wine_dsw`, `_generate_winetest_dsw`, `_generate_testlist_c`, `_generate_runtests_c`, `_generate_config_h`.
- **Dependencies/integration:** Heavy integration with `config`, `setup`, `util::replace_file`, `output`, `msvcmaker_options`; writes many tree files.
- **Risks/study notes:** Legacy assumptions are extensive (Win32 x86, VC6 format, custom kludges); parser for Makefile vars is partial and may miss modern constructs.

## FILE: `sources/gaming/wine/tools/winapi/msvcmaker_options.pm`
- **Purpose:** CLI options for `msvcmaker`.
- **Important symbols/config:** Toggles `wine`, `winetest`, `progress`, and standard debug/help/verbose.
- **Dependencies/integration:** Uses common `options` framework.
- **Risks/study notes:** Small and stable; main complexity is downstream in `msvcmaker`.

## FILE: `sources/gaming/wine/tools/winapi/nativeapi.dat`
- **Purpose:** Flat allowlist/catalog of native C runtime/system APIs used for checks.
- **Important symbols/config:** One symbol per line; consumed as function-name set.
- **Dependencies/integration:** Loaded by `nativeapi.pm`.
- **Risks/study notes:** Manual list quality matters (duplicates/omissions possible; e.g., `sin` appears twice in snippet).

## FILE: `sources/gaming/wine/tools/winapi/nativeapi.pm`
- **Purpose:** Builds runtime sets for native functions and conditional headers/functions/macros from `nativeapi.dat`, `configure.ac`, and `config.h.in`.
- **Important symbols/config:** Singleton `$nativeapi`; query methods `is_function`, `is_conditional`, `is_conditional_header`, `is_conditional_function`; `found_conditional`; `global_report`.
- **Dependencies/integration:** Depends on `config`, `setup`, `options`, `output`; provides policy data for portability/ifdef-related checks.
- **Risks/study notes:** Parser for `configure.ac` is regex/line-based and intentionally partial; can miss complex macro forms.

## FILE: `sources/gaming/wine/tools/winapi/options.pm`
- **Purpose:** Shared CLI framework (`_options`) with default/all/none toggling, short/long options, parser hooks, and file discovery utilities.
- **Important symbols/config:** `parse_comma_list`, `parse_value`; `_options->new`, `options_set`, `parse_files`, `AUTOLOAD`, `c_files/h_files/directories`.
- **Dependencies/integration:** Core dependency for many winapi scripts.
- **Risks/study notes:** Uses shell `find`/backticks for discovery (path quoting robustness and portability concerns); dynamic `AUTOLOAD` means typoed option members fail at runtime.

## FILE: `sources/gaming/wine/tools/winapi/output.pm`
- **Purpose:** Terminal output/progress abstraction with TTY-aware overwrite behavior and optional message prefixing.
- **Important symbols/config:** Singleton `$output`; `progress/lazy_progress/update_progress`, `show_progress/hide_progress`, `write`, `prefix`, `prefix_callback`.
- **Dependencies/integration:** Shared output layer used across tooling scripts.
- **Risks/study notes:** Backspace-based UI assumes tty semantics; behavior differs in non-tty/redirected logs.

## FILE: `sources/gaming/wine/tools/winapi/preprocessor.pm`
- **Purpose:** Tracks simplified preprocessor state (`defined`/`undefined`) and include/conditional callbacks while walking directives.
- **Important symbols/config:** `directive`, `begin_if`, `else_if`, `end_if`, `define`, `undefine`, `is_def/is_undef/is_unknown`.
- **Dependencies/integration:** Likely fed by parser passes to annotate conditional usage and headers.
- **Risks/study notes:** Expression parsing is deliberately shallow; complex `#if` arithmetic/macro logic is not fully modeled.

## FILE: `sources/gaming/wine/tools/winapi/setup.pm`
- **Purpose:** Environment bootstrap that derives `$wine_dir`, `$current_dir`, `$winapi_dir` from invocation path and cwd.
- **Important symbols/config:** Exported globals; dynamic `@INC` extension with winapi dir.
- **Dependencies/integration:** Required by front-end scripts (`make_filter`, `msvcmaker`, etc.) before other module loads.
- **Risks/study notes:** Strict assumption about running inside Wine tree; path heuristics can fail in unusual invocation contexts.

## FILE: `sources/gaming/wine/tools/winapi/tests.dat`
- **Purpose:** Declarative test manifest for WinAPI structure/packing validation across DLL test directories.
- **Important symbols/config:** Hierarchy markers `%%%` (test dir), `%%` (test name), `%` (section); sections like `description`, `header`, `include`, `type`; `!TYPE` disables/marks problematic types.
- **Dependencies/integration:** Parsed by `tests.pm`; used to drive packing/ABI test generation/checking logic.
- **Risks/study notes:** Large manual dataset with historical exceptions/FIXME tags; sync drift with headers is a recurring risk.

## FILE: `sources/gaming/wine/tools/winapi/tests.pm`
- **Purpose:** Loader/query API for `tests.dat`.
- **Important symbols/config:** Singleton `$tests`; `parse_tests_file`; query helpers `get_tests`, `get_test_dirs`, `get_sections`, `get_section`.
- **Dependencies/integration:** Uses `setup` path globals and `output`; consumed by tooling that enumerates packing/tests metadata.
- **Risks/study notes:** Parser is strict on marker syntax and exits on malformed lines; no schema validation beyond structure.

## FILE: `sources/gaming/wine/tools/winapi/type.pm`
- **Purpose:** Minimal placeholder type class with only `new`.
- **Important symbols/config:** `new` constructor.
- **Dependencies/integration:** Likely base/legacy compatibility artifact; richer type behavior lives in `c_type.pm`.
- **Risks/study notes:** No properties or methods beyond allocation; ensure callers use the intended class (`c_type`) where layout is needed.

## FILE: `sources/gaming/wine/tools/winapi/util.pm`
- **Purpose:** Generic file edit/replace/read helpers and set operations.
- **Important symbols/config:** `append_file`, `edit_file`, `read_file`, `replace_file`; `_compare_files` for idempotent replace; `normalize_set`, `is_subset`.
- **Dependencies/integration:** Used by generators like `msvcmaker` to avoid unnecessary rewrites.
- **Risks/study notes:** `replace_file` unlinks+renames without extra safety checks; acceptable for tooling but not crash-safe transactional I/O.

## FILE: `sources/gaming/wine/tools/winapi/win16.api`
- **Purpose:** Rule/config data describing Win16 API type categories per module (`%long`, `%ptr`, `%word`, `%str`, etc.).
- **Important symbols/config:** Module blocks `%%module`; category sections used to classify signatures and pointer/segment semantics.
- **Dependencies/integration:** Consumed by winapi analysis/generation tooling for Win16 conventions.
- **Risks/study notes:** Manual taxonomy with duplicates and legacy quirks; requires careful maintenance to stay aligned with spec/prototype changes.

