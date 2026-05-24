# Research: sources/multimedia/libcamera/utils/tuning/raspberrypi_alsc_only.py

Source group: `group-025507-98e6a8e1c5a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/utils/tuning/README.rst`
- **Purpose:** Minimal top-level orientation for `utils/tuning`; states tools are work-in-progress and points users to mailing list when unsure.
- **Important symbols/configuration:** Only concrete setup is Python virtualenv creation and `pip3 install -r requirements.txt`.
- **Dependencies:** Indirectly depends on `requirements.txt`; no code-level dependencies.
- **Integration role:** Entry-point documentation for contributors/users before running tuning scripts.
- **Risks:** Documentation gap is explicit (`.. todo:: Write documentation`), so workflow/CLI behavior is under-documented and likely tribal knowledge.
- **Study notes:** Next research should inspect actual CLI interfaces in tuning scripts and `libtuning` package usage, since README does not document them.

### `sources/multimedia/libcamera/utils/tuning/config-example.yaml`
- **Purpose:** Example tuning configuration for shared/general algorithm options (ALSC, AWB, Macbeth toggles, optional black level).
- **Important symbols/configuration:**  
  - `general.disable` and `general.plot` lists imply feature gating/debug plotting toggles.  
  - `general.alsc`: `do_alsc_colour`, `luminance_strength`.  
  - `general.awb.algorithm`: `grey` or `bayes`; Bayesian mode supports `priors` keyed by `lux`, `ct`, `probability`.  
  - `general.awb.AwbMode`: named mode ranges (`lo`/`hi`) for CT constraints.  
  - `general.macbeth.small/show` flags.
- **Dependencies:** YAML parser consumers (likely `YamlParser` in tuning pipeline); semantic dependency on AWB/ALSC modules that interpret these keys.
- **Integration role:** Serves as baseline/seed config for tuning runs and likely template for board/sensor-specific configs.
- **Risks:**  
  - Typo in comment (“staring point”) hints low editorial rigor.  
  - Example `priors` are simplistic (`[2000,13000]` flat probabilities), potentially poor real-world initialization if copied blindly.  
  - Commented `AwbCustom` has suspicious `hi: 1300` (lower than `lo: 2000`), likely typo if uncommented.
- **Study notes:** Validate exact key schema against parser/module code to confirm required vs optional fields and default behavior.

### `sources/multimedia/libcamera/utils/tuning/raspberrypi_alsc_only.py`
- **Purpose:** Minimal executable tuning script for Raspberry Pi that runs only ALSC tuning.
- **Important symbols/configuration:**  
  - `lt.Tuner('Raspberry Pi (ALSC only)')`  
  - `tuner.add(ALSC)` and `tuner.set_output_order([ALSC])` enforce single-module pipeline.  
  - Input/output adapters: `RaspberryPiParser`, `RaspberryPiOutput`.
- **Dependencies:** `libtuning`, `libtuning.parsers`, `libtuning.generators`, and local `raspberrypi.alsc.ALSC`; standard `sys`.
- **Integration role:** Specialized narrow pipeline variant, useful for isolating ALSC generation independent of full multi-module tuning.
- **Risks:** No local logging/error handling; behavior and validation are fully delegated to `libtuning` internals.
- **Study notes:** Compare with full Raspberry Pi tuner (if present) to understand what metadata/modules are omitted and when this script is intended.

### `sources/multimedia/libcamera/utils/tuning/requirements.txt`
- **Purpose:** Python dependency manifest for tuning utilities.
- **Important symbols/configuration:** Unpinned package names: `coloredlogs`, `matplotlib`, `numpy`, `opencv-python`, `py3exiv2`, `pyyaml`, `rawpy`, `scikit-learn`, `scipy`.
- **Dependencies:** Covers logging, plotting, numeric/scientific processing, image IO/RAW handling, metadata, YAML parsing, and ML/statistics support.
- **Integration role:** Shared runtime base for scripts like `rkisp1.py` and other tuning tools.
- **Risks:** No version pinning/constraints can cause reproducibility drift and breakage across environments/time.
- **Study notes:** Identify whether project has lockfile/CI constraints elsewhere; if not, reproducibility improvements are a likely maintenance need.

### `sources/multimedia/libcamera/utils/tuning/rkisp1.py`
- **Purpose:** Main tuning pipeline script for the rkisp1 ISP, composing multiple tuning modules and static blocks.
- **Important symbols/configuration:**  
  - Logging: `coloredlogs.install(level=logging.INFO, fmt='%(name)s %(levelname)s %(message)s')`.  
  - Dynamic modules: `AGCRkISP1`, `AWBRkISP1`, `CCMRkISP1`, `LSCRkISP1`, `LuxRkISP1` with `debug=[lt.Debug.Plot]`.  
  - Static modules: `BlackLevelCorrection`, `ColorProcessing`, `Compress`, `Filter`, `GammaOutCorrection(gamma=2.2)`, `WideDynamicRange` constraints.  
  - LSC tuning parameters: `sector_shape=(17,17)`, linear gradients with `Remainder.DistributeFront`, `Mean` averaging, `MedianBlur(3)` smoothing.  
  - Explicit output order places `lux` before `awb` (Bayesian AWB dependency) and `compress` last (parameterized by others).
- **Dependencies:** `libtuning` core plus module namespaces (`agc`, `awb`, `ccm`, `lsc`, `lux`, `static`), YAML parser/output generator, `coloredlogs`, `logging`, `sys`.
- **Integration role:** Concrete ISP-specific orchestrator translating parsed YAML inputs into ordered tuned output via `YamlOutput`.
- **Risks:**  
  - Hardcoded algorithm constants (gamma, WDR thresholds, LSC sector params) may be sensor/platform-sensitive.  
  - Heavy default plotting/debug can impact runtime/headless environments.  
  - Correctness depends on module-order constraints; accidental reordering could silently degrade tuning quality.
- **Study notes:** Audit each rkisp1 module’s expected config keys and output schema; verify how `StaticModule` parameters merge with generated tuning results.

