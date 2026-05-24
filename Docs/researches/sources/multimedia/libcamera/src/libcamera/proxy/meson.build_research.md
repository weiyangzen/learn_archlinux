# Research: sources/multimedia/libcamera/src/libcamera/proxy/meson.build

Source group: `group-025454-402cbd8d59c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/src/libcamera/proxy/meson.build`

### Purpose
Defines Meson build logic to auto-generate C++ IPA proxy source files (`{name}_ipa_proxy.cpp`) from each entry in `ipa_mojoms`, then include those generated files in `libcamera_internal_sources`.

### Important symbols / configuration
- `ipa_mojoms`: iterable of mojom descriptors; each element is expected to expose:
  - `mojom['name']`: logical pipeline/module name used in target/output naming.
  - `mojom['mojom']`: input mojom file path.
- `custom_target(...)`: creates one generation target per mojom input.
- Output naming:
  - target name: `"{name}_proxy_cpp"`
  - file: `"{name}_ipa_proxy.cpp"`
- `command` invokes:
  - `mojom_generator generate`
  - generator flavor: `-g libcamera`
  - template/bytecode path: `--bytecode_path <mojom_templates_dir>`
  - proxy mode: `--libcamera_generate_proxy_cpp`
  - output path: `--libcamera_output_path=@OUTPUT@`
  - input path: `'./' + '@INPUT@'`
- `depends : mojom_templates`: ensures template assets are ready before generation.
- `env : py_build_env`: runs generator with a specific Python build environment.
- `libcamera_internal_sources += proxy`: wires generated outputs into internal library compilation.

### Dependencies
- Build-time tools/vars: `mojom_generator`, `mojom_templates`, `mojom_templates_dir`, `py_build_env`.
- Meson features: `foreach`, `custom_target`, substitution tokens (`@INPUT@`, `@OUTPUT@`).
- Data contract: shape/content of `ipa_mojoms` must match expected keys.

### Integration role
Acts as a bridge between interface definitions (mojom) and compiled libcamera internals by generating proxy translation units automatically. This centralizes codegen in the build system and keeps generated files synchronized with mojom specs.

### Risks
- Missing or malformed `ipa_mojoms` entries (missing `name`/`mojom`) break generation.
- Generator/template version skew can emit incompatible C++.
- Path handling (`'./' + '@INPUT@'`) may be sensitive to working-directory assumptions.
- Generated source collisions possible if two entries share the same `name`.
- Python env/tooling drift in `py_build_env` can cause non-reproducible build failures.

### Study notes
- Trace where `ipa_mojoms` is defined to understand full generation matrix.
- Inspect sibling Meson files for analogous IPA codegen (headers, stubs, bytecode) to map full pipeline.
- Confirm whether generated files are excluded from source control and regenerated per build.
- If debugging build breaks, first verify `mojom_generator` invocation and template directory resolution.

