# Research: sources/multimedia/libcamera/src/ipa/mali-c55/data/uncalibrated.yaml

Source group: `group-025399-69727954405b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/ipa/mali-c55/data/imx415.yaml`

- **Purpose:** Sensor-specific ISP tuning data for the Mali-C55 IPA path, targeting Sony IMX415. Defines enabled algorithms and calibration tables.
- **Important symbols/config:**
  - `version: 1` YAML schema/version marker.
  - `algorithms` list includes `Agc`, `Awb`, `BlackLevelCorrection`, `Lsc`.
  - `BlackLevelCorrection.offset00/01/10/11: 51200` sets per-Bayer-quadrant black offsets.
  - `Lsc.meshScale: 4` and `sets` keyed by `ct` (e.g., `2500`, `5500`, `8500`) with large `r/g/b` gain meshes (appears to be dense 2D lens-shading grids).
- **Dependencies:** Must match the Mali-C55 IPA YAML parser and algorithm names/field schema expected by libcamera; consumed at runtime as installed IPA data.
- **Integration role:** Primary calibrated profile for real hardware image quality (exposure/white balance/black-level/lens shading) under multiple color temperatures.
- **Risks:**
  - Large hand-maintained numeric arrays are error-prone (shape/ordering/value-range mistakes).
  - Any schema/key mismatch can silently degrade IQ or fail config loading.
  - Wrong CT mesh or black-level can cause color cast, vignetting, clipped shadows, or noise floor issues.
- **Study notes:** Validate expected mesh dimensions and interpolation behavior in Mali-C55 IPA code; confirm how `meshScale` and CT selection are interpreted.

## `sources/multimedia/libcamera/src/ipa/mali-c55/data/meson.build`

- **Purpose:** Build/install manifest for Mali-C55 IPA data files.
- **Important symbols/config:**
  - `conf_files = files(['imx415.yaml', 'uncalibrated.yaml'])`
  - `install_data(..., install_dir : ipa_data_dir / 'mali-c55')`
- **Dependencies:** Meson build system variables (`ipa_data_dir`) and packaging/install phase.
- **Integration role:** Ensures both calibrated and fallback YAML configs are deployed where IPA runtime can find them.
- **Risks:** Missing entry here means config not installed even if present in source; wrong install dir breaks runtime discovery.
- **Study notes:** Check how runtime picks file names (sensor match/fallback), and verify packaging preserves this install path.

## `sources/multimedia/libcamera/src/ipa/mali-c55/data/uncalibrated.yaml`

- **Purpose:** Fallback/default Mali-C55 IPA config when no sensor-specific calibration exists.
- **Important symbols/config:**
  - `version: 1`
  - `algorithms:` includes at least `Agc` in provided snippet; remainder not shown (`...`).
- **Dependencies:** Same YAML schema/parser path as calibrated files.
- **Integration role:** Safety net profile for bring-up/testing; likely lower-quality generic behavior versus calibrated sensor YAML.
- **Risks:** If used unintentionally in production, image quality and color accuracy may be significantly worse.
- **Study notes:** Inspect full file contents to compare enabled algorithms/parameters against `imx415.yaml` and identify what calibration stages are omitted or simplified.

