# Research: sources/multimedia/libcamera/utils/tuning/raspberrypi/__init__.py

Source group: `group-025517-55f3aa3eee31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/utils/tuning/raspberrypi/__init__.py`

### Purpose
Package marker for Raspberry Pi-specific tuning utilities under libcamera’s tuning tool tree.

### Important symbols / configuration
No runtime symbols or configuration are defined; file contains only license/copyright headers.

### Dependencies
None declared in this file.

### Integration role
Enables Python package semantics for `raspberrypi` module namespace (import path organization).

### Risks
No direct runtime risk from this file itself. Main risk is ambiguity for readers since behavior is defined entirely in sibling modules.

### Study notes
Use this file as a boundary indicator only; meaningful logic is in modules like `alsc.py`.

---

## `sources/multimedia/libcamera/utils/tuning/raspberrypi/alsc.py`

### Purpose
Defines a preconfigured ALSC (Auto Lens Shading Correction) module instance for Raspberry Pi tuning scripts.

### Important symbols / configuration
- `ALSC`: singleton-style configured instance of `ALSCRaspberryPi`.
- Parameters passed to constructor:
  - `do_color=lt.Param('do_alsc_colour', Optional, True)`: optional toggle for color ALSC, default enabled.
  - `luminance_strength=lt.Param('luminance_strength', Optional, 0.5)`: optional luminance correction strength defaulting to 0.5.
  - `debug=[lt.Debug.Plot]`: plotting debug output enabled.
  - `sector_shape=(16, 12)`: grid dimensions for sector-based correction.
  - `sector_x_gradient`, `sector_y_gradient`: linear gradient strategy with front remainder distribution.
  - `sector_average_function=lt.average.Mean()`: mean reducer for sector aggregation.
  - `smoothing_function=lt.smoothing.MedianBlur(3)`: median blur kernel size 3 for smoothing.

### Dependencies
- `libtuning` as `lt` (parameter, debug, gradient, averaging, smoothing APIs).
- `ALSCRaspberryPi` from `libtuning.modules.lsc`.

### Integration role
Acts as a ready-to-import configuration object likely consumed by higher-level tuning pipelines/scripts, centralizing Raspberry Pi ALSC defaults.

### Risks
- Hardcoded defaults may be suboptimal for specific sensors/lenses/scenes.
- Always-on `Debug.Plot` may add overhead/noise in non-debug workflows.
- Optional parameter keys (`do_alsc_colour`, `luminance_strength`) must match external config naming; mismatch can silently fall back to defaults.

### Study notes
Key learning target is `libtuning`’s parameter override flow: how optional params are sourced and when defaults apply. Also verify how this exported `ALSC` object is discovered/registered by surrounding tuning scripts.

