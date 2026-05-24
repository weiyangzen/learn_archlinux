# Research: sources/multimedia/libcamera/src/libcamera/pipeline/rpi/pisp/data/example.yaml

Source group: `group-025446-ca9599c596ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/pisp/data/example.yaml`

- **Purpose**: Example pipeline configuration payload for the Raspberry Pi `pisp` pipeline handler in libcamera. It documents tunable runtime parameters and their tradeoffs.
- **Important symbols/configuration**:
  - Top-level keys: `version: 1.0`, `target: "pisp"`, and `pipeline_handler`.
  - `pipeline_handler` contains optional (currently commented) knobs:
    - `num_cfe_config_stats_buffers`: buffer count for CFE config/stats; higher reduces drop risk but increases config-update latency.
    - `num_cfe_config_queue`: startup pre-queue depth; higher may reduce startup drops but slows 3A reaction.
    - `camera_timeout_value_ms`: explicit camera timeout override; `0` means use computed timeout.
    - `disable_tdn`: disable temporal denoise; saves 2 Bayer framebuffers.
    - `disable_hdr`: disable multiframe HDR; saves 2 Bayer framebuffers.
    - `controller_min_frame_duration_us`: minimum interval for IPA/controller calls; default comment maps to ~30 fps (`33333.333 us`).
- **Dependencies**:
  - Consumed by libcamera RPi PiSP pipeline code (not shown here).
  - Installed as data file via Meson (see sibling `meson.build`).
- **Integration role**:
  - Serves as an example/reference config under pipeline data; likely used for deployment customization or as a template for site-specific overrides.
- **Risks**:
  - File is comment-heavy and uses JSON-like braces; tooling expecting strict YAML/JSON may mis-handle it.
  - Mis-tuned latency/buffering values can trade frame stability for control responsiveness.
  - Disabling TDN/HDR reduces memory use but changes image processing behavior/quality.
- **Study notes**:
  - Treat this as a policy/tuning surface for performance-memory-quality tradeoffs.
  - Confirm actual parser expectations in pipeline code before editing format or enabling keys.

## `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/pisp/data/meson.build`

- **Purpose**: Meson install rule for PiSP pipeline data files.
- **Important symbols/configuration**:
  - `conf_files = files(['example.yaml'])`
  - `install_data(conf_files, install_dir : pipeline_data_dir / 'rpi' / 'pisp')`
- **Dependencies**:
  - Requires Meson variables/functions (`files`, `install_data`, `pipeline_data_dir`) from the broader build setup.
  - Depends on existence of `example.yaml`.
- **Integration role**:
  - Ensures `example.yaml` is shipped into libcamera’s runtime pipeline data directory for `rpi/pisp`.
- **Risks**:
  - If additional config files are added but not listed, they will not be installed.
  - If `pipeline_data_dir` changes upstream, runtime lookup paths may diverge from install location.
- **Study notes**:
  - This file is purely packaging/build plumbing; behavior changes happen in config content and consuming pipeline code, not here.

