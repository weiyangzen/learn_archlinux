# Research: sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx477_scientific.json

Source group: `group-025416-f39ac4033293`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx477_noir.json`
- **Purpose**: Full PiSP tuning profile for IMX477 Noir, including multi-channel AGC/HDR behavior and lens/color corrections.
- **Key symbols/config**: `version: 2.0`, `target: "pisp"`, algorithm blocks for `black_level`, `lux`, `dpc`, `noise`, `geq`, `denoise` (normal/hdr/night), `agc.channels` (0 normal, 1 HDR short, 2 HDR long, 3 night), `alsc`, `contrast`, `ccm`, `sharpen`, `hdr`.
- **Notable behavior**: AWB block is minimal (`"bayes": 0`), while HDR is explicitly modeled with cadence/channel maps and a custom night tonemap.
- **Dependencies**: Consumed by RPi PiSP IPA modules implementing each `rpi.*` algorithm; requires channel-aware AGC/HDR support.
- **Integration role**: Sensor-specific “high-complexity” profile used when IMX477 Noir runs in standard/HDR/night pipelines.
- **Risks**: Large LUT-heavy sections (ALSC/AGC weights/tonemap) are fragile to manual edits; AGC channel constraints and HDR mapping must stay consistent or exposure fusion can break.
- **Study notes**: Validate how `"bayes": 0` in AWB is interpreted in PiSP codepath; compare channel 1/2 constraints with runtime HDR merge quality.

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx477_scientific.json`
- **Purpose**: IMX477 “scientific” profile tuned for controlled/measurement-style output rather than consumer rendering.
- **Key symbols/config**: AWB enabled with explicit priors/modes/`ct_curve`; `rpi.nn.awb` present but disabled; single-channel `agc`; `contrast.ce_enable: 0`; dense CCM curve from 2000K–8600K.
- **Notable behavior**: No `alsc`, no `hdr`, no `af`, no `cac`; denoise is single shared block (not split by normal/hdr/night).
- **Dependencies**: Relies on base PiSP algorithms only (AE/AWB/CCM/denoise/contrast), with no HDR-channel orchestration.
- **Integration role**: “Simplified/controlled” alternative IMX477 tuning where tone shaping is reduced and color response is carefully parameterized.
- **Risks**: Disabled contrast enhancement and absent HDR path may underperform in mixed lighting; dual AWB configs (`rpi.awb` + disabled `rpi.nn.awb`) can confuse maintainers.
- **Study notes**: Check selection conditions between `imx477_noir` and `imx477_scientific`; verify whether missing ALSC is intentional or inherited elsewhere.

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx519.json`
- **Purpose**: General PiSP tuning for IMX519 with strong lens-shading calibration and standard AE/AWB/CCM flow.
- **Key symbols/config**: `dpc` and `sharpen` blocks are empty objects; AWB Bayes model with short `ct_curve`; single-channel AGC; ALSC has large `Cr/Cb` tables (`luminance_strength: 0.5`); standard contrast gamma; CCM at 6 CT points.
- **Notable behavior**: No explicit `hdr` block and no `nn.awb`; denoise split by normal/hdr/night but values are identical across modes.
- **Dependencies**: Depends heavily on ALSC interpolation and standard AGC/AWB/CCM IPA modules.
- **Integration role**: Default IMX519 profile for non-HDR multi-channel pipelines.
- **Risks**: Empty algorithm objects rely on implementation defaults (can drift with code changes); very large calibration tables are difficult to review safely.
- **Study notes**: Confirm how empty `rpi.dpc`/`rpi.sharpen` are resolved at runtime; compare IMX519 vs IMX708 noise/geq slopes for sensor-noise modeling assumptions.

## `sources/multimedia/libcamera/src/ipa/rpi/pisp/data/imx708.json`
- **Purpose**: Feature-complete IMX708 profile covering standard imaging, HDR multi-exposure, autofocus, and chromatic aberration correction.
- **Key symbols/config**: Multi-channel `agc` (0 normal, 1 short HDR, 2 long HDR, 3 night), explicit `hdr` cadence/channel maps, `af` block (range/speed/PDAF tuning), `cac` LUTs, AWB + disabled `nn.awb`, ALSC/CCM/contrast/sharpen.
- **Notable behavior**: Night denoise differs (`sdn.deviation: 0.2`), indicating more aggressive night smoothing policy; includes both PDAF and CAC unlike other files in this group.
- **Dependencies**: Requires IPA support for HDR channel scheduling, AF actuator/PDAF handling, and CAC correction stages.
- **Integration role**: Primary advanced tuning for IMX708 in full camera feature stack (HDR/night/AF-enabled operation).
- **Risks**: Cross-feature coupling is high (AGC channels ↔ HDR cadence ↔ tonemap ↔ AF timing); tuning regressions can appear as mode-switch artifacts.
- **Study notes**: Trace runtime path that selects channels `1/2/3`; verify AF `map` units against driver lens position units and PDAF sign conventions (`pdaf_gain` negative).

