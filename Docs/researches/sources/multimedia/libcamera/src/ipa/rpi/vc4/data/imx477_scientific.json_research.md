# Research: sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx477_scientific.json

Source group: `group-025424-1e8a7f9688af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx462.json`
- **Purpose:** Full ISP tuning profile for IMX462 on VC4 (`version: 2.0`, `target: bcm2835`) with vendor/SKU metadata (`Innomaker`, `CAM-MIPI462RAW`).
- **Important symbols/config:** Standard `rpi.*` chain (`black_level`, `lux`, `noise`, `geq`, `awb`, `agc`, `alsc`, `contrast`, `ccm`, `sharpen`). Notable values: `black_level=3840` (lower than common 4096), AGC gain ceiling 8x, strong ALSC tables (multi-CT `Cr/Cb` + luminance LUT), no HDR/AF blocks.
- **Dependencies:** Consumed by Raspberry Pi IPA modules matching each `rpi.<algo>` key; correctness depends on expected array shapes (e.g., AGC curves, CCM triplets, ALSC grid dimensions).
- **Integration role:** Baseline color-camera tuning emphasizing AWB/ALSC/CCM calibration; used as a static sensor-specific parameter set for auto algorithms.
- **Risks:** Large hand-tuned matrices are error-prone; any table length mismatch or CT ordering issue can destabilize AWB/ALSC interpolation. No HDR/AF means feature coverage depends on sensor stack elsewhere.
- **Study notes:** Good reference for a “classic” non-HDR/non-AF profile with dense ALSC calibration and vendor-tagged metadata.

### FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx477.json`
- **Purpose:** Main IMX477 color tuning profile with multi-channel exposure behavior and HDR support.
- **Important symbols/config:** Adds `rpi.nn.awb` block (`enabled: false`, `enable_nn: 1`), AGC has 3 `channels` (base, `base_ev=0.125`, `base_ev=1.5`), `rpi.hdr.MultiExposureUnmerged` (`cadence [1,2]`, `short/long` channel mapping).
- **Dependencies:** IPA AWB + optional NN-AWB path, AGC multi-channel support, HDR pipeline expecting channel IDs.
- **Integration role:** Feature-rich IMX477 profile for exposure bracketing and advanced control paths while keeping classical AWB active.
- **Risks:** Multi-channel AGC/HDR coupling can misbehave if channel ordering changes; duplicated AWB/NN-AWB curves can drift if one is updated without the other.
- **Study notes:** Use as the IMX477 “full capability” baseline; compare against `_v1`, `_noir`, `_scientific` for intentional feature reductions.

### FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx477_noir.json`
- **Purpose:** IMX477 NoIR variant tuned for IR-sensitive optics/spectral response.
- **Important symbols/config:** AWB reduced to `{ "bayes": 0 }` (effectively disables Bayesian AWB model behavior), keeps AGC 3-channel structure, ALSC/contrast/CCM/HDR retained.
- **Dependencies:** Same AGC/ALSC/CCM/HDR modules as color variant, but AWB behavior is intentionally constrained.
- **Integration role:** Reuses most IMX477 exposure/lens/shading tuning while adapting color handling for NoIR use cases.
- **Risks:** Retaining CCM/ALSC from color-like calibrations with altered IR response can produce chroma bias in mixed spectra; AWB minimal config increases dependence on downstream handling.
- **Study notes:** Key delta from `imx477.json` is AWB policy, not exposure or HDR structure.

### FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx477_scientific.json`
- **Purpose:** IMX477 profile biased toward scientific/measurement workflows.
- **Important symbols/config:** `contrast.ce_enable=0`; custom dense gamma curve (more controlled tonal mapping), AWB has explicit `coarse_step: 0.1`, AGC is single-channel (not 3-channel), no ALSC/HDR/AF blocks.
- **Dependencies:** Classical AWB/AGC/CCM path only; deliberately reduced dependence on enhancement blocks.
- **Integration role:** Minimizes ISP “look” processing and dynamic feature complexity for reproducibility.
- **Risks:** Without ALSC/HDR, edge shading/high-dynamic scenes rely on raw sensor behavior; any pipeline expecting HDR/AF entries must handle absence gracefully.
- **Study notes:** This file is the clearest “less aesthetic, more deterministic” profile in the set.

### FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx477_v1.json`
- **Purpose:** Legacy/earlier IMX477 tuning variant.
- **Important symbols/config:** Single-channel AGC, standard AWB/ALSC/CCM, no HDR block, `rpi.sharpen` is empty object (uses algorithm defaults).
- **Dependencies:** Standard `rpi.*` modules; behavior may differ from newer profile due to missing multi-channel AGC and HDR metadata.
- **Integration role:** Compatibility profile for older behavior/tuning lineage.
- **Risks:** Divergence from newer `imx477.json` can cause inconsistent exposure behavior across devices if file selection is incorrect.
- **Study notes:** Practical diff target when auditing regressions introduced by multi-channel AGC/HDR adoption.

### FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx519.json`
- **Purpose:** IMX519 color tuning profile with strong lens shading correction and conventional auto controls.
- **Important symbols/config:** Distinct lux reference (`reference_shutter_speed=13841`, `reference_gain=2.0`), AWB up to ~7900K, AGC long mode starts at 1000us, dense ALSC tables with higher gain magnitudes, `sharpen` empty.
- **Dependencies:** Standard VC4 IPA modules; heavy reliance on ALSC table fidelity.
- **Integration role:** Sensor-specific replacement profile for the same algorithm stack; preserves familiar AGC/AWB interfaces.
- **Risks:** Large ALSC gains and sigma terms are sensitive to lens/module variation; porting between modules can over/under-correct vignetting/chroma.
- **Study notes:** Good example where lens shading dominates file size and likely tuning impact.

### FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx708.json`
- **Purpose:** IMX708 color profile with autofocus and HDR support.
- **Important symbols/config:** Includes `rpi.nn.awb` (disabled), AGC 3 channels plus temporal controls (`startup_frames`, `convergence_frames`, `speed`), `rpi.af` (range/speed/PDAF parameters), HDR `MultiExposureUnmerged`.
- **Dependencies:** AWB/NN-AWB, AGC multi-channel timing behavior, AF module with PDAF support, HDR merger.
- **Integration role:** Complete modern profile for camera modules needing AF + HDR + advanced AGC behavior.
- **Risks:** AF stability is sensitive to `pdaf_gain`, `squelch`, and map calibration; mis-tuned AGC speed can cause flicker/pumping.
- **Study notes:** Use as reference for how AF and HDR are encoded in VC4 JSON profiles.

### FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx708_noir.json`
- **Purpose:** IMX708 NoIR variant with AF/HDR preserved.
- **Important symbols/config:** AWB keeps full structure but `bayes: 0`; AF mostly matches color profile but `check_for_ir: true` (important NoIR adaptation); AGC/ALSC/HDR similar to color variant.
- **Dependencies:** Same AF/HDR/AGC modules as `imx708.json`, plus IR-check path in AF logic.
- **Integration role:** NoIR-specific adaptation that keeps full feature set while adjusting color/AF assumptions for IR-rich scenes.
- **Risks:** File contains a standout CCM entry with `ct: 55792` (likely outlier/typo); this can skew interpolation if not filtered.
- **Study notes:** Primary deltas vs color file are AWB Bayesian disable + AF IR check; verify CCM CT list integrity before retuning.

### FILE: `sources/multimedia/libcamera/src/ipa/rpi/vc4/data/imx708_wide.json`
- **Purpose:** IMX708 wide-lens tuning variant with AF/HDR.
- **Important symbols/config:** Different lux reference and AWB `ct_curve`; AGC 3-channel with same timing knobs; AF map/ranges differ significantly (`macro max 32.0`, larger `max_slew`, stronger `pdaf_gain` magnitude), ALSC/CCM retuned for wide optics.
- **Dependencies:** Same module set as IMX708 color, but AF and ALSC dependencies are more lens-specific.
- **Integration role:** Specialized profile for wide module geometry and focus travel.
- **Risks:** Using this on non-wide hardware will likely break focus distance mapping and shading correction; AF aggressiveness can hunt if actuator characteristics differ.
- **Study notes:** Best example of how one sensor family forks by optics (AF map + ALSC + CCM), not by core algorithm set.

