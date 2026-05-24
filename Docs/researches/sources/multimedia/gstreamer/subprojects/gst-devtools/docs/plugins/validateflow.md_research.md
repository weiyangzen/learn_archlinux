# Research: sources/multimedia/gstreamer/subprojects/gst-devtools/docs/plugins/validateflow.md

Source group: `group-023742-fe2d6e270f08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-devtools/docs/plugins/index.md`
### Purpose
Tiny index stub introducing that GstValidate supports a plugin system for extending checks and functionality.

### Important symbols/config
`GstValidate`, “plugin system” (concept-level only; no concrete API or config keys here).

### Dependencies
Implicitly depends on GstValidate plugin infrastructure, but no technical dependency details are documented.

### Integration role
Acts as an entry-point doc page for plugin-related documentation.

### Risks
Very minimal content; lacks navigation/details. Also contains a typo (“functionnality”), which may indicate low doc maintenance quality for this page.

### Study notes
Use this only as a pointer; real implementation/config guidance is in per-plugin docs (like `ssim.md`).

---

## `sources/multimedia/gstreamer/subprojects/gst-devtools/docs/plugins/ssim.md`
### Purpose
Documents the GstValidate SSIM plugin used to detect visual regressions/frame corruption by running SSIM over pipeline buffers and optionally comparing dumped frames against references.

### Important symbols/configuration
`GST_VALIDATE_CONFIG`: env var pointing to validate config file.  
`validatessim` config lines: each creates a `GstValidateOverride`-driven behavior.  
Key parameters:
- `element-classification` (via `gst_element_class_set_metadata` classification)
- `output-dir`
- `min-avg-priority` (default `0.95`)
- `min-lowest-priority` (default `1`)
- `reference-images-dir`
- `result-output-dir` (difference/grayscale outputs)
- `output-video-format`
- `reference-video-format`
- `check-recurrence` (seconds; `GST_CLOCK_TIME_NONE` means every frame)
- `is-config` (sets defaults for following expressions)
- `framerate` (`GstFraction`) for frame-number matching
Runtime example command uses `gst-validate-1.0`.

### Dependencies
Depends on GstValidate reporting system, GStreamer pipeline/buffer handling, SSIM algorithm semantics, and file I/O for frame/reference/result images (raw or PNG).

### Integration role
Plugs into validation runs to automate visual correctness checks at selected pipeline points (e.g., decoder output vs post-effect output), with threshold-based failure reporting and optional diagnostic artifacts.

### Risks
Threshold tuning risk: too strict/loose causes false failures/missed regressions.  
Format mismatch risk between output/reference images (`I420`, etc.).  
Frame matching risk when relying on timestamps; `framerate` setting changes behavior.  
Performance/storage risk from frequent frame dumps/checks.  
Behavior around discontinuities (seek/format change) can create unexpected check points.

### Study notes
Default SSIM interpretation here is `1.0` identical, `-1.0` unrelated, with practical default pass threshold around `0.95`.  
The example demonstrates a two-stage capture/compare workflow and selective cadence (`check-recurrence=5.0`) for faster tests.

---

## `sources/multimedia/gstreamer/subprojects/gst-devtools/docs/plugins/validateflow.md`
### Purpose
Front-matter-only page providing a redirect target.

### Important symbols/config
`redirect: gst-validate-flow.md`

### Dependencies
Depends on the documentation site/front-matter redirect mechanism.

### Integration role
Compatibility/alias document to route readers to the canonical flow doc path.

### Risks
If redirect processing is disabled or target file is missing/renamed, navigation breaks.

### Study notes
No plugin behavior is documented here; treat as routing metadata only.

