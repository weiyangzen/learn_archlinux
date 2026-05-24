# Research: sources/input/librime/sample/tools/sample.schema.yaml

Source group: `group-022703-2026f8f72b1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/librime/sample/tools/CMakeLists.txt`
- **Purpose**: Builds a sample console executable and stages sample YAML config/schema files into the runtime output directory.
- **Important symbols/configuration**:
  - `EXECUTABLE_OUTPUT_PATH` set to `${PROJECT_BINARY_DIR}/bin`.
  - Target `sample_console` from `sample_console.cc`.
  - Links against `${sample_library}`, `${rime_library}`, `${rime_dict_library}`, `${rime_gears_library}`, `${rime_levers_library}`.
  - Copies `default.yaml` and `sample.schema.yaml` into the executable output path.
- **Dependencies**: Assumes parent CMake defines the linked library variables and `PROJECT_SOURCE_DIR` layout includes `tools/*.yaml`.
- **Integration role**: Ensures the demo binary and its required Rime configuration assets are colocated for execution.
- **Risks**:
  - Missing/undefined library variables will fail link.
  - Runtime behavior depends on copied YAMLs being present and compatible.
- **Study notes**: This file demonstrates the minimal packaging pattern: build + link + deploy schema/config assets.

## `sources/input/librime/sample/tools/default.yaml`
- **Purpose**: Provides global/default Rime runtime settings for the sample environment.
- **Important symbols/configuration**:
  - `schema_list` enables schema `sample`.
  - `switcher.hotkeys` includes `Control+grave`, `Control+Shift+grave`, `F4`.
  - `menu.page_size: 5`.
  - `punctuator.full_shape` / `half_shape` define punctuation mapping tables.
  - `key_binder.bindings` remaps paging/navigation keys during composition/menu.
  - `recognizer.patterns` regexes for `email`, `uppercase`, `url`.
  - `ascii_composer.switch_key` maps Shift/Ctrl behaviors (`inline_ascii`, `commit_text`, `noop`).
- **Dependencies**: Consumed by Rime core components (punctuator, key_binder, recognizer, ascii composer) and imported by schema preset usage.
- **Integration role**: Acts as shared preset/default behavior for input processing and symbol conversion across schemas.
- **Risks**:
  - Regex/keybinding mistakes can degrade input UX.
  - Large punctuation tables are easy to drift or misquote (escaping-heavy YAML).
- **Study notes**: Good reference for how Rime externalizes UX behavior into declarative config rather than code.

## `sources/input/librime/sample/tools/sample.schema.yaml`
- **Purpose**: Defines the sample Rime input schema (`schema_id: sample`) and its engine pipeline.
- **Important symbols/configuration**:
  - `schema` metadata: id/name/version/author/description.
  - `engine.processors`: `speller`, `punctuator`, `selector`, `navigator`, `express_editor`.
  - `engine.segmentors`: `abc_segmentor`, `punct_segmentor`, `fallback_segmentor`.
  - `engine.translators`: `punct_translator`, `trivial_translator`, `echo_translator`.
  - `speller.alphabet` is reverse alphabet order; delimiter includes space and apostrophe.
  - `punctuator.import_preset: default` pulls punctuation behavior from default config.
- **Dependencies**: Depends on built-in Rime modules named in processor/segmentor/translator lists and on `default` punctuator preset availability.
- **Integration role**: Schema-level composition of processing stages; binds default preset into a concrete, selectable IME schema.
- **Risks**:
  - Component name mismatch breaks schema loading.
  - Nonstandard speller alphabet may confuse expected typing behavior in demos/tests.
- **Study notes**: Shows core Rime design: schema file wires module pipeline declaratively.

## `sources/input/librime/sample/tools/sample_console.cc`
- **Purpose**: CLI demo app for driving librime sessions via simulated key sequences and printing commits/status/context.
- **Important symbols/configuration**:
  - Printing helpers: `print_status`, `print_composition`, `print_menu`, `print_context`, `print`.
  - Commands: `execute_special_command` supports `print schema list` and `select schema <id>`.
  - Notification callback: `on_message`.
  - Module list: `RIME_MODULE_LIST(sample_modules, "default", "sample")`.
  - Setup/init flow: `setup`, `set_notification_handler`, `initialize`, maintenance thread handling.
  - Input loop: reads line, trims CR/LF, handles `exit`, special commands, else `simulate_key_sequence`.
- **Dependencies**:
  - `rime_api.h` and dynamically provided `RimeApi` function table via `rime_get_api()`.
  - Runtime schema/config assets (`default.yaml`, `sample.schema.yaml`) staged by CMake.
  - C stdlib headers for I/O/string operations.
- **Integration role**: Acts as end-to-end harness for validating schema loading, key simulation, candidate/menu rendering, and schema switching.
- **Risks**:
  - Uses fixed buffer (`kMaxLength=99`): long input lines are truncated.
  - `%lu` with `RimeSessionId`/`size_t` assumes compatible type width.
  - Minimal error handling around schema selection and API call failures.
  - Output treats `preedit` bytewise; multi-byte UTF-8 cursor/selection visualization may be imperfect.
- **Study notes**:
  - Good starting point for API lifecycle study: setup → initialize/maintenance → create session → process keys → destroy/finalize.
  - Special commands illustrate separation between command channel and simulated key input path.

