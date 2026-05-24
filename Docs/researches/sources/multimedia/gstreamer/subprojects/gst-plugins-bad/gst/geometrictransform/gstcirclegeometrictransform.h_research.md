# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstcirclegeometrictransform.h

Source group: `group-024458-275092dbe13f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/geometricmath.c`
- **Purpose:** Shared math/noise utilities for multiple geometric transforms (Perlin-like 2D noise, smoothstep, triangle wave, positive modulo).
- **Important symbols/config:** `GstGMNoise` permutation/gradient tables (`B=256`, `BM=0xff`), `gst_gm_noise_new/free/noise_2`, `gst_gm_mod_float`, `gst_gm_triangle`, `gst_gm_smoothstep`.
- **Dependencies/integration:** Uses GLib alloc/random and `math.h`; consumed by effects like marble/kaleidoscope/square/stretch.
- **Risks/study notes:** `normalize_2()` can divide by zero if random gradient vector is exactly `(0,0)`; noise is unseeded/global RNG-dependent so effect is nondeterministic across runs unless RNG seed is controlled.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/geometricmath.h`
- **Purpose:** Public API for geometric helper math and noise object.
- **Important symbols:** Opaque `GstGMNoise`; function prototypes for noise/mod/triangle/smoothstep.
- **Dependencies/integration:** Includes `<gst/gst.h>` for GLib/GStreamer types; imported by multiple effect headers/sources.
- **Risks/study notes:** No explicit thread-safety/determinism contract for `GstGMNoise`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstbulge.c`
- **Purpose:** `bulge` element; magnifies center region with smooth falloff.
- **Important symbols/config:** Property `zoom` (`1.0..100.0`, default `3.0`), `bulge_map()` uses normalized coords + `gst_gm_smoothstep()`.
- **Dependencies/integration:** Subclass of `GstCircleGeometricTransform`; relies on base remap invalidation (`gst_geometric_transform_set_need_remap`).
- **Risks/study notes:** Inverse mapping math is stable; effect behavior strongly tied to circle base `x-center/y-center/radius`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstbulge.h`
- **Purpose:** Type declaration/macros for `GstBulge`.
- **Important symbols:** `GstBulge{ GstCircleGeometricTransform element; gdouble zoom; }`.
- **Dependencies/integration:** Depends on `gstcirclegeometrictransform.h`; exported for plugin registration/use.
- **Risks/study notes:** Standard GObject boilerplate, minimal logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstcircle.c`
- **Purpose:** `circle` element; unwraps image into arc-like representation.
- **Important symbols/config:** Properties `angle`, `spread-angle`, `height`; `circle_map()` converts Cartesian→polar and maps to output axes.
- **Dependencies/integration:** Subclass of `GstCircleGeometricTransform`; uses `gst_gm_mod_float` for angle wrapping.
- **Risks/study notes:** Uses `+0.0001` denominators to avoid divide-by-zero, implying edge-case distortion when spread/height near zero.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstcircle.h`
- **Purpose:** Type declaration for `GstCircle`.
- **Important symbols:** `angle`, `spread_angle`, `height` fields.
- **Dependencies/integration:** Extends circular base transform class.
- **Risks/study notes:** None beyond parameter range/semantics from `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstcirclegeometrictransform.c`
- **Purpose:** Abstract base for circle-centered effects (shared center/radius properties + precalculation).
- **Important symbols/config:** Properties `x-center`, `y-center`, `radius` (all normalized `0..1`); `circle_geometric_transform_precalc()` computes pixel-space center/radius/radius².
- **Dependencies/integration:** Subclass of `GstGeometricTransform`; child effects consume `precalc_*` fields.
- **Risks/study notes:** Commented UX mismatch: center/radius normalized while some child params are absolute units.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstcirclegeometrictransform.h`
- **Purpose:** Struct/API for abstract circular transform base.
- **Important symbols:** Runtime/precomputed fields (`x_center`, `precalc_radius2`, etc.).
- **Dependencies/integration:** Included by bulge/kaleidoscope/pinch/sphere/stretch/tunnel/twirl/waterripple headers.
- **Risks/study notes:** Declares `gst_circle_geometric_transform_plugin_init()` not shown here.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstdiffuse.c`
- **Purpose:** `diffuse` element; random per-pixel displacement.
- **Important symbols/config:** Property `scale` (default `4`), sin/cos lookup tables (`256` entries), `precalc_map=FALSE` for per-frame randomness.
- **Dependencies/integration:** Direct subclass of `GstGeometricTransform`; alloc/free via `prepare`/`finalize`.
- **Risks/study notes:** Stochastic output is non-reproducible; remap flag changes `scale` but `prepare` early-return may keep stale tables if already allocated.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstdiffuse.h`
- **Purpose:** Type declaration for diffuse effect.
- **Important symbols:** `scale`, `sin_table`, `cos_table`.
- **Dependencies/integration:** Extends `GstGeometricTransform`.
- **Risks/study notes:** Table lifecycle correctness depends on `prepare/finalize`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstfisheye.c`
- **Purpose:** `fisheye` element; center zoom + edge compression via polynomial radial scaling.
- **Important symbols/config:** Fixed coefficients `(0.33, 0.1*r^2, 0.57*r^6)` in `fisheye_map()`.
- **Dependencies/integration:** Subclass of `GstGeometricTransform`; clamp off-edge behavior.
- **Risks/study notes:** Hardcoded approximation (documented as non-rigorous), not physically correct lens model.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstfisheye.h`
- **Purpose:** Type definition for fisheye element.
- **Important symbols:** Empty instance payload besides base transform.
- **Dependencies/integration:** Includes `geometricmath.h` though current `.c` does not need it directly.
- **Risks/study notes:** Mostly boilerplate.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstgeometrictransform.c`
- **Purpose:** Core abstract engine for inverse pixel mapping over video frames.
- **Important symbols/config:** Supported caps list, `off-edge-pixels` enum (`ignore/clamp/wrap`), map generation/cache (`precalc_map`, `needs_remap`, `map_func`, `prepare_func`), overflow-checked allocation.
- **Dependencies/integration:** Base class for all effects; uses GstVideoFilter hooks (`set_info`, `transform_frame`, `before_transform`).
- **Risks/study notes:** Nearest-neighbor sampling only (no interpolation); map memory can be large at high resolutions; correctness depends on subclasses honoring lock/remap conventions.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstgeometrictransform.h`
- **Purpose:** Public base-class contract for geometric transforms.
- **Important symbols:** `GstGeometricTransformMapFunc`, `PrepareFunc`, state fields (`width/height/strides/map/precalc_map`), off-edge enum.
- **Dependencies/integration:** Inherited by all concrete transform elements.
- **Risks/study notes:** API encourages direct struct field use by subclasses, so invariants are convention-based.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstkaleidoscope.c`
- **Purpose:** `kaleidoscope` element using angular/radial folding.
- **Important symbols/config:** Properties `angle`, `angle2`, `sides`; `kaleidoscope_map()` uses `gst_gm_triangle()` periodic folding.
- **Dependencies/integration:** Subclass of circular base; uses precomputed center/radius.
- **Risks/study notes:** Has explicit guard against `cos(theta)≈0` division blow-up (`fabs(cos_theta)>1e-10`) which is a key numerical stabilization.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstkaleidoscope.h`
- **Purpose:** Type declaration for kaleidoscope effect.
- **Important symbols:** `angle`, `angle2`, `sides`.
- **Dependencies/integration:** Extends `GstCircleGeometricTransform`.
- **Risks/study notes:** Parameter interactions (especially high `sides`) can cause dense aliasing visually.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstmarble.c`
- **Purpose:** `marble` element; noise-driven displacement field.
- **Important symbols/config:** Properties `x-scale`, `y-scale`, `amount`, `turbulence`; `marble_prepare()` builds trig tables from turbulence; `marble_map()` indexes by Perlin-like noise.
- **Dependencies/integration:** Uses `GstGMNoise` from `geometricmath`; subclass of base transform with precalculated map.
- **Risks/study notes:** Significant bug: installs turbulence spec using `PROP_YSCALE` instead of `PROP_TURBULENCE` (property wiring mismatch). Also `amount` property is defined but not used in mapping logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstmarble.h`
- **Purpose:** Type declaration for marble effect state.
- **Important symbols:** `xscale`, `yscale`, `turbulence`, `amount`, `noise`, trig tables.
- **Dependencies/integration:** Extends geometric base; depends on `geometricmath.h`.
- **Risks/study notes:** Header exposes fields tied to implementation details (noise/tables).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstmirror.c`
- **Purpose:** `mirror` element; mirror one half onto the other.
- **Important symbols/config:** `mode` enum (`left/right/top/bottom`), simple conditional remap in `mirror_map()`.
- **Dependencies/integration:** Base transform subclass; marks enum type as plugin API.
- **Risks/study notes:** Boundary split uses `width/2 - 1` and `height/2 - 1`, so center-line behavior on odd/even sizes should be validated visually.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstmirror.h`
- **Purpose:** Type/enum declarations for mirror effect.
- **Important symbols:** `GstMirrorMode` values and `mode` field.
- **Dependencies/integration:** Subclass of `GstGeometricTransform`.
- **Risks/study notes:** Enum docs say “split horizontally” for top/bottom too (doc wording inconsistency).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstperspective.c`
- **Purpose:** `perspective` element; applies 3x3 projective transform.
- **Important symbols/config:** `matrix` property as deprecated `GValueArray` of 9 doubles; `perspective_map()` does homogeneous multiply + divide.
- **Dependencies/integration:** Base transform subclass; includes deprecation-warning suppression for GLib compatibility.
- **Risks/study notes:** No guard for `w==0` in perspective division; deprecated property container is technical debt.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstperspective.h`
- **Purpose:** Type declaration for perspective effect.
- **Important symbols:** `matrix[9]` row-major transform storage.
- **Dependencies/integration:** Extends base geometric transform.
- **Risks/study notes:** API exposes raw matrix only; no helper validation routines in header.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstpinch.c`
- **Purpose:** `pinch` element; radial pinch/bulge variant inside circle radius.
- **Important symbols/config:** Property `intensity` (`-1..1`), mapping uses `pow(sin(pi/2*d), -intensity)`.
- **Dependencies/integration:** Circular base subclass using precalculated center/radius².
- **Risks/study notes:** Near-center scaling can become extreme at high positive intensity; guard for `distance==0` avoids singularity.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstpinch.h`
- **Purpose:** Type declaration for pinch effect.
- **Important symbols:** Single `intensity` field.
- **Dependencies/integration:** Extends `GstCircleGeometricTransform`.
- **Risks/study notes:** Minimal boilerplate.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstrotate.c`
- **Purpose:** `rotate` element; arbitrary-angle rotation around frame center.
- **Important symbols/config:** Property `angle`; `rotate_map()` does Cartesian↔polar conversion and inverse-angle mapping.
- **Dependencies/integration:** Base transform subclass.
- **Risks/study notes:** No interpolation beyond nearest-neighbor from base class, so rotated output can alias/jag.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstrotate.h`
- **Purpose:** Type declaration for rotate effect.
- **Important symbols:** `angle` field.
- **Dependencies/integration:** Extends `GstGeometricTransform`.
- **Risks/study notes:** Boilerplate only.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstsphere.c`
- **Purpose:** `sphere` element; refractive spherical lens distortion.
- **Important symbols/config:** Property `refraction`; `sphere_map()` computes local z-depth and refracted offsets using trig.
- **Dependencies/integration:** Circular base subclass with precomputed radius².
- **Risks/study notes:** Several trig divisions/sqrt/asin paths are numerically sensitive near boundary; refraction range allows extreme/negative values that may produce artifacts.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstsphere.h`
- **Purpose:** Type declaration for sphere effect.
- **Important symbols:** `refraction` field.
- **Dependencies/integration:** Extends circular base transform.
- **Risks/study notes:** Behavior for atypical refraction values is implementation-defined.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstsquare.c`
- **Purpose:** `square` element; center-region square-like zoom distortion.
- **Important symbols/config:** Properties `width`, `height` (normalized), `zoom`; map uses smoothstep transitions around each axis threshold.
- **Dependencies/integration:** Base transform subclass using `gst_gm_smoothstep`.
- **Risks/study notes:** Transition band fixed at `±0.125`, not resolution-adaptive; can look abrupt for small configured square sizes.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstsquare.h`
- **Purpose:** Type declaration for square effect.
- **Important symbols:** `width`, `height`, `zoom` fields.
- **Dependencies/integration:** Extends geometric base; imports `geometricmath.h`.
- **Risks/study notes:** Boilerplate plus parameter storage.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gststretch.c`
- **Purpose:** `stretch` element (actually center shrink with radial falloff creating stretched appearance).
- **Important symbols/config:** Property `intensity` (`0..1`), `MAX_SHRINK_AMOUNT=3.0`, map uses smoothstep from center to radius.
- **Dependencies/integration:** Circular base subclass; uses `gst_gm_smoothstep`.
- **Risks/study notes:** Naming is semantically inverted vs math (code comment acknowledges), useful when debugging user expectations.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gststretch.h`
- **Purpose:** Type declaration for stretch effect.
- **Important symbols:** `intensity` field.
- **Dependencies/integration:** Extends `GstCircleGeometricTransform`.
- **Risks/study notes:** Standard declaration only.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gsttunnel.c`
- **Purpose:** `tunnel` element; radial clamp to circle radius, producing tunnel-like zoom ring.
- **Important symbols/config:** No extra properties; map normalizes with `MAX(width,height)` to keep circular behavior on non-square frames.
- **Dependencies/integration:** Circular base subclass; clamps off-edge pixels.
- **Risks/study notes:** `norm_* *= CLAMP(r,...)/r` divides by `r`; at exact center (`r==0`) this is undefined and can yield NaN.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gsttunnel.h`
- **Purpose:** Type declaration for tunnel effect.
- **Important symbols:** No effect-specific state fields.
- **Dependencies/integration:** Extends circular base transform.
- **Risks/study notes:** Boilerplate.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gsttwirl.c`
- **Purpose:** `twirl` element; angle offset proportional to distance from center.
- **Important symbols/config:** Property `angle` (default `pi`), effect applied only inside configured circular radius.
- **Dependencies/integration:** Circular base subclass with precalc radius/radius².
- **Risks/study notes:** Large angles can cause heavy fold-over/aliasing due to nearest-neighbor sampling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gsttwirl.h`
- **Purpose:** Type declaration for twirl effect.
- **Important symbols:** `angle` field.
- **Dependencies/integration:** Extends circular base transform.
- **Risks/study notes:** Boilerplate.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstwaterripple.c`
- **Purpose:** `waterripple` element; concentric radial ripple within circle radius.
- **Important symbols/config:** Properties `amplitude`, `phase`, `wavelength`; map computes sinusoidal displacement damped toward radius edge.
- **Dependencies/integration:** Circular base subclass.
- **Risks/study notes:** Guard `if (d != 0)` avoids division by zero; parameter ranges are unbounded doubles, so extreme values can destabilize visuals.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/gstwaterripple.h`
- **Purpose:** Type declaration for water ripple effect.
- **Important symbols:** `phase`, `amplitude`, `wavelength`.
- **Dependencies/integration:** Extends circular base transform.
- **Risks/study notes:** Boilerplate.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/meson.build`
- **Purpose:** Build manifest for geometrictransform plugin library.
- **Important symbols/config:** `geotr_sources`, `geotr_headers`, option gate `get_option('geometrictransform')`, shared lib target `gstgeometrictransform` with deps `[gstbase_dep, gstvideo_dep, libm]`.
- **Dependencies/integration:** Registers source/header paths into `plugin_sources` docs metadata; installs plugin into `plugins_install_dir`.
- **Risks/study notes:** File list must stay synchronized with actual source set; missing new file here silently excludes it from build.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/geometrictransform/plugin.c`
- **Purpose:** Plugin entrypoint; registers all geometric transform elements.
- **Important symbols/config:** `plugin_init()` calls `GST_ELEMENT_REGISTER(...)` for each element; `GST_PLUGIN_DEFINE(...)` metadata.
- **Dependencies/integration:** Central runtime registration glue connecting all element types.
- **Risks/study notes:** `ret` aggregation uses `ret |= ...` starting from `FALSE`; this returns success if *any* registration succeeds, not necessarily all (likely weaker-than-intended failure semantics).

