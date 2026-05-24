# Research: sources/multimedia/v4l-utils/lib/libv4lconvert/processing/libv4lprocessing-priv.h

Source group: `group-026291-a1561d458e33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `autogain.c`

- **Purpose**: Implements an auto-exposure/auto-gain adjustment filter that measures frame luminance and nudges camera hardware controls (`V4L2_CID_EXPOSURE`, `V4L2_CID_GAIN`) toward a target brightness.
- **Important symbols / config**:
  - `autogain_active()`: enabled by `V4LCONTROL_AUTOGAIN`; resets `last_gain_correction` when disabled.
  - `autogain_adjust()`: step logic with acceleration for fine-grained controls (`ctrl_range > 256/1024`), bounded by limit.
  - `autogain_calculate_lookup_tables()`: core algorithm; computes `avg_lum` from center-ish region for Bayer/RGB24/BGR24, compares to `V4LCONTROL_AUTOGAIN_TARGET`, applies deadzone (`6`), damping via `last_gain_correction`, and writes controls via `VIDIOC_S_CTRL`.
  - Uses `data->lookup_table_update_counter = V4L2PROCESSING_UPDATE_RATE - 2` to force earlier reevaluation after changing hardware settings.
- **Dependencies**:
  - Control layer: `v4lcontrol_get_ctrl`, `V4LCONTROL_*`.
  - V4L2 ioctls through `SYS_IOCTL` and `struct v4l2_*`.
  - Shared processing state in `struct v4lprocessing_data`.
- **Integration role**: Registered as `autogain_filter` in global filter chain; unlike color/gamma filters it mainly drives hardware control convergence rather than LUT pixel remapping (returns `0`).
- **Risks / edge cases**:
  - No ioctl error handling on `VIDIOC_S_CTRL` writes (best-effort).
  - Luminance estimation depends on assumed channel ordering and 8-bit formats only.
  - Possible oscillation is mitigated, but still possible with coarse device controls.
  - Integer math and fixed deadzone may behave differently across sensors.
- **Study notes**:
  - This is a hybrid control-loop plugin inside a LUT pipeline.
  - Exposure/gain priority is policy-driven (default values and `exposure_low` heuristic), worth tracing against real device behavior.

## `gamma.c`

- **Purpose**: Builds and applies gamma correction LUTs for all three channels.
- **Important symbols / config**:
  - `gamma_active()`: active when `V4LCONTROL_GAMMA` is nonzero and not `1000` (identity point).
  - `gamma_calculate_lookup_tables()`: rebuilds `gamma_table[256]` only if gamma changed (`last_gamma` cache), then remaps `comp1/green/comp2`.
  - Formula: `powf(i/255.0, 1000.0/gamma) * 255`; `CLIP` clamps to `[0,255]`.
- **Dependencies**:
  - `math.h` (`powf`), control API (`v4lcontrol_get_ctrl`), shared LUT arrays in `v4lprocessing_data`.
- **Integration role**: Pure LUT-transform filter; returns `1` when active so downstream processing applies remap.
- **Risks / edge cases**:
  - `gamma == 0` guard avoids divide-by-zero.
  - Float-to-int rounding is truncation-based; perceptual differences at low intensities.
  - Assumes 8-bit channel domain.
- **Study notes**:
  - `1000` is treated as neutral gamma scaling constant; this convention comes from control value encoding, not from V4L2 standard gamma units.

## `libv4lprocessing-priv.h`

- **Purpose**: Internal contract for processing pipeline state and filter interface.
- **Important symbols / config**:
  - `V4L2PROCESSING_UPDATE_RATE 10`: periodic LUT/control refresh cadence.
  - `struct v4lprocessing_data`: owns control handle, fd, per-frame flags, LUTs, and filter-private state (`green_avg`, `last_gamma`, `last_gain_correction`, etc.).
  - `struct v4lprocessing_filter`: plugin vtable with `active()` and `calculate_lookup_tables()`.
  - `extern` declarations for `whitebalance_filter`, `autogain_filter`, `gamma_filter`.
- **Dependencies**:
  - `libv4lcontrol.h` and syscall/private V4L2 wrappers.
- **Integration role**: Shared ABI across processing modules; centralizes mutable state exchanged between orchestration and filters.
- **Risks / edge cases**:
  - Tight coupling: all filters share one mutable struct; accidental cross-filter interference is possible.
  - Fixed-size LUT assumes 8-bit pixels.
- **Study notes**:
  - Key to understanding lifecycle: flags (`do_process`, `controls_changed`, `lookup_table_active`, update counter) coordinate when expensive work happens.

## `libv4lprocessing.c`

- **Purpose**: Orchestrates filter activation, LUT recomputation schedule, and in-place pixel processing.
- **Important symbols / config**:
  - `filters[] = { whitebalance, autogain, gamma }` defines execution order.
  - `v4lprocessing_pre_processing()`: checks active filters and control changes.
  - `v4lprocessing_update_lookup_tables()`: resets LUTs to identity, then applies each active filter.
  - `v4lprocessing_do_processing()`: format-specific in-place mapping for Bayer and RGB24/BGR24.
  - `v4lprocessing_processing()`: gatekeeper; validates supported formats, handles refresh timing, applies LUT if active, then clears `do_process`.
- **Dependencies**:
  - Filter modules, `v4lcontrol_controls_changed()`, V4L2 pixel format constants.
- **Integration role**: Main runtime glue between capture buffer and per-feature filters; called once per frame path.
- **Risks / edge cases**:
  - In-place transform assumes valid `bytesperline`/dimensions and supported formats.
  - If caller violates `pre_processing()`/`processing()` pairing, behavior intentionally degrades to no-op after one use.
  - Filter ordering impacts final color output (non-commutative LUT composition).
- **Study notes**:
  - Refresh policy is mixed event-driven (`controls_changed`) plus periodic (`UPDATE_RATE`), with filters allowed to pull next refresh earlier by editing shared counter.

## `libv4lprocessing.h`

- **Purpose**: Public interface for the processing subsystem.
- **Important symbols / config**:
  - Opaque `struct v4lprocessing_data`.
  - API: `v4lprocessing_create/destroy`, `v4lprocessing_pre_processing`, `v4lprocessing_processing`.
  - Platform include switch for V4L2 header (`<sys/videoio.h>` on OpenBSD, otherwise `<linux/videodev2.h>`).
- **Dependencies**:
  - External users need `v4lcontrol_data` and V4L2 format types.
- **Integration role**: Defines call contract for frame-by-frame optional processing in libv4lconvert pipeline.
- **Risks / edge cases**:
  - API comments indicate one `processing()` call per `pre_processing()`; misuse may silently skip work.
- **Study notes**:
  - Surface is intentionally small; all complexity is internalized in private header + filters.

## `whitebalance.c`

- **Purpose**: Auto white-balance filter that estimates per-channel averages and builds compensating LUTs.
- **Important symbols / config**:
  - `whitebalance_active()`: toggled by `V4LCONTROL_WHITEBALANCE`; reset cache (`green_avg=0`) when disabled.
  - `whitebalance_calculate_lookup_tables_generic()`: shared convergence + LUT generation logic.
    - Average clipping to `[512, 3072]`.
    - Smoothing throttle with `max_step=128`.
    - Equality threshold `64` to avoid tiny corrections.
    - Can request faster next update by setting `lookup_table_update_counter = V4L2PROCESSING_UPDATE_RATE` when still converging.
  - Bayer and RGB-specific averaging functions normalize to ~`0..4095`.
  - LUT scaling: channel value multiplied by global average (`avg_avg / channel_avg`) with clipping.
- **Dependencies**:
  - Control API, shared processing state/LUTs, V4L2 pixel format assumptions.
- **Integration role**: First filter in chain; establishes color-balance baseline before autogain/gamma adjustments.
- **Risks / edge cases**:
  - Global-average method is scene-dependent; non-neutral scenes can bias correction.
  - Integer arithmetic and clipping can flatten highlights/shadows under strong corrections.
  - Uses coarse Bayer quadrant aggregation; may miss local cast variations.
- **Study notes**:
  - Designed for stability over immediacy: smoothing and thresholds reduce flicker/color jumps at cost of slower adaptation.

