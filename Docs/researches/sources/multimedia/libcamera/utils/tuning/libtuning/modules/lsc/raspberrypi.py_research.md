# Research: sources/multimedia/libcamera/utils/tuning/libtuning/modules/lsc/raspberrypi.py

Source group: `group-025514-da312734ba84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/modules/lsc/__init__.py`
- **Purpose:** Package export surface for LSC-related tuning modules.
- **Important symbols:** Re-exports `LSC` (base), `ALSCRaspberryPi`, `LSCRkISP1` for external import via `libtuning.modules.lsc`.
- **Dependencies:** Pure intra-package imports from sibling modules.
- **Integration role:** Acts as module registry/entry point for consumers that import the package rather than individual files.
- **Risks:** Minimal; import-time failure if any submodule has runtime/import errors.
- **Study notes:** Useful place to check available LSC backends quickly.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/modules/lsc/lsc.py`
- **Purpose:** Base lens shading correction computation utilities shared by platform-specific modules.
- **Important symbols/configuration:**
  - Class metadata: `type='lsc'`, `hr_name`, `out_name`.
  - Constructor requires sector layout/behavior objects: `sector_shape`, x/y `Gradient`, `Average`, `Smoothing`, plus `debug`.
  - `_enumerate_lsc_images()` filters images by `image.lsc_only`.
  - `_get_grid()` partitions half-frame dimensions into sectors and computes per-sector averages.
  - `_lsc_single_channel()` computes correction table from sector means, blacklevel-corrects, optionally normalizes against green grid, smooths output.
- **Dependencies:** `Module` base class, `libtuning` types (`Image`, `Gradient`, etc.), NumPy.
- **Integration role:** Core numerical engine used by Raspberry Pi ALSC and rkisp1 LSC specializations.
- **Risks:**
  - Assumes input channel shape and `sector_shape` are consistent; no explicit bounds validation.
  - Uses `img_w/2`, `img_h/2` sector distribution assumption (Bayer half-resolution model); backend mismatch could skew grids.
  - Clamp to `0.1` avoids invalid inverse but can mask severe calibration issues.
- **Study notes:** `utils` import is currently unused here; smoothing/averaging strategy is fully injected, so behavior depends heavily on config wiring outside this file.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/modules/lsc/raspberrypi.py`
- **Purpose:** Raspberry Pi adaptive LSC (ALSC) tuning pipeline, including luminance/color table generation and sigma estimation.
- **Important symbols/configuration:**
  - Class metadata: `type='alsc'`, `out_name='rpi.alsc'`, `compatible=['raspberrypi']`.
  - Config params: `do_color`, `luminance_strength`; validation checks required keys and range warnings.
  - `_do_single_alsc()` builds green baseline table; optionally computes red/blue relative to green.
  - `_do_all_alsc()` aggregates per-image outputs, averages luminance LUT globally, averages color LUTs per color temperature.
  - `_calcSigma()` and `_get_sigma()` derive residual error metrics from adjacent CT tables.
  - `process()` emits final dict with `omega`, `n_iter`, LUTs, calibrations, and sigma fields; special handling when only one calibration image exists.
- **Dependencies:** Inherits `LSC`; uses `libtuning` color channel enums/params, NumPy, logging.
- **Integration role:** Produces Raspberry Pi-specific ALSC tuning output schema consumed downstream by RPi IPA/tuning pipeline.
- **Risks:**
  - Multiple `\todo` markers: debug path unimplemented, uncertain use of `luminance_strength` input, grayscale validation missing.
  - If config range invalid, silently defaults (`luminance_strength=0.5`) after warning.
  - Sigma fallback for single image is intentionally exaggerated/default-like and may over-correct.
- **Study notes:** Color path depends on enough CT diversity; with `do_color=False`, algorithm becomes luminance-only and sets `n_iter=0`.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/modules/lsc/rkisp1.py`
- **Purpose:** rkisp1-specific LSC table generation (non-adaptive), producing per-color-temperature channel tables in ISP-expected numeric range.
- **Important symbols/configuration:**
  - Class metadata: `out_name='LensShadingCorrection'`, `compatible=['rkisp1']`.
  - `validate_config()` always `True` (no module-specific config required).
  - `_do_single_lsc()` computes independent LSC for `R/GR/GB/B`.
  - `_do_all_lsc()` groups by CT, averages tables, maps gains from `(1..4)` to `(1024..4096)`, clips to `[1024,4095]`, rounds to int.
  - `process()` sets fixed `x-size`/`y-size` via linear gradient (currently hardcoded `8` sectors), returns `None` when no sets.
- **Dependencies:** Inherits `LSC`; uses `libtuning.gradient.Linear`, NumPy.
- **Integration role:** Emits rkisp1 lens shading configuration payload (`x-size`, `y-size`, `sets`) for downstream consumption.
- **Risks:**
  - Hardcoded size gradient and sector count (`8`) noted as TODO; may diverge from configured sector gradients.
  - Same missing grayscale/debug handling TODOs as RPi path.
  - Returning `None` on empty input may require caller-side null handling.
- **Study notes:** Unlike RPi ALSC, no green-relative color decomposition; each Bayer plane is corrected independently.

