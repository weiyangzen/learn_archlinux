# Research: sources/graphics/vulkan-loader/tests/corpus/config_with_unordered_layer_location.json

Source group: `group-021937-c7c4a462bd65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-loader/tests/corpus/VkLayer_complex_file.json`
- **Purpose:** High-complexity layer manifest fixture for loader tests/fuzzing; explicitly mirrors a real Linux Khronos validation layer manifest to exercise JSON parsing paths not covered by generated minimal fixtures.
- **Important symbols/configuration:** `file_format_version=1.2.0`; top-level `layer` block for `VK_LAYER_KHRONOS_validation`; rich nested structures in `features.presets` and `features.settings`; extensive `dependence` conditions (`ALL`/`ANY`), platform gating, ranges, defaults, hidden/advanced views, env-linked settings (`VK_LAYER_*` keys).
- **Dependencies:** Implies loader support for layer-manifest schema v1.2, cJSON handling for deep arrays/objects, and Vulkan validation feature identifiers/extensions.
- **Integration role:** Corpus input for parser robustness/regression tests; validates behavior with realistic extension lists, entrypoints, feature toggles, and conditional settings.
- **Risks:** Parser bugs around heterogeneous value types (`BOOL`, `FLAGS`, `LIST`, `INT`), deep nesting, optional fields, platform-specific branches, and typo-tolerant text fields (description strings include misspellings, useful for “don’t validate prose” behavior).
- **Study notes:** Good reference for expected “real-world” manifest shape; especially useful for testing dependency resolution and preset-to-setting mapping logic.

## `sources/graphics/vulkan-loader/tests/corpus/config.json`
- **Purpose:** Primary test config fixture for loader settings parsing, layer-control behavior, and ICD declaration handling.
- **Important symbols/configuration:** `settings_array` with two entries; first entry includes `app_keys`, `stderr_log` as **array**, `log_locations`, and per-layer controls (`auto`/`on`/`off` with `treat_as_implicit_manifest`); top-level `layers` defines three layer records (including composite-style `component_layers`); `ICD.library_path` points to 32-bit dummy ELF.
- **Dependencies:** Settings parser must accept both global settings and explicit layer metadata; tests rely on dummy test binaries under `tests/framework/data/binaries`.
- **Integration role:** Baseline corpus case for validating end-to-end config ingestion (app-key matching, layer enable policy, environment-gated layers, ICD selection metadata).
- **Risks:** Ambiguity if parser expects scalar `stderr_log`; possible edge behavior with self-referential `component_layers`; path assumptions can break outside test harness layout.
- **Study notes:** Serves as canonical “normal + varied” config fixture; compare against other corpus variants to isolate architecture/path-order effects.

## `sources/graphics/vulkan-loader/tests/corpus/config_with_other_arch.json`
- **Purpose:** Variant of `config.json` targeting architecture-sensitive ICD handling.
- **Important symbols/configuration:** Same structure as baseline, but `ICD.library_path` switches to `libdummy_library_elf_64.so` (vs 32-bit in baseline).
- **Dependencies:** Loader/test harness must evaluate compatible-architecture ICD filtering or selection logic.
- **Integration role:** Differential corpus input to ensure config parser and downstream ICD logic handle alternate binary architecture metadata paths correctly.
- **Risks:** If tests run in mismatched runtime arch assumptions, expected outcomes may differ; false negatives possible when architecture checks are stubbed/mocked.
- **Study notes:** Best analyzed alongside `config.json`; minimal diff makes it ideal for pinpointing arch-related behavior changes.

## `sources/graphics/vulkan-loader/tests/corpus/config_with_unordered_layer_location.json`
- **Purpose:** Fixture focused on layer location ordering semantics, especially nonstandard control value handling.
- **Important symbols/configuration:** `settings_array[0].layers` includes one normal `control: "auto"` and one `control: "unordered_layer_location"`; `stderr_log` here is a **string path** (`/tmp/stderr.log`), unlike array form in other fixtures.
- **Dependencies:** Parser must handle type variation for logging config and tolerate/custom-handle unusual `control` tokens.
- **Integration role:** Negative/edge-case corpus for validating ordering-sensitive layer resolution and robustness to schema-flexible logging fields.
- **Risks:** Potential strict-schema rejection (`stderr_log` type mismatch, unknown `control` enum) if parser is not intentionally permissive; could expose inconsistent behavior across code paths.
- **Study notes:** Valuable for fuzz-style compatibility testing: same broad schema, but strategically altered field forms to trigger edge logic.

