# Research: sources/multimedia/libcamera/src/ipa/simple/data/uncalibrated.yaml

Source group: `group-025428-3b0291f38269`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/src/ipa/simple/data/meson.build`

**Purpose**
- Defines IPA simple-module data files to be packaged/installed at runtime.

**Important symbols / configuration**
- `conf_files = files(['uncalibrated.yaml'])`: declares the YAML config as a build-tracked source file.
- `install_data(...)`:
  - `install_dir : ipa_data_dir / 'simple'`: installs under the `simple` IPA data subdirectory.
  - `install_tag : 'runtime'`: marks this install artifact as runtime data (not just build-time).

**Dependencies**
- Meson built-ins: `files()`, `install_data()`.
- External variable `ipa_data_dir` must be defined by higher-level Meson files.

**Integration role**
- Connects the simple IPA’s runtime tuning/configuration (`uncalibrated.yaml`) to deployment layout.
- Comment indicates install path must align with `IPAModuleInfo` naming, so module discovery/loading depends on this convention.

**Risks**
- Path mismatch with `IPAModuleInfo` name can cause runtime config lookup failures.
- If `uncalibrated.yaml` is renamed or moved without updating this file, packaging/install breaks silently until runtime.

**Study notes**
- Trace where `ipa_data_dir` is set in parent Meson files.
- Confirm corresponding `IPAModuleInfo` for `simple` module to verify directory-name contract.

---

### `sources/multimedia/libcamera/src/ipa/simple/data/uncalibrated.yaml`

**Purpose**
- Provides a baseline (uncalibrated) algorithm pipeline configuration for the simple IPA.

**Important symbols / configuration**
- `version: 1`: schema/version marker for parser compatibility.
- `algorithms` ordered list:
  - `BlackLevel`
  - `Awb`
  - `Adjust`
  - `Agc`
- `Ccm` block is present but commented out, with example `ccms` entries keyed by color temperature (`ct`) and a 3x3 matrix (`ccm`).

**Dependencies**
- Consumed by libcamera IPA simple-module YAML parser/algorithm factory.
- Depends on algorithm implementations existing for listed names.

**Integration role**
- Drives which image-processing algorithms are active and likely their execution order in simple IPA.
- Acts as safe default when no tuned calibration is available.

**Risks**
- “Uncalibrated” defaults may produce suboptimal color/exposure quality.
- Enabling `Ccm` without real tuning is explicitly discouraged and may harm quality/performance.
- Algorithm-name/schema drift between code and YAML can cause parse or runtime failures.

**Study notes**
- Locate parser and algorithm registration to confirm ordering semantics and required keys.
- Compare with tuned device-specific YAMLs to understand expected calibration richness.
- Validate whether omitted per-algorithm parameters are optional defaults or resolved elsewhere.

