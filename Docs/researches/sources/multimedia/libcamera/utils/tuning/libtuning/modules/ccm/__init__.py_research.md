# Research: sources/multimedia/libcamera/utils/tuning/libtuning/modules/ccm/__init__.py

Source group: `group-025513-804d694a3384`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/utils/tuning/libtuning/modules/ccm/__init__.py`

**Purpose**
- Package export surface for CCM tuning modules.
- Re-exports the base `CCM` class and platform-specific `CCMRkISP1`.

**Important symbols/configuration**
- `CCM` imported from `libtuning.modules.ccm.ccm`.
- `CCMRkISP1` imported from `libtuning.modules.ccm.rkisp1`.
- No runtime logic or config handling.

**Dependencies**
- Internal package structure under `libtuning.modules.ccm`.

**Integration role**
- Enables consumers to import CCM modules directly from the package namespace.
- Supports modular tuning backend selection (generic vs rkisp1-specific wrapper).

**Risks**
- Minimal; mostly import-path breakage risk if module layout changes.

**Study notes**
- This file is intentionally thin; behavior is defined in `ccm.py` and `rkisp1.py`.

---

## `sources/multimedia/libcamera/utils/tuning/libtuning/modules/ccm/ccm.py`

**Purpose**
- Defines the base CCM tuning module implementation and calibration flow.

**Important symbols/configuration**
- `class CCM(Module)`:
  - `type = 'ccm'`
  - `hr_name = 'CCM (Base)'`
  - `out_name = 'GenericCCM'`
- `__init__(self, debug: list)` stores debug options.
- `do_calibration(self, images)`:
  - Filters to images containing Macbeth chart data: `img.macbeth is not None`.
  - Placeholder for LSC interaction: `cal_cr_list`, `cal_cb_list` currently `None`.
  - Calls `ccm(imgs, cal_cr_list, cal_cb_list)` from `libtuning.ctt_ccm`.
  - On `ArithmeticError`, logs failure and returns `None`.

**Dependencies**
- Inherits `Module` from `..module`.
- Uses `libtuning.ctt_ccm.ccm` algorithm function.
- Uses Python `logging`.

**Integration role**
- Central calibration routine reused by concrete ISP/module wrappers.
- Bridges image inputs to algorithm output (`ccms`) with basic error handling.

**Risks**
- Silent degradation path: returns `None` after arithmetic failure; downstream must handle it.
- Uses only Macbeth-tagged images; insufficient/invalid chart data can break calibration quality.
- LSC compensation is TODO, so calibration may ignore lens shading effects.
- `debug` is stored but not used here, implying possible incomplete diagnostics path.

**Study notes**
- Validate expected shape/type of `ccms` in downstream consumers.
- Check how `Module` expects `type/hr_name/out_name` and method contracts.
- Follow `libtuning.ctt_ccm.ccm` for numerical assumptions and failure modes.

---

## `sources/multimedia/libcamera/utils/tuning/libtuning/modules/ccm/rkisp1.py`

**Purpose**
- Implements rkisp1-targeted CCM module by specializing base `CCM` metadata and pipeline hooks.

**Important symbols/configuration**
- `class CCMRkISP1(CCM)`:
  - `hr_name = 'Crosstalk Correction (RkISP1)'`
  - `out_name = 'Ccm'`
- `validate_config(...) -> True`: explicitly ignores config requirements.
- `process(config, images, outputs) -> dict`:
  - Calls `self.do_calibration(images)`.
  - Returns `{'ccms': ccms}`.

**Dependencies**
- Depends entirely on base class `CCM` for calibration logic.
- No direct use of `outputs` parameter in current implementation.

**Integration role**
- Adapter from generic CCM calibration to rkisp1 output contract (`out_name` + `ccms` key).
- Provides module interface points likely expected by tuning framework (`validate_config`, `process`).

**Risks**
- `validate_config` always true can mask misconfiguration.
- `process` ignores incoming `outputs`; potential missed dependency chaining.
- If base calibration returns `None`, output still includes `ccms: None`; caller must defend against this.

**Study notes**
- Confirm rkisp1 pipeline expects `output['ccms']` and how `None` is handled.
- Compare with other ISP module implementations for config validation strictness and output merging patterns.

