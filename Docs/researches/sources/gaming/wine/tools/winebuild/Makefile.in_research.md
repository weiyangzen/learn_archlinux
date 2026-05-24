# Research: sources/gaming/wine/tools/winebuild/Makefile.in

Source group: `group-020500-8e681d607f46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/tools/winebuild/Makefile.in`
- **Purpose:** Build definition for the `winebuild` host tool.
- **Important symbols/config:** `PROGRAMS = winebuild`; `SOURCES` lists core compilation units (`import.c`, `main.c`, `parser.c`, `relay.c`, `res16.c`, `res32.c`, `spec16.c`, `spec32.c`, `utils.c`) plus manpage template; `INSTALL_DEV = $(PROGRAMS)` marks it as a developer-installed tool.
- **Dependencies:** Relies on Wine’s build system conventions for `Makefile.in` variable expansion and rules.
- **Integration role:** Defines the composition boundary of `winebuild`; this file is the top-level map of functional modules.
- **Risks:** Source list drift (missing/extra files) can silently desync build outputs and documentation packaging.
- **Study notes:** Use this as the module index before deep-diving individual `.c` units.

### `sources/gaming/wine/tools/winebuild/build.h`
- **Purpose:** Central interface/header for all `winebuild` modules: data model, flags, globals, and cross-module function contracts.
- **Important symbols/config:** `ORDDEF`, `DLLSPEC`, `exports`, `apiset` structures; `ORD_TYPE`/`SPEC_TYPE` enums; argument typing (`enum arg_type`); export flags (`FLAG_*`); PE constants (`IMAGE_FILE_*`, `IMAGE_DLLCHARACTERISTICS_*`, subsystem IDs).
- **Dependencies:** Includes `../tools.h` for shared utility types (`array`, `strarray`, target helpers) and pulls in target abstraction (`struct target target`, `target_alias`).
- **Integration role:** Defines the ABI between parser/import/resource/spec emission modules; global state declared here is mutated across `main.c`, `parser.c`, `import.c`, and emitters.
- **Risks:** Heavy global mutable state increases coupling and order-dependence; flag semantics span many modules, so inconsistent flag handling can produce malformed exports/imports.
- **Study notes:** Treat this as the schema reference; most code paths are transformations over `DLLSPEC` plus target-specific output helpers.

### `sources/gaming/wine/tools/winebuild/import.c`
- **Purpose:** Import resolution and import-library/thunk generation for Wine modules.
- **Important symbols/config:** `struct import`, `struct import_func`; global import lists (`dll_imports`, `dll_delayed`); undefined symbol tracking (`undef_symbols`, `extra_ld_symbols`, `ext_link_imports`); prefixes `__wine$func$`/`__wine$ord$`; delayed import helper use (`__delayLoadHelper2`).
- **Dependencies:** Uses `nm`/`ld`/`as`/`ar`/`dlltool`/`windres`-adjacent toolchain commands via helper wrappers (`find_tool`, `spawn`, `get_*_command`); depends on `build.h` export model and target CPU selection.
- **Integration role:** Sits between parsed exports/spec data and final assembly/static/import-library artifacts; resolves unresolved references, builds import tables/thunks, and emits platform-specific glue.
- **Risks:** Tool output parsing (`nm -u`) is text-format sensitive; many architecture-specific `assert(0)` branches mean unsupported CPU paths fail hard; delayed import/runtime thunk logic is complex and fragile if calling conventions drift.
- **Study notes:** Trace pipeline in this order: `read_undef_symbols` → `resolve_imports` → `output_imports`/`output_import_lib`; compare PE vs non-PE branches carefully.

### `sources/gaming/wine/tools/winebuild/main.c`
- **Purpose:** CLI entrypoint and mode dispatcher for `winebuild`.
- **Important symbols/config:** Execution modes (`MODE_DLL`, `MODE_EXE`, `MODE_DEF`, `MODE_IMPLIB`, `MODE_STATICLIB`, `MODE_BUILTIN`, `MODE_FIXUP_CTORS`, `MODE_RESOURCES`); option parsing in `option_callback`; default entry selection in `get_default_entry_point`.
- **Dependencies:** Consumes parser/import/resource/spec emit functions from other modules; relies on `tools.h` option parsing and target helpers; external tool commands configured via `--as-cmd/--cc-cmd/--ld-cmd/--nm-cmd/--strip-cmd`.
- **Integration role:** Orchestrates entire build flow: parse options, configure `DLLSPEC`, load resources/spec, resolve imports (non-PE), then emit requested artifact.
- **Risks:** Strong reliance on global state (`main_spec`, flags) makes mode interactions subtle; some options are intentionally ignored for compatibility, which can surprise callers.
- **Study notes:** Start here to understand control flow and when each module is active; mode gating explains many “why is this code path unreachable” questions in other files.

### `sources/gaming/wine/tools/winebuild/parser.c`
- **Purpose:** Parser for `.spec` and `.def` inputs, producing normalized export tables in `DLLSPEC`.
- **Important symbols/config:** Tokenizer (`GetToken`, line continuation, per-format separators/comments); entry parsers (`parse_spec_ordinal`, `parse_spec_flags`, `parse_def_export`); export finalization (`assign_names`, `assign_ordinals`, `assign_exports`); API set parsing/storage helpers.
- **Dependencies:** Uses global target/cpu metadata and flag definitions from `build.h`; interacts with error/warning framework and `data_only` constraints from main configuration.
- **Integration role:** Converts textual interface definitions into structured entries consumed later by import/resource/spec generators.
- **Risks:** Grammar is permissive in places and order-sensitive; duplicate detection logic is critical for correctness; potential bug in API set prefix validation (`api-`/`ext-` check uses `&&`, making intended rejection effectively unreachable).
- **Study notes:** For behavior questions, follow parse → validate flags/types → assign names/ordinals; `.def` and `.spec` paths share output structures but differ significantly in accepted syntax/semantics.

### `sources/gaming/wine/tools/winebuild/relay.c`
- **Purpose:** Emits x86 relay/thunk assembly for 16↔32 transition support (Win16 interoperability).
- **Important symbols/config:** `BuildCallFrom16Core`, `BuildCallTo16Core`, `BuildRet16Func`, `output_asm_relays16`; hard-coded TEB/PEB offsets (`STACKOFFSET`, `GS_OFFSET`, `LDT_OFFSET`); PIC and unwind/CFI emission.
- **Dependencies:** Uses assembly output helpers from `build.h` and target configuration (`UsePIC`, `is_pe()` naming behavior).
- **Integration role:** Only needed for 16-bit compatibility layers (notably kernel-related paths); provides runtime bridge stubs referenced by generated spec code.
- **Risks:** Extremely architecture/ABI/offset sensitive; comments acknowledge structure-offset coupling (“fix this if x86_thread_data changes”); any calling convention or frame-layout drift can break runtime badly.
- **Study notes:** Treat as codegen of handwritten ABI contracts, not generic compiler output; verify against runtime structures whenever low-level Wine internals change.

### `sources/gaming/wine/tools/winebuild/res16.c`
- **Purpose:** Win16 `.res` ingestion and emission of NE-style resource directory/data.
- **Important symbols/config:** `string_id` (string vs numeric id), `resource`, `res_type`; tree builder `build_resource_tree`; outputs in asm (`output_res16_directory`, `output_res16_data`) and binary (`output_bin_res16_*`).
- **Dependencies:** Uses binary input-buffer helpers (`get_byte/get_word/get_dword`) and output helpers from shared infrastructure.
- **Integration role:** Supplies Win16 resource sections for `spec16` outputs and fake module generation paths.
- **Risks:** Trusts binary layout and sizes; malformed/truncated files trigger fatal errors; tree offsets/manual layout are easy to regress.
- **Study notes:** Resource model is 2-level (type→name), unlike Win32 3-level tree; sorting rules directly define on-disk directory order.

### `sources/gaming/wine/tools/winebuild/res32.c`
- **Purpose:** Win32 `.res` ingestion, normalization, and emission as PE resource tree or standalone `.res/.o`.
- **Important symbols/config:** 3-level tree types (`res_type`, `res_name`, `resource` with language/version); header validator `check_header`; duplicate handling `remove_duplicate_resources`; emitters `output_resources`, `output_bin_resources`, `output_res_o_file`.
- **Dependencies:** Uses endian-aware buffered IO helpers, target CPU selection for `windres` format, and tool spawning.
- **Integration role:** Feeds Win32 resource data into spec/module outputs and resource-only build mode.
- **Risks:** Binary parsing is strict and offset-sensitive; duplicate resolution keeps one version per type/name/lang and may hide input ambiguity; `format_res_string` uses lossy W→A conversion (diagnostic-only but limited readability).
- **Study notes:** Key distinction: asm output uses `.incbin` from source `.res` offsets, while binary output materializes a rebuilt resource blob.

### `sources/gaming/wine/tools/winebuild/spec16.c`
- **Purpose:** Generate 16-bit NE module structures, entry tables, relay stubs, and mixed 16/32 export glue.
- **Important symbols/config:** NE header/table emit (`output_module16`, `output_entry_table`, resident names), call bridge codegen (`output_call16_function`, `get_callfrom16_name`, `get_relay_name`), fake module path (`output_fake_module16`), optional relay block for `kernel`.
- **Dependencies:** Depends on parser-populated exports/resources, res16 emitters, relay generator (`output_asm_relays16`), and generic module/export/import emitters.
- **Integration role:** Core of Win16 artifact production; also synthesizes a paired Win32 spec (`add_16bit_exports`) to expose compatibility symbols.
- **Risks:** Manual NE layout and thunk code rely on strict offsets/calling conventions; argument marshaling for mixed-width types is complex; many legacy assumptions (x86-centric behaviors) can be brittle.
- **Study notes:** Read in this sequence: export classification (`is_function`) → NE structure emission → thunk generation → final wrapper (`output_spec16_file`) that composes all related emit stages.

