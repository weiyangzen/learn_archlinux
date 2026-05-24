# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstshagadelic.h

Source group: `group-024982-da34f125a984`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstaging.c`
- **Purpose:** Implements `agingtv`, a realtime “old film” effect (color fading + scratches + pits + dust) as a `GstVideoFilter`.
- **Important symbols/config:** Properties `scratch-lines`, `color-aging`, `pits`, `dusts`; helpers `coloraging()`, `scratching()`, `pits()`, `dusts()`; defaults via `DEFAULT_*`; caps limited to 32-bit packed RGB/BGR variants by endianness.
- **Dependencies:** GStreamer core/video base classes; shared `fastrand()` from `gsteffectv.h`; math/string helpers.
- **Integration role:** Registered via `GST_ELEMENT_REGISTER_DEFINE(agingtv, ...)`; per-frame sync with controllable properties using stream time (`gst_object_sync_values`).
- **Risks/study notes:** `set_property` is unlocked while `transform_frame` reads state (possible data races); `scratching()` uses `break` when a single scratch exits bounds (stops processing remaining lines for that frame); stochastic behavior is deterministic global-LCG-driven.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstaging.h`
- **Purpose:** Declares `GstAgingTV` type/state and class.
- **Important symbols/config:** `scratch` struct (`life/x/dx/init`), `SCRATCH_MAX=20`, booleans for effect toggles, state fields (`coloraging_state`, intervals, scratches array).
- **Dependencies:** `gst/video/gstvideofilter.h` inheritance (`GstVideoFilter videofilter`).
- **Integration role:** ABI for `gstaging.c` implementation and plugin registration.
- **Risks/study notes:** Mostly private state exposed in struct layout (legacy GObject style); any ABI change requires caution.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstdice.c`
- **Purpose:** Implements `dicetv`, dividing frame into square blocks and rotating each block by 0/90/180/270° based on a precomputed random map.
- **Important symbols/config:** Property `square-bits` (`MIN=0`, `MAX=5`, default `4`); `DiceDir` enum; map generation in `gst_dicetv_create_map()`.
- **Dependencies:** GStreamer `set_info`/`transform_frame`; shared `fastrand()`.
- **Integration role:** Rebuilds block-rotation map on caps renegotiation and property changes.
- **Risks/study notes:** `dicemap` allocation uses `width * width` instead of `width * height` (suspicious size bug); map only covers `width>>bits`, `height>>bits` full blocks (remainder pixels are effectively untouched by loops).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstdice.h`
- **Purpose:** Declares `GstDiceTV` type and state.
- **Important symbols/config:** `dicemap` pointer and geometry/cache fields (`g_cube_bits`, `g_cube_size`, `g_map_height`, `g_map_width`).
- **Dependencies:** `GstVideoFilter` base class.
- **Integration role:** Shared state contract for mapping and transform routines.
- **Risks/study notes:** No explicit padding/remainder handling fields; behavior depends on `set_info` dimensions and bit shifts.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstedge.c`
- **Purpose:** Implements `edgetv`, a stylized edge detector using per-channel squared differences and a 4x4 blocky output pattern.
- **Important symbols/config:** Internal `map` stores prior horizontal/vertical edge values (`*2` slots per map pixel); format caps constrained by endianness.
- **Dependencies:** GStreamer video filter lifecycle; map allocation in `set_info`, reset in `start`.
- **Integration role:** Stateless input/output at API boundary, but internal temporal map gives persistence across frames.
- **Risks/study notes:** Pointer math is dense and fragile; algorithm assumes 4-pixel stepping and may behave oddly on small dimensions (`map_width/height` near boundaries).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstedge.h`
- **Purpose:** Declares `GstEdgeTV` type and working buffers.
- **Important symbols/config:** `map_width`, `map_height`, `map`, `video_width_margin`.
- **Dependencies:** `GstVideoFilter`.
- **Integration role:** Storage for `gstedge.c` edge-history computation.
- **Risks/study notes:** State tightly coupled to `set_info`; misuse before negotiation would break transform assumptions.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gsteffectv.c`
- **Purpose:** Plugin entrypoint that registers all Effectv elements (`edgetv`, `agingtv`, `dicetv`, `warptv`, etc.).
- **Important symbols/config:** `plugin_init()` with `GST_ELEMENT_REGISTER(...)` calls; `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** All individual element headers and GStreamer plugin macros.
- **Integration role:** Central integration hub for the `effectv` shared object.
- **Risks/study notes:** Uses `ret |= ...`; success semantics depend on macro return convention (non-zero treated as true), so partial failures may be masked as long as one registration succeeds.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gsteffectv.h`
- **Purpose:** Shared declarations for registering Effectv elements and shared utility RNG.
- **Important symbols/config:** `GST_ELEMENT_REGISTER_DECLARE(...)` for all elements; inline `fastrand()` LCG.
- **Dependencies:** GStreamer core headers.
- **Integration role:** Common include used by per-effect sources for registration linkage and pseudo-randomness.
- **Risks/study notes:** `fastrand_val` is function-static global, not thread-safe/reentrant; all effects share same RNG stream.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstop.c`
- **Purpose:** Implements `optv` optical-art effect using thresholded luma + precomputed pattern maps + palette animation.
- **Important symbols/config:** Enum property `mode` (`maelstrom`, `radiation`, `horizontal-stripes`, `vertical-stripes`), properties `speed`, `threshold`; `opmap[4]`, `diff` buffers; static grayscale `palette[256]`.
- **Dependencies:** GStreamer video filter, `libm` (`sqrt`, `atan2`), shared `fastrand` indirectly not used in core transform.
- **Integration role:** Negotiation-time allocation/build of maps; per-frame phase stepping and compositing.
- **Risks/study notes:** `set_info` reallocates full-frame maps (memory cost scales with resolution); transform returns `NOT_NEGOTIATED` if map absent (good guard).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstop.h`
- **Purpose:** Declares `GstOpTV` state.
- **Important symbols/config:** Properties/state (`mode`, `speed`, `threshold`, `phase`), pointers for `opmap` and `diff`.
- **Dependencies:** `GstVideoFilter`.
- **Integration role:** Runtime state backing for pattern selection and temporal animation.
- **Risks/study notes:** Header stores private pointers directly; lifetime must follow `set_info`/`finalize`.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstquark.c`
- **Purpose:** Implements `quarktv` motion-dissolve by sampling each output pixel from a random prior frame in a ring of stored buffers.
- **Important symbols/config:** Property `planes` (1..64, default 16); `planetable` of `GstBuffer*`; `current_plane` ring index.
- **Dependencies:** GStreamer buffer ref/unref/extract APIs; shared `fastrand`.
- **Integration role:** Maintains temporal frame history and random temporal compositing in `transform_frame`.
- **Risks/study notes:** Per-pixel `gst_buffer_extract` is expensive; loop `while (--area)` skips index `0` pixel (likely unintended); property change path carefully migrates existing plane refs.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstquark.h`
- **Purpose:** Declares `GstQuarkTV` state structure.
- **Important symbols/config:** `area`, `planes`, `current_plane`, `GstBuffer **planetable`.
- **Dependencies:** `GstVideoFilter`.
- **Integration role:** Holds temporal buffer ring metadata for `gstquark.c`.
- **Risks/study notes:** Buffer ownership discipline is critical; code relies on strict refcount handling.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstradioac.c`
- **Purpose:** Implements `radioactv`, a motion-highlight/blur/zoom effect with modes (normal/strobe/strobe2/trigger) and color palettes.
- **Important symbols/config:** Enum properties `mode`, `color`, plus `interval`, `trigger`; constants `COLORS`, `MAGIC_THRESHOLD`, `RATIO`; core stages `image_bgsubtract_update_y()`, `blur()`, `zoom()`.
- **Dependencies:** GStreamer video filter, `libm`, shared `fastrand`.
- **Integration role:** Heavy per-frame temporal processing with background model + blur/zoom buffer feedback.
- **Risks/study notes:** `buf_margin_right` is computed as `height - buf_width - buf_margin_left` (looks like width/height mix-up); width hard-limit via `buf_width_blocks > 255`; multiple large allocations per renegotiation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstradioac.h`
- **Purpose:** Declares `GstRadioacTV` runtime state.
- **Important symbols/config:** Mode/color/interval/trigger, strobe timing `snaptime`, many processing buffers (`snapframe`, `blurzoombuf`, `background`, tables).
- **Dependencies:** `GstVideoFilter`.
- **Integration role:** Central state container for radioactv pipeline stages.
- **Risks/study notes:** Memory footprint is substantial at high resolutions; struct includes many tightly coupled derived dimensions/margins.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstrev.c`
- **Purpose:** Implements `revtv`, waveform-monitor-like line drawing effect based on per-pixel luma deflection.
- **Important symbols/config:** Properties `delay`, `linespace`, `gain`; draw color constant `THE_COLOR`.
- **Dependencies:** GStreamer video filter APIs.
- **Integration role:** Pure transform with black clear + sampled line plotting each frame.
- **Risks/study notes:** Loop uses `for (x = 0; x <= width; x++)` which reads/writes one pixel past row bounds; `delay`/`vgrabtime` currently stored but not used in transform logic.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstrev.h`
- **Purpose:** Declares `GstRevTV` state.
- **Important symbols/config:** `vgrabtime`, `vgrab`, `linespace`, `vscale`.
- **Dependencies:** `GstVideoFilter`.
- **Integration role:** Holds user-configurable control parameters for rendering.
- **Risks/study notes:** Presence of seemingly unused fields suggests legacy behavior not fully wired.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstripple.c`
- **Purpose:** Implements `rippletv` (motion-triggered or synthetic rain ripples) using wave simulation maps and refractive remap rendering.
- **Important symbols/config:** Properties `reset` (write-only), `mode` (`motion-detection`/`rain`); simulation constants `point`, `impact`, `decay`, `loopnum`; maps `map1/2/3`, `vtable`.
- **Dependencies:** GStreamer lifecycle + shared `fastrand`; multiple frame-sized buffers.
- **Integration role:** Advanced temporal effect: motion detection or raindrop forcing -> wave propagation -> displacement render.
- **Risks/study notes:** Contains explicit FIXME about resize-related memory corruption and forces fixed caps as workaround; `drop()` has a suspicious assignment mixing `q` and `p` neighbor writes (`*(q + map_w + 1) = *(p + map_w + 1)`).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstripple.h`
- **Purpose:** Declares `GstRippleTV` state and simulation buffers.
- **Important symbols/config:** Background/diff buffers, wave maps (`map/map1/map2/map3`), displacement table, rain-state machine fields.
- **Dependencies:** `GstVideoFilter`.
- **Integration role:** Data model for ripple simulation and rain generator.
- **Risks/study notes:** Many mutable counters/probabilities; correctness depends on consistent reset/start behavior.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstshagadelic.c`
- **Purpose:** Implements `shagadelictv`, psychedelic color-mask effect using moving ripple/spiral lookup textures.
- **Important symbols/config:** Precomputed `ripple` and `spiral` arrays; animated offsets/velocities (`rx/ry/bx/by`, `rvx...`); phase stepping.
- **Dependencies:** GStreamer video filter, `libm` (`sqrt`, `atan2`), shared `fastrand`.
- **Integration role:** Negotiation-time table build; per-frame mask generation over thresholded input.
- **Risks/study notes:** Caps are narrow (`BGRx` little-endian or `xRGB` big-endian only); heavy table sizes (`ripple` is `area*4` bytes).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstshagadelic.h`
- **Purpose:** Declares `GstShagadelicTV` state.
- **Important symbols/config:** Pattern buffers, phase, moving sample origins and velocities.
- **Dependencies:** `GstVideoFilter`.
- **Integration role:** Runtime state for table-based psychedelic compositing.
- **Risks/study notes:** No explicit locking around mutable motion fields in transform (single-threaded transform assumed by framework).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gststreak.c`
- **Purpose:** Implements `streaktv` afterimage effect by accumulating multiple decimated temporal planes; optional feedback mode approximates BaltanTV behavior.
- **Important symbols/config:** Property `feedback`; `PLANES=32`; ring index `plane`; stride mask/shift differ by mode.
- **Dependencies:** GStreamer video filter; large contiguous planebuffer allocation.
- **Integration role:** Frame-history compositing effect with stateful multi-plane memory.
- **Risks/study notes:** Property change blocked in `>= PAUSED` (runtime mutability intentionally restricted); memory cost is `width*height*4*PLANES` `guint32`s (very large at HD+).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gststreak.h`
- **Purpose:** Declares `GstStreakTV` state and plane table layout.
- **Important symbols/config:** `feedback`, `planebuffer`, `planetable[PLANES]`, `plane`.
- **Dependencies:** `GstVideoFilter`.
- **Integration role:** Supports temporal accumulation algorithm in `gststreak.c`.
- **Risks/study notes:** Compile-time `PLANES` fixed at 32, not runtime-tunable.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstvertigo.c`
- **Purpose:** Implements `vertigotv`, recursive zoom/rotate blend with feedback from previous output buffer.
- **Important symbols/config:** Properties `speed` (`phase_increment`) and `zoom-speed` (`zoomrate`); dynamic parameters from `gst_vertigotv_set_parms()`.
- **Dependencies:** GStreamer video filter + `libm`.
- **Integration role:** Allocates two frame buffers at negotiation and ping-pongs each frame.
- **Risks/study notes:** Bounds clamp sets `if (i >= area) i = area` (off-by-one, should be `area-1`); transform updates shared geometric state without explicit object lock.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstvertigo.h`
- **Purpose:** Declares `GstVertigoTV` state.
- **Important symbols/config:** Buffer pointers, fixed-point affine params (`dx/dy/sx/sy`), phase and user controls.
- **Dependencies:** `GstVideoFilter`.
- **Integration role:** Stores recursive transform state across frames.
- **Risks/study notes:** Correctness sensitive to dimension changes; relies on `set_info` reset.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstwarp.c`
- **Purpose:** Implements `warptv`, sinusoid-driven spatial warp using radial distance lookup and time-varying coordinate table.
- **Important symbols/config:** Global `sintable`, per-instance `disttable`, per-frame `ctable`; `tval` animation phase.
- **Dependencies:** GStreamer video filter, `libm`, shared plugin infra.
- **Integration role:** `set_info` rebuilds `disttable`; `transform_frame` computes warped sampling with clamped coordinates.
- **Risks/study notes:** Distortion table depends strictly on negotiated size; heavy per-pixel math but mostly table-driven; no user-facing properties (behavior fixed).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/gstwarp.h`
- **Purpose:** Declares `GstWarpTV` state.
- **Important symbols/config:** `disttable`, `ctable[1024]`, `tval`.
- **Dependencies:** `GstVideoFilter`.
- **Integration role:** Supports per-frame warp lookup computation.
- **Risks/study notes:** `disttable` lifetime tied to caps renegotiation/finalize; no extra guards if transform called before `set_info`.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/effectv/meson.build`
- **Purpose:** Build definition for the `effectv` plugin library.
- **Important symbols/config:** `effect_sources`/`effect_headers`, `plugin_sources` docs path registration, `get_option('effectv').disabled()` gate, `library('gsteffectv', ...)`.
- **Dependencies:** Meson targets depend on `gst_dep`, `gstbase_dep`, `gstvideo_dep`, `libm`, and common compile args/include dirs.
- **Integration role:** Produces installable plugin shared library and documentation source mapping.
- **Risks/study notes:** Source/header lists are manual; adding/removing effect files requires synchronized Meson updates.

