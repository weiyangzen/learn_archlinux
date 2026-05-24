# Research: sources/multimedia/libcamera/src/ipa/ipu3/data/uncalibrated.yaml

Source group: `group-025395-8410d38842d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/src/ipa/ipu3/data/meson.build`

- **Purpose:** Declares and installs IPA runtime data files for the IPU3 pipeline; currently only `uncalibrated.yaml`.
- **Important symbols/configuration:**  
  - `conf_files = files(['uncalibrated.yaml'])` defines packaged data inputs.  
  - `install_data(... install_dir : ipa_data_dir / 'ipu3', install_tag : 'runtime')` places the YAML under the IPU3-specific IPA data directory and tags it as runtime install content.
- **Dependencies:** Meson build system functions (`files`, `install_data`) and external variable `ipa_data_dir` provided by surrounding build scripts.
- **Integration role:** Connects source-controlled algorithm config data to installed runtime layout so the IPU3 IPA can load it in deployed builds.
- **Risks:**  
  - Missing/renamed YAML file breaks install or runtime discovery.  
  - Incorrect `ipa_data_dir` composition would silently place config in wrong location.  
  - Only one config file listed; additional profiles require explicit addition here.
- **Study notes:** Verify where `ipa_data_dir` is defined and how IPA runtime resolves `ipu3/uncalibrated.yaml` to confirm install path/loader contract.

## FILE: `sources/multimedia/libcamera/src/ipa/ipu3/data/uncalibrated.yaml`

- **Purpose:** Provides a minimal/default IPA algorithm configuration for an “uncalibrated” IPU3 setup.
- **Important symbols/configuration:**  
  - `version: 1` indicates schema/config version expected by parser.  
  - `algorithms:` list includes `Af`, `Agc`, `Awb`, `BlackLevelCorrection`, `ToneMapping` with empty mappings, implying default parameterization or enable-by-presence behavior.
- **Dependencies:** YAML 1.1 parser support in libcamera IPA config loading path; algorithm modules named in the list must exist in IPU3 IPA implementation.
- **Integration role:** Acts as runtime-selected algorithm stack definition consumed by IPU3 IPA to assemble/control image processing behavior when calibration-specific tuning is unavailable.
- **Risks:**  
  - Empty algorithm bodies may rely entirely on compiled defaults; behavior can be suboptimal across sensors/scenes.  
  - Schema/version drift could cause parse or semantic mismatch if loader expectations change.  
  - Absence of sensor-specific tuning may reduce image quality consistency.
- **Study notes:** Inspect IPA IPU3 config parser to confirm whether listed keys are feature toggles, instantiation order, or lookup keys for defaults; check if algorithm order in YAML is execution-significant.

