# Research: sources/multimedia/libcamera/utils/tuning/libtuning/parsers/raspberrypi_parser.py

Source group: `group-025516-68fb3f3f4eaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/utils/tuning/libtuning/parsers/__init__.py`
- **Purpose:** Package surface for parser implementations; exposes concrete parser classes for import convenience.
- **Important symbols/configuration:** `RaspberryPiParser`, `YamlParser` re-exported at package level.
- **Dependencies:** `libtuning.parsers.raspberrypi_parser`, `libtuning.parsers.yaml_parser`.
- **Integration role:** Lets callers import parsers from `libtuning.parsers` without file-level knowledge.
- **Risks:** Minimal; import-time failure if either implementation module breaks.
- **Study notes:** Check where this package is imported to confirm expected public API shape.

### `sources/multimedia/libcamera/utils/tuning/libtuning/parsers/parser.py`
- **Purpose:** Abstract base contract for config parsers.
- **Important symbols/configuration:** `Parser.parse(config_file, modules) -> (dict, list)` with documented schema: config dict must include `'general'`, module-specific entries keyed by module, plus disable-list return.
- **Dependencies:** None besides Python runtime.
- **Integration role:** Defines behavioral contract shared by all parser backends.
- **Risks:** No enforcement beyond `NotImplementedError`; subclasses can silently violate schema (seen in YAML parser).
- **Study notes:** Treat docstring as canonical parser interface for compatibility checks.

### `sources/multimedia/libcamera/utils/tuning/libtuning/parsers/raspberrypi_parser.py`
- **Purpose:** Converts Raspberry Pi JSON tuning config format into libtuning’s internal config structure.
- **Important symbols/configuration:**  
  - `RaspberryPiParser.parse(...)` does full transform/validation.  
  - `_enumerate_rpi_modules(...)` maps `'rpi.<name>'` entries from `disable`/`plot` into module objects.  
  - `_valid_macbeth_option(...)` enforces `{"small": number, "show": number}` exactly.  
  - Handles special `blacklevel` rule (`-1` means ignore) and default `macbeth`.
- **Dependencies:** `json`, `numbers`, `libtuning.utils` (`get_module_by_typename` / `get_module_by_type_name`), module objects with `.name` and `.appendValue(...)`.
- **Integration role:** Main real parser implementation; bridges legacy RPi config semantics (`disable`, `plot`, global knobs) into module-driven libtuning model.
- **Risks:**  
  - Possible typo/inconsistency: uses both `utils.get_module_by_typename` and `utils.get_module_by_type_name`; one may be missing.  
  - Assumes keys `disable` and `plot` exist; can raise `KeyError` on sparse configs.  
  - Mutates loaded config in-place (`pop`), which is fine locally but makes flow brittle.  
  - `config.pop(module.name)` assumes JSON key naming matches module `.name`.
- **Study notes:** Verify actual `libtuning.utils` function names and module naming conventions first; this parser’s correctness depends on that mapping.

### `sources/multimedia/libcamera/utils/tuning/libtuning/parsers/yaml_parser.py`
- **Purpose:** YAML parser stub.
- **Important symbols/configuration:** `YamlParser.parse(...)` only `yaml.safe_load`s file and returns `(config, [])`.
- **Dependencies:** `yaml` (PyYAML), base `Parser`.
- **Integration role:** Placeholder backend for YAML format; currently bypasses normalization/validation expected by base contract docs.
- **Risks:**  
  - Contract drift: does not enforce `'general'` key, module pruning, or disable-module list behavior.  
  - Downstream consumers may fail if they rely on normalized structure.  
  - No schema/type checks.
- **Study notes:** Treat as incomplete implementation; compare call sites to see whether YAML path is experimental or unused.

