# Research: sources/multimedia/libcamera/src/ipa/rkisp1/data/uncalibrated.yaml

Source group: `group-025402-317d6047a710`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/src/ipa/rkisp1/data/imx219.yaml`
- Purpose: Sensor-specific RKISP1 IPA tuning for `imx219`; enables baseline AE/AWB and calibrated lens shading.
- Important symbols/config:
  - `version: 1`
  - Algorithms: `Agc`, `Awb`, `BlackLevelCorrection`, `LensShadingCorrection`
  - LSC grid sizing via `x-size`/`y-size` (8 entries of `0.0625`) and one `sets` entry at `ct: 5800`
  - Per-channel LSC tables: `r`, `gr`, `gb`, `b` (integer gain map values around 1024+)
- Dependencies/integration role: Consumed by RKISP1 IPA data loader; bound by sensor name (`imx219.yaml`) and used at runtime to feed corresponding IPA algorithm stages.
- Risks: Single-CT LSC set suggests weak illuminant coverage; bad table dimensions or bad per-channel balance can create color shading/vignetting artifacts.
- Study notes: Values appear normalized around `1024` (unity gain convention), with stronger corner boosts in red/blue typical of lens shading compensation.

## FILE: `sources/multimedia/libcamera/src/ipa/rkisp1/data/imx258.yaml`
- Purpose: Richer per-illuminant/per-resolution lens shading calibration for `imx258`.
- Important symbols/config:
  - `version: 1`
  - Algorithms: `Agc`, `Awb`, `BlackLevelCorrection`, `LensShadingCorrection`
  - Multiple LSC `sets` tagged with `ct` and `resolution: 4208x3120`
  - Commented illuminant labels (`A`, `D50`, `D65`, `D75`, `F11_TL84`, `F2_CWF`) indicate broad lighting coverage.
- Dependencies/integration role: IPA likely selects/interpolates set(s) by estimated color temperature and active mode resolution.
- Risks: Large static tables are error-prone to edit; mismatch between runtime mode and tuned resolution can degrade shading correction; sparse/non-monotonic CT coverage may cause transitions.
- Study notes: Compared with `imx219`, this file is much more production-grade for white-point-dependent shading behavior.

## FILE: `sources/multimedia/libcamera/src/ipa/rkisp1/data/meson.build`
- Purpose: Build-system declaration of RKISP1 IPA data files to install.
- Important symbols/config:
  - `conf_files = files([...])` includes sensor YAML set plus `uncalibrated.yaml`.
  - `install_data(..., install_dir : ipa_data_dir / 'rkisp1', install_tag : 'runtime')`
- Dependencies/integration role: Controls packaging/deployment; missing entry here means a YAML won’t be installed for runtime lookup.
- Risks: Drift between source files and `conf_files` list can cause runtime “missing tuning” behavior.
- Study notes: This file is the authoritative install manifest for this data directory.

## FILE: `sources/multimedia/libcamera/src/ipa/rkisp1/data/ov2685.yaml`
- Purpose: `ov2685` tuning, primarily LSC-focused with AE/AWB.
- Important symbols/config:
  - Algorithms shown: `Agc`, `Awb`, `LensShadingCorrection` (no `BlackLevelCorrection` shown in provided excerpt)
  - Multiple `sets` with both `ct` and `resolution: 800x600`
  - Illuminant-commented sets (`A`, `D65`, `F2_CWF`, `D50`) indicate multi-light support.
- Dependencies/integration role: Same IPA tuning path; selection depends on CT/mode metadata.
- Risks: If this sensor actually needs black-level tuning, omission in this file could leave residual bias; heavy table data is fragile.
- Study notes: Resolution-specific tuning is explicit; check whether additional modes exist elsewhere or rely on reuse/scaling.

## FILE: `sources/multimedia/libcamera/src/ipa/rkisp1/data/ov4689.yaml`
- Purpose: Sensor tuning placeholder/content for `ov4689` (partial excerpt only).
- Important symbols/config (visible): `version: 1`; algorithms include at least `Agc`, `Awb`, `BlackLevelCorrection`; remaining body is truncated (`...`).
- Dependencies/integration role: Installed and loaded via sensor-name match.
- Risks: Cannot assess completeness (LSC/NR/etc.) from this chunk; verification requires full file.
- Study notes: At minimum, this file participates in the same calibration contract as other RKISP1 sensor YAMLs.

## FILE: `sources/multimedia/libcamera/src/ipa/rkisp1/data/ov5640.yaml`
- Purpose: Broad, highly detailed `ov5640` ISP tuning beyond basic AE/AWB/LSC.
- Important symbols/config:
  - Algorithms include `Agc`, `Awb`, `BlackLevelCorrection`, `ColorProcessing`
  - `GammaSensorLinearization` with explicit piecewise-linear identity-like LUT (`0..4095`)
  - `LensShadingCorrection` sets at `ct: 3000` and `ct: 7000`; tables are constant (`1024` and `1536` in excerpt), implying flat/uniform gain fields per set.
  - `DefectPixelClusterCorrection` with `fixed-set: false` and multiple parameter sets (`line-threshold`, `line-mad-factor`, `pg-factor`, `rnd-threshold`, `rg-factor`, etc.).
  - `Dpf` (`DomainFilter`, `NoiseLevelFunction`, `FilterStrength`) plus further `Filter` content truncated.
- Dependencies/integration role: Feeds multiple RKISP1 algorithm blocks, not just shading; likely one of the most feature-complete tunings in this directory.
- Risks: Parameter interaction complexity is high; constant LSC maps may be intentional but can under-correct real optical shading; partial file view means downstream stages are not fully audited.
- Study notes: Good file to trace full RKISP1 tuning schema coverage.

## FILE: `sources/multimedia/libcamera/src/ipa/rkisp1/data/ov5695.yaml`
- Purpose: Multi-illuminant LSC tuning for `ov5695` with AE/AWB.
- Important symbols/config:
  - Algorithms shown: `Agc`, `Awb`, `LensShadingCorrection`
  - LSC `sets` keyed by `ct` and `resolution: 2592x1944`, with illuminant comments (`A`, `D65`, `F2_CWF`, `D50`, etc.).
  - Per-channel gain maps (`r/gr/gb/b`) include large dynamic range (values from near 1024 to much higher).
- Dependencies/integration role: Runtime set selection/interpolation by CT for this sensor/mode.
- Risks: Very large tables and high gains can amplify noise in corners if over-tuned; consistency between `gr`/`gb` channels is critical to avoid green imbalance.
- Study notes: Strong evidence of empirically tuned shading per light source; compare with `ov8858` for calibration style consistency.

## FILE: `sources/multimedia/libcamera/src/ipa/rkisp1/data/ov8858.yaml`
- Purpose: Extensive high-resolution `ov8858` tuning focused on LSC under many illuminants.
- Important symbols/config:
  - Algorithms shown: `Agc`, `Awb`, `LensShadingCorrection`
  - Repeated `sets` with `resolution: 3264x2448` and many `ct` points (`2856`, `5003`, `6504`, `7504`, `4000`, `4230`, etc.).
  - Large per-channel tables with many near-ceiling values (up to `4095`) in some sets.
- Dependencies/integration role: One of the largest sensor calibration payloads; likely heavily used in CT-dependent compensation paths.
- Risks: Saturation-near gains (`4095`) reduce headroom and may stress fixed-point behavior; table maintenance is difficult and regression-prone.
- Study notes: This file is a key candidate for tooling/validation checks (array lengths, value bounds, CT ordering, channel symmetry).

## FILE: `sources/multimedia/libcamera/src/ipa/rkisp1/data/uncalibrated.yaml`
- Purpose: Fallback tuning profile for sensors without dedicated calibration (partial excerpt only).
- Important symbols/config (visible): `version: 1`; algorithms include at least `Agc`, `Awb`, `BlackLevelCorrection`; rest truncated (`...`).
- Dependencies/integration role: Referenced in install manifest, so available as runtime safety net when sensor-specific YAML is absent/incomplete.
- Risks: Generic fallback quality may be substantially lower than sensor-tuned files; unknown full content in this excerpt.
- Study notes: Important operational guardrail; full-file review needed to understand default assumptions and limits.

