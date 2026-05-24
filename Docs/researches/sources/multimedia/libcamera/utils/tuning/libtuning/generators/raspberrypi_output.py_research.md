# Research: sources/multimedia/libcamera/utils/tuning/libtuning/generators/raspberrypi_output.py

Source group: `group-025509-643668573f88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/utils/tuning/libtuning/generators/__init__.py`
- **Purpose**: Package export surface for generator backends.
- **Important symbols/config**: Re-exports `RaspberryPiOutput` and `YamlOutput`.
- **Dependencies**: Internal imports from `libtuning.generators.raspberrypi_output` and `.yaml_output`.
- **Integration role**: Lets callers import generator implementations from the package root (`libtuning.generators`), acting as a lightweight registry-by-import.
- **Risks**: Import-time failures in either backend break package import; no fallback handling.
- **Study notes**: This file defines the public generator choices currently available in this module set.

---

### `sources/multimedia/libcamera/utils/tuning/libtuning/generators/generator.py`
- **Purpose**: Abstract base contract for output generators that serialize tuning dicts.
- **Important symbols/config**: `Generator.write(output_path: Path, output_dict: dict, output_order: list)` raises `NotImplementedError`.
- **Dependencies**: `pathlib.Path` for output path typing.
- **Integration role**: Shared interface used by concrete generators (`RaspberryPiOutput`, `YamlOutput`), enabling interchangeable output formats.
- **Risks**: No formal `abc` enforcement beyond runtime exception; subclasses can diverge in behavior/validation.
- **Study notes**: Core polymorphic seam; upstream code likely depends on calling `.write(...)` uniformly.

---

### `sources/multimedia/libcamera/utils/tuning/libtuning/generators/raspberrypi_output.py`
- **Purpose**: Emits tuning output in Raspberry Pi JSON v2 style with custom pretty-print rules.
- **Important symbols/config**:
  - `Encoder(json.JSONEncoder)`: custom recursive formatter.
  - `Encoder.custom_elems`: per-key row widths (`table`, `ccm`, `gamma_curve`, etc.) for tabular formatting.
  - `Encoder.hard_break = 120`: line wrap threshold for flat numeric lists.
  - `RaspberryPiOutput._pretty_print(...)`: validates required top-level fields and `version >= 2.0`.
  - `RaspberryPiOutput.write(...)`: constructs:
    - `version: 2.0`
    - `target: "bcm2835"`
    - `algorithms: [{module.out_name: output_dict[module]}, ...]`
- **Dependencies**: `json`, `textwrap`, `pathlib.Path`, and local `Generator`.
- **Integration role**: Backend for Pi-specific tuning artifact generation, mapping module-ordered outputs into Pi’s expected schema.
- **Risks**:
  - `output_dict[module]` direct indexing can raise `KeyError` if `output_order` and dict diverge.
  - Hardcoded `target` and `version` reduce portability.
  - Uses raw `open(..., 'w')` without explicit encoding.
  - Formatter behavior depends on key names matching `custom_elems`.
- **Study notes**: `iterencode` returns full encoded string (nonstandard but valid for `json.dumps` usage here). Formatting is intentionally human-readable, not canonical JSON minified output.

---

### `sources/multimedia/libcamera/utils/tuning/libtuning/generators/yaml_output.py`
- **Purpose**: Emits tuning output in YAML (`%YAML 1.1`, `version: 1`) with custom manual serialization.
- **Important symbols/config**:
  - `YamlOutput._stringify_number_list`: inline numeric list with wrap at `line_wrap = 80`.
  - `YamlOutput._stringify_list`: recursively serializes lists; tracks whether all elements are numeric.
  - `YamlOutput._stringify_dict`: recursively serializes dicts and nested structures.
  - `YamlOutput.write(...)`:
    - fixed header (`%YAML 1.1`, `---`, `version: 1`, `algorithms:`)
    - writes one algorithm block per `module` in `output_order`
    - skips missing modules in `output_dict`
    - validates each module output is a `dict`; logs error otherwise.
- **Dependencies**: `numbers.Number`, `pathlib.Path`, `logging`, local `Generator`.
- **Integration role**: Generic/text-friendly tuning output backend; preserves module ordering and emits structured YAML without external YAML library dependency.
- **Risks**:
  - Hand-rolled serializer may miss YAML edge cases (escaping, special scalars, booleans/null semantics, unicode edge behavior).
  - Mixed-type/complex nested data may not round-trip as robustly as with a real YAML emitter.
  - Typoed variable names (`listt`, `dictt`) are harmless but reduce readability.
- **Study notes**: Design favors predictable formatting and reduced dependencies over full YAML spec compliance; explicit `encoding='utf-8'` is a small robustness advantage versus the JSON writer.

