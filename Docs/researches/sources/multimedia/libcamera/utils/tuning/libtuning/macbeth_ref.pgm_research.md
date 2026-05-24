# Research: sources/multimedia/libcamera/utils/tuning/libtuning/macbeth_ref.pgm

Source group: `group-025508-2776968f5db3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/__init__.py`
- **Purpose:** Package aggregator; re-exports symbols from `utils`, `libtuning`, `image`, `macbeth`, `average`, `gradient`, `smoothing`.
- **Important symbols/config:** Wildcard exports (`from ... import *`) define package surface implicitly.
- **Dependencies:** Internal modules only.
- **Integration role:** Lets callers import `libtuning` once and access most framework APIs.
- **Risks/study notes:** Star imports can hide name collisions and make API boundaries harder to track.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/average.py`
- **Purpose:** Duck-typed abstraction over averaging strategies.
- **Important symbols/config:** `Average.average()` abstract method; `Mean.average()` uses `np.mean`.
- **Dependencies:** `numpy`.
- **Integration role:** Strategy object for components that want interchangeable averaging behavior.
- **Risks/study notes:** Only one concrete strategy exists here; extension point is simple but currently minimal.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/ctt_awb.py`
- **Purpose:** Generates AWB CT curve and transverse bounds from Macbeth grey patches, with optional ALSC correction and plotting.
- **Important symbols/config:** `awb(...)`, `get_alsc_patches(...)`; hatspace/dehatspace transforms; quadratic fit (`np.polyfit`); nearest-point optimization (`scipy.optimize.fmin`); monotonic CT cleanup; minimum transverse clamp (`0.01`).
- **Dependencies:** `numpy`, `scipy`, `matplotlib`, `bisect`, internal `Image`.
- **Integration role:** Produces AWB tuning outputs (`ct_curve`, `transverse_pos/neg`) consumed by broader tuning pipeline; `get_alsc_patches` is reused by CCM path.
- **Risks/study notes:** Numerical stability around `1-r_hat-b_hat`; assumes valid/ordered calibration CT keys; typo/comments indicate legacy evolution; heavy logging and optional plotting useful for diagnostics.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/ctt_ccm.py`
- **Purpose:** Computes color correction matrices per color temperature using Macbeth data, ALSC compensation, AWB normalization, least-squares init, then LAB-space optimization.
- **Important symbols/config:** `ccm(...)`, `do_ccm(...)`, `guess(...)`, `transform_and_evaluate(...)`, `sumde(...)`, `deltae(...)`; mode globals `matrix_selection_types`, `typenum`, `test_patches`.
- **Dependencies:** `numpy`, `scipy.optimize.minimize`, internal `ctt_colors`, `ctt_awb.get_alsc_patches`, `utils.visualise_macbeth_chart`.
- **Integration role:** Key CCM calibration stage; outputs sorted `[{ct, ccm}]` entries for generator/output formatter.
- **Risks/study notes:** Global mode state can create hidden coupling; optimization can be sensitive to initial data quality; singular fit guard (`det < 0.001`) hard-fails; many comments indicate mixed experimental/production logic.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/ctt_colors.py`
- **Purpose:** RGB→LAB conversion utility.
- **Important symbols/config:** `RGB_to_LAB(RGB)` with D65/2° reference white constants.
- **Dependencies:** Pure Python math operations.
- **Integration role:** Objective metric space for CCM optimization (`deltaE`-style distance).
- **Risks/study notes:** Assumes input scaling conventions used by caller; no vectorization or validation.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/ctt_ransac.py`
- **Purpose:** Builds normalized Macbeth geometry used by locator workflow.
- **Important symbols/config:** `scale=2`; `get_square_verts(c_err, scale)`; `get_square_centres(...)`; chart dimensions/border constants.
- **Dependencies:** `numpy`.
- **Integration role:** Supplies reference square vertices/centers for homography voting in Macbeth detection.
- **Risks/study notes:** Geometry is hard-coded to a specific chart layout; changing `scale`/`c_err` affects locator robustness.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/gradient.py`
- **Purpose:** Gradient abstraction for distributing pixels across sectors and value mapping.
- **Important symbols/config:** Base `Gradient`; concrete `Linear(remainder=lt.Remainder.Float)`; remainder policies `Float`, `DistributeFront`, `DistributeBack`.
- **Dependencies:** `libtuning` enums, `math`, `numbers.Number`.
- **Integration role:** Reusable policy object likely for ALSC sector partitioning or similar tuning grids.
- **Risks/study notes:** Type hints say `list` but code expects numeric scalars; remainder behavior differs by mode and may surprise callers.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/image.py`
- **Purpose:** Loads DNG image data plus EXIF metadata into a tuning-friendly container.
- **Important symbols/config:** `Image` fields (`w/h`, `sigbits`, `blacklevel_16`, `channels`, `color/lux/lsc_only`); `_load_metadata_exif()`, `_read_image_dng()`, `get_patches(...)`.
- **Dependencies:** `pyexiv2`, `rawpy`, `numpy`, `pathlib`, internal enums in `libtuning`.
- **Integration role:** Canonical image object passed through locate-macbeth, AWB, CCM, and module processing.
- **Risks/study notes:** Strong dependence on specific EXIF tags/IFD layout; external libs must be present; saturation heuristic (`patch[-5]`) is hard-coded.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/libtuning.py`
- **Purpose:** Core tuning framework orchestration (CLI args, module lifecycle, config parse, image loading, output generation).
- **Important symbols/config:** Enums `Color`, `Debug`, `Remainder`; `Param` helper; `Tuner` class with `add`, parser/formatter setters, `_validate_settings`, `_prepare_output_order`, `run`.
- **Dependencies:** `argparse`, logging, internal `utils`, module ecosystem via `lt.modules`.
- **Integration role:** Entry-point infrastructure tying modules + parser + formatter into one tuning run.
- **Risks/study notes:** `Param.get_value()` appears to ignore provided optional config values (returns default when not required); output-order validation is strict one-module-per-type.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/macbeth.py`
- **Purpose:** Detects Macbeth chart, estimates confidence, and extracts patch coordinates for later color/tuning steps.
- **Important symbols/config:** `MacbethError`; `get_macbeth_chart(...)`; `find_macbeth(...)`; `locate_macbeth(...)`; thresholds (`cor_thresh=0.6`, “good” at `0.75`), clustering (`AgglomerativeClustering`), sub-selection search strategy.
- **Dependencies:** `opencv-python`, `numpy`, `sklearn`, `warnings`, filesystem path utilities, `ctt_ransac`, `Image`.
- **Integration role:** Gatekeeper for non-LSC image usability; populates `image.macbeth` and patch centers required by AWB/CCM.
- **Risks/study notes:** Heuristic-heavy and sensitive to lighting/occlusion; many tunable constants; coordinate transforms across subwindows are complex and worth targeted tests.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/macbeth_ref.pgm`
- **Purpose:** Static reference grayscale Macbeth chart used for correlation scoring during detection.
- **Important symbols/config:** PGM header (`P5`, `120x80`, max value `255`) plus binary pixel payload.
- **Dependencies:** Loaded by OpenCV in `find_macbeth`.
- **Integration role:** Baseline template for confidence computation in locator.
- **Risks/study notes:** Binary asset integrity is critical; accidental text editing/corruption will break detection quality.

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/smoothing.py`
- **Purpose:** Duck-typed wrapper over OpenCV smoothing operations.
- **Important symbols/config:** `Smoothing.smoothing()` abstract; `MedianBlur(ksize)` implementation.
- **Dependencies:** `cv2`.
- **Integration role:** Strategy abstraction for preprocessing steps needing pluggable smoothing.
- **Risks/study notes:** Converts to `float32` then back to `float64`; caller should ensure kernel size validity (odd, >1 for median blur).

## FILE: `sources/multimedia/libcamera/utils/tuning/libtuning/utils.py`
- **Purpose:** Shared utilities for module lookup, image discovery/parsing/loading, Macbeth visualization.
- **Important symbols/config:** `get_module_by_type_name`; `_list_image_files`; `_parse_image_filename`; `load_images(...)`; `visualise_macbeth_chart(...)`.
- **Dependencies:** `cv2`, `numpy`, `Path/os/re`, internal `Image`, `locate_macbeth`.
- **Integration role:** Main ingestion path from input directory into validated `Image` objects used by `Tuner.run`.
- **Risks/study notes:** `_validate_images()` is a stub (always true); filename parsing conventions are strict and drive metadata; visualization routine uses nested Python loops (slow but offline-tuning acceptable).

