# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstgaudieffectsorc-dist.h

Source group: `group-024456-71ed64643ce6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/blur-example.py`
- **Purpose:** Demo pipeline for `gaussianblur` with time-varying `sigma`.
- **Important symbols/config:** `gst.parse_launch(...)`, element named `vf`, `gst.Controller` keyframes for `sigma` at 0s/5s/25s.
- **Dependencies:** Python GObject + `pygst` + GStreamer **0.10** bindings (`gst`, `gobject.threads_init()`).
- **Integration role:** Developer/sample script to exercise runtime controllable property behavior.
- **Risks:** Uses deprecated 0.10 API and `xvimagesink`; not representative of modern GStreamer 1.x Python usage.
- **Study notes:** Good reference for how controllable properties are expected to be synced by element code (`gst_object_sync_values`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/burn-example.py`
- **Purpose:** Demo pipeline for `burn` effect with animated `adjustment`.
- **Important symbols/config:** `adjustment` set initially to `128`, then controller ramps `128 -> 256 -> 0`.
- **Dependencies:** Same legacy Python GStreamer 0.10 stack as `blur-example.py`.
- **Integration role:** Test/sample for property control path in `gstburn.c`.
- **Risks:** Same obsolescence/runtime availability issues as other pygst examples.
- **Study notes:** Confirms intended property range use up to `256`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstburn.c`
- **Purpose:** Implements `burn` `GstVideoFilter` effect (color curve-style adjustment).
- **Important symbols/config:** `PROP_ADJUSTMENT` (`0..256`, default `175`, controllable), caps `BGRx/RGBx` or `xBGR/xRGB`, `gaudi_orc_burn(...)`.
- **Dependencies:** GStreamer base/video filter APIs, ORC-generated function from `gstgaudieffectsorc`.
- **Integration role:** Runtime frame transform path for `burn`; registered by plugin entrypoint.
- **Risks:** Property set path writes without lock while get/transform read with lock (common in older plugins, but concurrency semantics are loose). Effect correctness/perf depends on generated ORC code path.
- **Study notes:** Clear template for controllable-property sync in `transform_frame` via segment stream-time + `gst_object_sync_values`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstburn.h`
- **Purpose:** Type/instance declaration for `GstBurn`.
- **Important symbols/config:** `GstBurn { GstVideoFilter videofilter; gint adjustment; }`, type macros, `GST_ELEMENT_REGISTER_DECLARE(burn)`.
- **Dependencies:** `gst/video/gstvideofilter.h`.
- **Integration role:** Public internal header shared by implementation and plugin registration unit.
- **Risks:** `adjustment` stored as `gint` while property is uint; range enforcement is in GObject property layer.
- **Study notes:** Standard GObject boilerplate; no extra state beyond one parameter.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstchromium.c`
- **Purpose:** Implements `chromium` color-distortion effect using cosine lookup remapping.
- **Important symbols/config:** `PROP_EDGE_A`/`PROP_EDGE_B` (`0..256`), global cosine table (`cosTable[1024]`), `transform(...)` channel formula.
- **Dependencies:** GStreamer video filter APIs, `<math.h>` for cosine table initialization.
- **Integration role:** One of the Gaudi effects registered by plugin.
- **Risks:** Global mutable table/state (`cosTable*` globals) initialized from instance init; no one-time guard and not thread-safe by design, though data is deterministic. Uses approximate `pi`.
- **Study notes:** Fast per-pixel mapping approach (lookup table) rather than per-pixel trig.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstchromium.h`
- **Purpose:** Type/struct declarations for `GstChromium`.
- **Important symbols/config:** `edge_a`, `edge_b` fields; standard type macros and register declare.
- **Dependencies:** GStreamer video filter headers.
- **Integration role:** Shared declaration for implementation and registry glue.
- **Risks:** Header comment typo (`>>`) indicates legacy/low-maintenance code quality.
- **Study notes:** Minimal state; all algorithm-heavy logic is in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstdilate.c`
- **Purpose:** Implements morphological-style effect: dilate (brightest neighbor) or erode (darkest neighbor).
- **Important symbols/config:** Boolean `erode` property (`GST_PARAM_CONTROLLABLE`), luminance helper, 4-neighbor compare in `transform`.
- **Dependencies:** GStreamer video filter APIs.
- **Integration role:** Real-time effect element in Gaudi plugin.
- **Risks:** Likely boundary bug: `up = src - width; if (up < src) up = src;` is always true, so “up” neighbor is effectively disabled.
- **Study notes:** Operates on weighted luminance (`90R + 115G + 51B`) to pick replacement pixel.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstdilate.h`
- **Purpose:** Type declaration for `GstDilate`.
- **Important symbols/config:** single private field `gboolean erode`.
- **Dependencies:** GStreamer video filter headers.
- **Integration role:** Declares element type for implementation/registration.
- **Risks:** None beyond general header boilerplate.
- **Study notes:** Effect behavior entirely toggled by one property.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstdodge.c`
- **Purpose:** Implements `dodge` saturation/brightening effect with per-channel formula.
- **Important symbols/config:** No public properties; transform formula `c = (256*c)/(256-c)` then clamp.
- **Dependencies:** GStreamer video filter APIs.
- **Integration role:** Stateless effect in plugin set.
- **Risks:** Numerically aggressive near 255; heavy clipping likely, but denominator never zero for 8-bit input.
- **Study notes:** Simplest element pattern here: no custom params, just frame loop.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstdodge.h`
- **Purpose:** Type declaration for stateless `GstDodge`.
- **Important symbols/config:** Struct only embeds `GstVideoFilter`.
- **Dependencies:** GStreamer video filter headers.
- **Integration role:** Required for type system and plugin registration.
- **Risks:** None specific.
- **Study notes:** Confirms no runtime-tunable properties for dodge.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstexclusion.c`
- **Purpose:** Implements `exclusion` color effect with configurable `factor`.
- **Important symbols/config:** `PROP_FACTOR` range `1..175` default `175`; per-channel arithmetic + clamp.
- **Dependencies:** GStreamer video filter APIs.
- **Integration role:** Effect element with controllable parameter and timestamp-based sync.
- **Risks:** Formula asymmetry appears suspicious (`red` path uses `green*red`; others use same-channel products), may be intentional style or a logic defect.
- **Study notes:** Restricting factor min to `1` avoids divide-by-zero in formula.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstexclusion.h`
- **Purpose:** Type declaration for `GstExclusion`.
- **Important symbols/config:** Private field `gint factor`.
- **Dependencies:** GStreamer video filter headers.
- **Integration role:** Interface between implementation and plugin registration.
- **Risks:** None beyond standard boilerplate.
- **Study notes:** Parameter stored as signed int though exposed as uint property.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstgaudieffectsorc-dist.c`
- **Purpose:** Auto-generated ORC C implementation/fallback for `gaudi_orc_burn`.
- **Important symbols/config:** `gaudi_orc_burn(...)`, `DISABLE_ORC` fallback path, runtime `OrcProgram` compile path with static bytecode.
- **Dependencies:** GLib, optional Orc runtime (`<orc/orc.h>`), generated type macros/unions.
- **Integration role:** Performance backend used by `gstburn.c` (SIMD/JIT when available, C fallback otherwise).
- **Risks:** Generated file should not be manually edited; subtle arithmetic behavior tied to ORC semantics.
- **Study notes:** Useful to inspect exact burn math and safeguards (e.g., guarded divide yielding 255 on zero divisor).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstgaudieffectsorc-dist.h`
- **Purpose:** Auto-generated declarations/types for ORC-generated routines.
- **Important symbols/config:** Declares `gaudi_orc_burn(...)`; includes ORC integer typedef compatibility block.
- **Dependencies:** GLib; C/C++ linkage guards.
- **Integration role:** Included by burn implementation when using distributed generated artifacts.
- **Risks:** Duplicated typedef blocks can clash if inclusion guards are altered elsewhere.
- **Study notes:** Treat as build artifact source, not hand-maintained API.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstgaudieffectsorc.orc`
- **Purpose:** Source DSL for ORC kernel implementing burn effect math.
- **Important symbols/config:** Function `gaudi_orc_burn`, param `adj`, constants `c255/c7/c1`, vector ops (`x4` instructions).
- **Dependencies:** ORC compiler (`orcc`) in build pipeline.
- **Integration role:** Canonical source used to generate `gstgaudieffectsorc.c/.h`.
- **Risks:** Manual edits require regeneration; mismatches with distributed `-dist` files can cause confusion.
- **Study notes:** Best file to understand intended kernel logic independent of generated C noise.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstgaussblur.c`
- **Purpose:** Implements `gaussianblur`/sharpen filter with separable convolution and controllable `sigma`.
- **Important symbols/config:** Caps fixed to `AYUV`; `PROP_SIGMA` range `-20..20` (negative means sharpen); kernel cache via `cur_sigma`; `set_info` allocates temp buffer by stride*height.
- **Dependencies:** GStreamer video filter APIs, GLib allocators, `<math.h>`.
- **Integration role:** Higher-complexity effect in plugin family; can be animated via controller (as shown in example script).
- **Risks:** `make_gaussian_kernel` computes terms with `sigma` before special-casing window size, so `sigma==0` causes divide-by-zero expressions (even if smoothing is skipped later). `smoothedim` field exists but is unused.
- **Study notes:** Uses efficient separable blur (x then y) with partial-sum normalization at edges.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstgaussblur.h`
- **Purpose:** Type/state definition for Gaussian blur element.
- **Important symbols/config:** Stores dimensions, stride, sigma state, kernel arrays, temp image buffer.
- **Dependencies:** GStreamer video filter headers.
- **Integration role:** Shared structure for lifecycle/allocation and transform operations.
- **Risks:** Contains `gint16 *smoothedim` not used in current `.c` logic, indicating legacy residue.
- **Study notes:** State layout reveals caching strategy (rebuild kernel only when sigma changes).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstplugin.c`
- **Purpose:** Plugin entrypoint registering all Gaudi effect elements.
- **Important symbols/config:** `plugin_init`, `GST_PLUGIN_DEFINE`, registers `burn/chromium/dilate/dodge/exclusion/solarize/gaussianblur`.
- **Dependencies:** GStreamer core plugin API; all effect headers.
- **Integration role:** Single module-level hook exposing elements to GStreamer registry.
- **Risks:** `ret |= GST_ELEMENT_REGISTER(...)` means init succeeds if any registration succeeds; failures can be masked instead of requiring all registrations.
- **Study notes:** Central place to confirm full element set and plugin metadata (`gaudieffects`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstsolarize.c`
- **Purpose:** Implements configurable solarize/inversion curve effect.
- **Important symbols/config:** Properties `threshold`, `start`, `end` (`0..256`), triangular mapping using `period`, `up_length`, `down_length`.
- **Dependencies:** GStreamer video filter APIs.
- **Integration role:** Tunable artistic effect with controller-compatible properties.
- **Risks:** Parameter combinations are weakly validated; `end < start` yields negative `period` behavior via modulo arithmetic.
- **Study notes:** Includes guard defaults (`period/up/down` initialized to 1) to avoid zero-division cases.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/gstsolarize.h`
- **Purpose:** Type declaration for `GstSolarize`.
- **Important symbols/config:** Private fields `threshold`, `start`, `end`.
- **Dependencies:** GStreamer video filter headers.
- **Integration role:** GObject type exposure for implementation and registration.
- **Risks:** None specific.
- **Study notes:** Mirrors property model in `.c` directly.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/gaudieffects/meson.build`
- **Purpose:** Build wiring for Gaudi effects plugin and ORC code generation/fallback.
- **Important symbols/config:** `gaudio_sources/gaudio_headers`, option gate `get_option('gaudieffects').disabled()`, ORC path (`have_orcc` generates from `.orc`, else copy `-dist`), library target `gstgaudieffects`.
- **Dependencies:** Meson, GStreamer deps (`gstbase_dep`, `gstvideo_dep`), `orc_dep`, `libm`.
- **Integration role:** Defines compilation, plugin docs source mapping, install target, and ORC artifact flow.
- **Risks:** If `have_orcc` differs across environments, generated-vs-distributed code path can diverge behavior/perf.
- **Study notes:** Good map of what belongs to this plugin and where build-time feature switches apply.

