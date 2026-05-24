# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/validate/plugins/ssim/gstvalidatessim.c

Source group: `group-023779-90a482a18253`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/gstreamer/subprojects/gst-devtools/validate/plugins/ssim/gstvalidatessim.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-devtools/validate/plugins/ssim/gstvalidatessim.c)

- **Purpose**
  - Implements a `GstValidateOverride` plugin (`validatessim`) that snapshots video frames from selected pipeline points, stores them to disk, and compares them against reference images using SSIM at runner shutdown.

- **Important symbols / configuration**
  - Core type: `ValidateSsimOverride` + private state (`outdir`, `result_outdir`, converter/caps/video-info, frame list, recurrence, format settings).
  - Attachment gate: `_can_attach` only attaches to suitable pad monitors (video/raw-capable templates, avoids sink pads of Converter/Filter/Decoder classes).
  - Runtime handlers: `_handle_buffer` (frame capture + optional convert + save), `_handle_event` (reconfigure on `FLUSH_STOP`/`CAPS`), `runner_stopping` (batch SSIM comparison + reporting).
  - Config keys used:
    - Targeting: `element-name`, `element-classification`
    - I/O: `output-dir`, `result-output-dir`, `reference-images-dir`
    - Format: `output-video-format`, `reference-video-format`
    - Sampling: `check-recurrence`, `framerate`
    - Thresholds: `min-avg-priority`, `min-lowest-priority`
    - Shared/default config entry via `is-config`.
  - Issues/quarks registered: wrong format, conversion error, saving error, not attached, similarity failure.

- **Dependencies**
  - GStreamer core/video/validate APIs (`gst`, `gst_video`, validate reporter/monitor/scenario/utils).
  - Cairo for PNG output when using encoded output mode.
  - GLib filesystem utilities (`g_mkdtemp`, `g_mkdir_with_parents`, `g_file_set_contents`, `g_dir_*`).

- **Integration role**
  - Loaded as a validate plugin, reads validate config entries, creates one override per target rule, and registers by element class or element name.
  - Acts as a passive validation tap: captures outputs during execution, then emits validate reports when similarity thresholds are missed.

- **Risks / edge cases**
  - `runner_stopping` prints/uses `total_avg / nfiles` even when `nfiles == 0` (possible divide-by-zero behavior).
  - In no-conversion path, input buffer is mapped with `GST_MAP_WRITE` (unusual for read-only snapshotting; potential mutation/permission issues).
  - Temporary directory cleanup assumes only files and no subdirectories.
  - Filename uniqueness check is linear over saved frames; large runs may degrade.
  - Typo-level maintainability issues (`_map_confg`, “Uknown”, “visialized”, “recurence”) may hinder grep/discovery.

- **Study notes**
  - Understand `GstValidateOverride` lifecycle: `can_attach` → `attached` → buffer/event hooks → runner `stopping`.
  - Validate how config inheritance via `gst_structure_map_in_place_id_str` works (defaults copied from `is-config` block into each rule).
  - Review `gst_validate_ssim_compare_image_files` behavior to confirm wildcard/reference matching semantics.

## [sources/multimedia/gstreamer/subprojects/gst-devtools/validate/plugins/ssim/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-devtools/validate/plugins/ssim/meson.build)

- **Purpose**
  - Build rule for the `gstvalidatessim` shared plugin, guarded by `validate_video_dep.found()`.

- **Important symbols / configuration**
  - Target: `shared_library('gstvalidatessim', 'gstvalidatessim.c', ...)`.
  - Build flag: `c_args: ['-DHAVE_CONFIG_H']`.
  - Install destination: `validate_plugins_install_dir`.

- **Dependencies**
  - Links with internal `gstvalidate` library.
  - External deps: `gst_dep`, `gst_video_dep`, `validate_video_dep`, `gst_pbutils_dep`.
  - Uses project include dirs `inc_dirs`.

- **Integration role**
  - Produces installable validate plugin artifact only when validate-video dependency is available, preventing unsupported builds.

- **Risks / edge cases**
  - Plugin silently not built if `validate_video_dep` is missing; downstream test expectations must account for conditional availability.
  - No extra source split; all logic concentrated in one C file, so compile/link failures affect whole plugin.

- **Study notes**
  - Cross-check where `validate_plugins_install_dir` is scanned by gst-validate at runtime to verify plugin discovery path in this repo/build setup.

