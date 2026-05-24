# Research: sources/input/librime/tools/rime_table_decompiler.cc

Source group: `group-022714-00038f4bdfab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/librime/tools/CMakeLists.txt`
- **Purpose:** Builds CLI tooling binaries for Librime and installs deploy/maintenance tools.
- **Important symbols/config:** `EXECUTABLE_OUTPUT_PATH`, grouped deps in `rime_console_deps`, per-target `add_executable(...)`, `target_link_libraries(...)`, selective `install(...)`.
- **Dependencies:** Internal libs (`rime_library`, `rime_dict_library`, `rime_gears_library`, `rime_levers_library`, `rime_plugins_library`) and platform/build flags (`WIN32`, `BUILD_SHARED_LIBS`).
- **Integration role:** Defines toolchain entry points (`rime_console`, `rime_api_console`, `rime_deployer`, `rime_dict_manager`, `rime_patch`, optionally `rime_table_decompiler`) and copies minimal data assets into runtime `bin/`.
- **Risks:** Windows/shared build exclusion for `rime_table_decompiler` is explicit due to missing dict DLL exports; likely intentional limitation. In that block, `target_compile_definitions(rime_deployer PRIVATE RIME_IMPORTS)` appears copy-pasted and likely meant for `rime_table_decompiler`.
- **Study notes:** This file is the map of operational tooling; start here when tracing which executable uses which library layer.

### `sources/input/librime/tools/codepage.h`
- **Purpose:** Cross-platform helper to switch console output code page (UTF-8 by default).
- **Important symbols/config:** `SetConsoleOutputCodePage(...)`; Windows uses `GetConsoleOutputCP`/`SetConsoleOutputCP`, non-Windows stub returns `0`.
- **Dependencies:** `windows.h` on `_WIN32`; none on other platforms.
- **Integration role:** Included by all tool binaries to reduce mojibake risk for CJK output on Windows consoles.
- **Risks:** On non-Windows, function ignores requested code page; callers still store/restore return value, so behavior is effectively no-op by design.
- **Study notes:** Tiny portability shim; useful when reviewing encoding-related bug reports on Windows.

### `sources/input/librime/tools/line_editor.cc`
- **Purpose:** Implements interactive line input with raw-mode editing, history recall, and inline suggestions.
- **Important symbols/config:** `LineEditor::ReadLine`, `HandleEscapeSequence`, `RecallHistory`, `UpdateSuggestion`, `RefreshLine`; history cap `4096`; max input length from constructor.
- **Dependencies:** POSIX `termios`/`read`/`isatty` or Windows `_getch` + console cursor/color APIs.
- **Integration role:** Provides UX layer for `rime_api_console` command entry and key-sequence testing.
- **Risks:** `IsPrintable` is ASCII-oriented (`32..126`), so multibyte UTF-8 typing/editing is not handled as characters. ANSI cursor/color control assumptions may vary across terminals. Escape-sequence handling is limited to basic arrows.
- **Study notes:** Good example of RAII terminal-state guard (`TermiosGuard`); suggestion model is history-prefix completion only.

### `sources/input/librime/tools/line_editor.h`
- **Purpose:** Interface/state definition for the interactive editor.
- **Important symbols/config:** Private state (`history_`, `history_position_`, `browsing_history_`, `saved_line_`, `suggestion_`, `last_rendered_length_`).
- **Dependencies:** STL only (`string`, `vector`, `cstddef`).
- **Integration role:** Encapsulates terminal editing behavior so console clients avoid direct platform input handling.
- **Risks:** History kept in-memory only (no persistence), and no synchronization/threading guards (single-thread assumption).
- **Study notes:** Header shows clear contract: `ReadLine` returns `false` on EOF/interruption, simplifying caller loops.

### `sources/input/librime/tools/rime_api_console.cc`
- **Purpose:** API-level interactive console for driving Rime sessions and inspecting status/context/candidates.
- **Important symbols/config:** `print_*` helpers, `execute_special_command(...)`, notification callback `on_message(...)`, `ensure_session(...)`, reload flow via `goto reload`.
- **Dependencies:** C API (`rime_api.h`) plus local `line_editor` and `codepage`.
- **Integration role:** Exercises public API paths (session creation, schema switching, options, candidate operations, sync) and serves as debugging/diagnostic tool.
- **Risks:** Command parsing is simple string-prefix/`atoi`; invalid numeric inputs collapse to `0`. Index semantics differ between commands (`select candidate` uses `index-1`, delete commands do not), which is easy to misuse. Reload uses full finalize/reinitialize cycle; session lifecycle correctness depends on API guarantees.
- **Study notes:** Strong reference for “how to use Rime C API end-to-end,” including struct init/free and notification handling.

### `sources/input/librime/tools/rime_console.cc`
- **Purpose:** C++ engine-level console that parses key sequences, processes keys, and prints commits/composition.
- **Important symbols/config:** `RimeConsole` class, commit signal connection (`engine_->sink().connect`), `ProcessLine`, optional interactive mode `-i`.
- **Dependencies:** Core C++ Rime modules (`engine`, `context`, `schema`, `dict`, deployment tasks) and `codepage`.
- **Integration role:** Demonstrates direct use of internal C++ engine pipeline versus C API wrapper.
- **Risks:** In non-interactive mode, it force-commits remaining composition after each input line, which may differ from IME front-end behavior. Depends on module loading/deployment success at startup.
- **Study notes:** Useful for understanding internal object model (`Engine`, `Context`, `Composition`, `Menu`, `Page`) and candidate quality/debug output.

### `sources/input/librime/tools/rime_deployer.cc`
- **Purpose:** CLI for deployment workflows and schema/user config mutations.
- **Important symbols/config:** `--build`, `--compile`, `--add-schema`, `--set-active-schema`; helpers `add_schema`, `set_active_schema`, `setup_deployer`.
- **Dependencies:** Rime config/deployer/service/setup APIs and deployment task modules.
- **Integration role:** Operational utility to build workspace artifacts and patch common YAML settings outside GUI frontends.
- **Risks:** Writes directly to `default.custom.yaml` and `user.yaml`; malformed inputs can alter active schema state. Path argument shifting is manual and easy to misread when extending options.
- **Study notes:** Shows expected directory model (`user_data_dir`, `shared_data_dir`, `staging_dir`, `prebuilt_data_dir`) for deployments.

### `sources/input/librime/tools/rime_dict_manager.cc`
- **Purpose:** Manages user dictionaries (list/sync/backup/restore/export/import).
- **Important symbols/config:** options `-l/-s/-b/-r/-e/-i`; `UserDictManager`; runtime registration `registry.Register("userdb", new UserDbComponent<LevelDb>)`.
- **Dependencies:** Config/deployer/service plus dict backends (`LevelDb`, `UserDb`) and `user_dict_manager`.
- **Integration role:** Administrative interface for user lexicon lifecycle and sync operations.
- **Risks:** Relies on `installation.yaml` for `installation_id` and `sync_dir`; missing or inconsistent config may degrade sync semantics. Operations return simple success/fail without rich diagnostics.
- **Study notes:** Key file for tracing user dictionary persistence and transfer flows.

### `sources/input/librime/tools/rime_patch.cc`
- **Purpose:** Applies YAML patch fragments to a config key path via levers API.
- **Important symbols/config:** `apply_patch(config_id, key, yaml)`, module lookup `find_module("levers")`, `custom_settings_init/load/customize_item/save`.
- **Dependencies:** C API (`rime_api.h`) + levers API (`rime_levers_api.h`) and common headers.
- **Integration role:** Script-friendly low-level patch tool for config automation and CI-style customization.
- **Risks:** Accepts raw YAML from argv/stdin; malformed documents fail late. Depends on `levers` module presence; missing module aborts patching.
- **Study notes:** Good reference for dynamic module API acquisition and custom-settings lifecycle in C API context.

### `sources/input/librime/tools/rime_table_decompiler.cc`
- **Purpose:** Decompiles binary `.table.bin` dictionaries into text/YAML-like dictionary output.
- **Important symbols/config:** recursive traversal (`recursion`, `traversal`), output path inference `InferredOutputPath`, weight transform `exp(weight)`.
- **Dependencies:** `rime/dict/table.h`, STL streams/formatting, `codepage`.
- **Integration role:** Reverse-inspection and export utility for compiled table dictionaries.
- **Risks:** Traversal recursion hard-caps deep levels (`query->level() < 3`) with fallback access; may reflect format assumptions and could miss edge layouts if index structure changes. Full traversal can be expensive on large tables.
- **Study notes:** Helpful for understanding table index traversal mechanics and how entry weights are represented/log-scaled internally.

