# Research: sources/multimedia/libcamera/src/libcamera/pipeline/rpi/vc4/data/example.yaml

Source group: `group-025448-5f9f39d63743`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/vc4/data/example.yaml`

- **Purpose**: Example runtime tuning config for the Raspberry Pi `vc4` pipeline handler in libcamera (`target: bcm2835`, schema `version: 1.0`).
- **Important symbols/configuration**:
  - `pipeline_handler.min_unicam_buffers`: minimum internal Unicam buffers; documented constraints `> 0` and `<= min_total_unicam_buffers`.
  - `pipeline_handler.min_total_unicam_buffers`: minimum total Unicam buffers (internal + external); internal allocation formula is documented inline.
  - `pipeline_handler.camera_timeout_value_ms`: optional fixed camera timeout override; `0` means use computed timeout.
  - `pipeline_handler.controller_min_frame_duration_us`: IPA call-rate limiter; comment indicates default corresponds to ~30 fps (`33333.333 us`).
- **Dependencies**:
  - Consumed by the RPi `vc4` pipeline handler/IPA flow at runtime.
  - Semantics depend on Unicam buffer handling and pipeline timeout computation logic elsewhere in code.
- **Integration role**:
  - Serves as a documented template (all tunables commented out) for deployable per-platform config under pipeline data.
  - Bridges static install-time data and runtime behavior tuning without recompiling.
- **Risks / gotchas**:
  - Bad buffer settings can trade dropped frames for increased latency.
  - Forcing timeout values can conflict with frame-duration-based dynamic timeout behavior.
  - Controller frame-duration throttling may reduce algorithm update cadence if set too high.
  - Pipeline may intentionally ignore/override internal buffers in specific modes (notably when RAW stream policy allows).
- **Study notes**:
  - Verify where this file is loaded and merged with defaults for `rpi/vc4`.
  - Trace exact enforcement of documented constraints and override conditions in pipeline handler code.
  - Confirm whether parser treats this as YAML with JSON-style object syntax + comments.

### `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/vc4/data/meson.build`

- **Purpose**: Build/install manifest for vc4 pipeline runtime data files.
- **Important symbols/configuration**:
  - `conf_files = files(['example.yaml'])`: declares installable data artifact list.
  - `install_data(... install_dir : pipeline_data_dir / 'rpi' / 'vc4', install_tag : 'runtime')`: installs config to runtime data path with Meson install tag.
- **Dependencies**:
  - Meson build system variables/functions (`files`, `install_data`, `pipeline_data_dir`).
  - Runtime discovery path conventions in libcamera for pipeline data lookup.
- **Integration role**:
  - Ensures `example.yaml` ships with runtime artifacts and lands under the expected `rpi/vc4` directory tree.
- **Risks / gotchas**:
  - If additional config files are added but not appended to `conf_files`, they won’t be installed.
  - Mismatch between install path and runtime lookup path would silently break config availability.
- **Study notes**:
  - Cross-check where `pipeline_data_dir` is defined and how runtime path resolution maps to this install destination.
  - Inspect neighboring platform `meson.build` files for consistency in install layout and tagging.

