# Research: sources/multimedia/libcamera/src/libcamera/pipeline/rpi/meson.build

Source group: `group-025443-b04e9d04919d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/meson.build`

### Purpose
Defines Raspberry Pi pipeline subdirectory inclusion logic in Meson, so only `pipelines` entries targeting `rpi/...` are built here.

### Important Symbols / Configuration
- `subdir('common')`
  - Always includes shared RPi pipeline build logic from `common`.
- `foreach pipeline : pipelines`
  - Iterates a `pipelines` list provided by an outer Meson scope.
- `pipeline = pipeline.split('/')`
  - Interprets each entry as a path-like token list.
- Guard:
  - `if pipeline.length() < 2 or pipeline[0] != 'rpi'`
  - Skips malformed entries and non-RPi pipelines.
- `subdir(pipeline[1])`
  - Includes the RPi-specific subpipeline directory (second path component).

### Dependencies
- Relies on external definition of `pipelines` (not declared in this file).
- Requires Meson subdirs to exist:
  - `common`
  - Each selected `pipeline[1]` under this directory.
- Depends on Meson language semantics for list/string ops and `subdir()` evaluation.

### Integration Role
Acts as a filter/dispatcher layer inside libcamera’s RPi pipeline build tree:
- Centralizes common RPi build setup.
- Dynamically activates only relevant RPi pipeline variants from a broader `pipelines` list.

### Risks
- Assumes `pipelines` entries are slash-delimited and at least `rpi/<name>`.
- Only uses the second segment (`pipeline[1]`): deeper paths (`rpi/foo/bar`) are truncated, which may be intentional but can hide layout mismatches.
- Missing subdir for a selected `pipeline[1]` will fail configuration.

### Study Notes
- Trace where `pipelines` is populated to understand all possible values and expected schema.
- Check sibling Meson files for similar filtering patterns (other vendors/platforms) to confirm consistency.
- Verify whether multi-level pipeline paths are used anywhere; this file currently ignores segments beyond index 1.

