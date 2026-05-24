# Research: sources/multimedia/libcamera/src/libcamera/pipeline/virtual/data/virtual.yaml

Source group: `group-025453-c423c76ef8e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/data/meson.build`

**Purpose**
- Installs virtual pipeline data file as runtime sample configuration.

**Important symbols / configuration**
- `install_data('virtual.yaml', ...)`: packages the YAML file.
- `install_dir : pipeline_data_dir / 'virtual'`: places it under the virtual pipeline data directory defined upstream.
- `install_tag : 'runtime'`: marks it as runtime payload.
- `rename: 'virtual.yaml.example'`: installed filename is an example template, not the active config name.

**Dependencies**
- Relies on Meson and the parent-defined `pipeline_data_dir`.
- Depends on `virtual.yaml` being present in the same directory.

**Integration role**
- Connects source-tree virtual camera config template into installed runtime assets for the virtual pipeline.

**Risks**
- Rename to `.example` implies downstream tooling/users must copy/rename for activation; easy misconfiguration point.
- If `pipeline_data_dir` changes upstream, runtime lookup path can break.

**Study notes**
- Verify where the virtual pipeline loader searches for config filenames and whether it auto-loads `.example` or requires manual setup.

---

## FILE: `sources/multimedia/libcamera/src/libcamera/pipeline/virtual/data/virtual.yaml`

**Purpose**
- Defines sample virtual camera device entries and their capabilities for the virtual pipeline.

**Important symbols / configuration**
- Top-level keys: `"Virtual0"` … `"Virtual3"` (logical virtual camera names).
- Common fields used:
- `supported_formats`: list of mode objects (`width`, `height`, optional `frame_rates` list).
- `test_pattern`: `"lines"` or `"bars"`.
- `location`: `"CameraLocationFront"` / `"CameraLocationBack"` (enum-like string values).
- `model`: user-visible model string.
- Per-device variation:
- `Virtual0`: two resolutions with explicit frame-rate sets.
- `Virtual1`: one mode with 60 fps.
- `Virtual2`: one mode, no `frame_rates` specified.
- `Virtual3`: only `test_pattern` specified (minimal entry).

**Dependencies**
- Consumed by libcamera virtual pipeline YAML parser/schema (not shown here).
- Semantics depend on enum/string handling in pipeline code (`location`, `test_pattern`).

**Integration role**
- Acts as the canonical example input for constructing multiple virtual camera instances and advertised stream capabilities.

**Risks**
- Sparse entries (`Virtual3`) and missing optional fields (`Virtual2.frame_rates`) rely on parser defaults; behavior may differ across versions.
- String-valued enums are typo-sensitive and may fail silently if validation is weak.
- Capability declarations here directly affect what apps think the virtual camera supports.

**Study notes**
- Inspect parser/validator code for required vs optional keys, default frame rate behavior, and error handling.
- Confirm whether ordering and quoting of device keys matter for deterministic camera enumeration.

