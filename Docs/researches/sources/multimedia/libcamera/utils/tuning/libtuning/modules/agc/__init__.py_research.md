# Research: sources/multimedia/libcamera/utils/tuning/libtuning/modules/agc/__init__.py

Source group: `group-025511-efad414b82b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/modules/agc/__init__.py`

- **Purpose**: Package entrypoint for AGC tuning modules; exposes the base AGC class and rkisp1-specific implementation.
- **Important symbols/configuration**: Re-exports `AGC` and `AGCRkISP1` via import side effects.
- **Dependencies**: Internal package modules `libtuning.modules.agc.agc` and `libtuning.modules.agc.rkisp1`.
- **Integration role**: Enables cleaner external imports from `libtuning.modules.agc` without requiring callers to know submodule filenames.
- **Risks**: Minimal; mostly organizational. Import-time failures in either submodule would break package import.
- **Study notes**: This file defines public surface area for the AGC module family.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/modules/agc/agc.py`

- **Purpose**: Defines AGC base module type for libtuning, intended to be subclassed by pipeline-specific AGC implementations.
- **Important symbols/configuration**:
- `class AGC(Module)`: base class.
- Class metadata: `type = 'agc'`, `hr_name = 'AGC (Base)'`, `out_name = 'GenericAGC'`.
- `__init__(debug: list)`: stores debug options in `self.debug`.
- **Dependencies**:
- Inherits from `Module` (`from ..module import Module`).
- Imports `libtuning as lt` but does not use it in this file.
- **Integration role**: Provides shared identity/metadata and constructor contract (`debug`) for AGC modules used by tuning pipeline orchestration.
- **Risks**:
- Base class has no behavior beyond storing debug config; correctness depends entirely on subclasses.
- `lt` import appears unused (possible lint/maintenance noise).
- **Study notes**: `# \todo` indicates planned expansion (sector shapes like LSC), so current base is intentionally thin.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/modules/agc/rkisp1.py`

- **Purpose**: rkisp1-specific AGC tuning module generating static AE-related tuning blocks.
- **Important symbols/configuration**:
- `class AGCRkISP1(AGC)` with metadata `hr_name = 'AGC (RkISP1)'`, `out_name = 'Agc'`.
- `validate_config(...) -> True`: explicitly ignores config validation.
- `_generate_metering_modes()`: emits 3 metering profiles (`MeteringCentreWeighted`, `MeteringSpot`, `MeteringMatrix`) using 25-element weight grids.
- `_generate_exposure_modes()`: defines `ExposureNormal` and `ExposureShort` exposure/gain curves.
- `_generate_constraint_modes()`: defines `ConstraintNormal` and `ConstraintHighlight` quantile/yTarget constraints.
- `_generate_y_target()`: returns constant `0.5` (despite type hint `-> list`).
- `process(...)`: assembles output keys `AeMeteringMode`, `AeExposureMode`, `AeConstraintMode`, `relativeLuminanceTarget`.
- **Dependencies**:
- Inherits AGC behavior from `.agc`.
- Imports `libtuning as lt`, unused in current implementation.
- Relies on broader module interface contract (`process`, `validate_config`) from parent framework.
- **Integration role**: Produces AGC tuning dictionary consumed by downstream serialization/output stages for rkisp1 pipeline.
- **Risks**:
- No config validation can hide misconfiguration.
- Hard-coded constants may not generalize across sensors/scenes.
- `_generate_y_target` return type mismatch (`float` vs annotated `list`) can mislead static analysis/readers.
- `debug` path is TODO and currently unused, reducing observability during tuning.
- **Study notes**: This module is a template-like static generator; likely first target for sensor-specific parameterization and debug hooks.

