# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/monoscope/gstmonoscope.c

Source group: `group-025002-330b03ad8150`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/monoscope/README`
- **Purpose:** Provenance note for monoscope visualization code in this plugin subtree.
- **Important symbols/config:** No code symbols; states origin from alsaplayer (`0.99.54`) and authorship of convolution matcher.
- **Dependencies:** Historical dependency on alsaplayer implementation ideas, not a build-time dependency.
- **Integration role:** Documents why `monoscope.*` and convolution logic exist and their licensing lineage.
- **Risks:** Mixed-license history can be misread; maintainers need to keep file-level license boundaries clear.
- **Study notes:** Treat as legal/history context, not technical behavior documentation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/monoscope/convolve.c`
- **Purpose:** Implements fast correlation/convolution matching using a Karatsuba-style recursive decomposition with a stack-machine executor.
- **Important symbols/config:** `convolve_state` (buffers + stack), `convolve_init`, `convolve_close`, `convolve_match`, internal `convolve_run`, base-case `convolve_4`.
- **Dependencies:** Standard C allocators, `convolve.h`, optional `config.h`.
- **Integration role:** Core signal-alignment primitive used by monoscope to find best matching window before rendering waveform.
- **Risks:**  
  - `convolve_init` does not check `malloc/calloc` failures before dereference/use.  
  - Assumes power-of-two sizing and depth contract from caller.  
  - Uses shared scratch/stack state; not thread-safe for concurrent calls on same `convolve_state`.
- **Study notes:** Algorithm computes match by two `small x small` convolutions over a `big=2*small` input and combines outputs to pick max correlation index, after mean-centering template (`lastchoice`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/monoscope/convolve.h`
- **Purpose:** Public API for convolution matcher state lifecycle and match operation.
- **Important symbols/config:** Opaque `convolve_state`; APIs `convolve_init(int depth)`, `convolve_close`, `convolve_match(const int*, const short*, convolve_state*)`.
- **Dependencies:** C/C++ compatibility guards (`extern "C"`); no GStreamer types.
- **Integration role:** Boundary between monoscope renderer and convolution engine implementation.
- **Risks:** Header does not document failure modes or required array sizes explicitly; correctness depends on caller honoring depth-derived sizes.
- **Study notes:** Keep depth/array-size invariants aligned with `monoscope.h` constants.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/monoscope/gstmonoscope.c`
- **Purpose:** GStreamer element implementation converting mono S16 audio into video oscilloscope frames.
- **Important symbols/config:**  
  - Element type/registration: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`, `GST_PLUGIN_DEFINE`.  
  - Pads/caps templates (`audio/x-raw` sink mono S16, `video/x-raw` src `BGRx/xRGB`, fixed scope dimensions by default).  
  - Data path: `gst_monoscope_chain`, negotiation helpers, event handlers, state changes.
- **Dependencies:** GStreamer core/base/audio/video APIs, `gstadapter`, local `monoscope.h` renderer.
- **Integration role:** Plugin-facing bridge: handles caps negotiation, timestamping, buffering, bufferpool allocation, and hands sample windows to `monoscope_update`.
- **Risks:**  
  - QoS skip path is compiled out (`#if 0`), so late-frame handling is intentionally incomplete.  
  - `spf < convolver_big` resampling path uses indexed copy with `MIN((guint)off, spf)` (edge quality/accuracy tradeoff).  
  - On pool replacement, code activates old pool (`TRUE`) before unref, which looks suspicious for teardown intent.
- **Study notes:** Segment forwarding is deferred until caps negotiated to preserve event order; this is key for pipeline correctness.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/monoscope/gstmonoscope.h`
- **Purpose:** Declares `GstMonoscope` instance/class structures and element type macros.
- **Important symbols/config:** `GstMonoscope` fields for pads, adapter, timing (`next_ts`, `frame_duration`, `spf`), QoS (`proportion`, `earliest_time`), video format state, and `visstate`.
- **Dependencies:** `gst/gst.h`, `gst/base/gstadapter.h`, GObject type system.
- **Integration role:** Shared internal contract between element implementation and type system/registration.
- **Risks:** Mutable shared fields require lock discipline (`proportion`, `earliest_time` marked “with LOCK”); misuse can cause racey QoS behavior.
- **Study notes:** Structure shows this is a push-mode transform-like element implemented directly on `GstElement`, not `GstBaseTransform`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/monoscope/meson.build`
- **Purpose:** Build definition for monoscope plugin library and doc source aggregation.
- **Important symbols/config:** `monoscope_sources`, `monoscope_headers`, option gate `get_option('monoscope').disabled()`, `library('gstmonoscope', ...)`.
- **Dependencies:** Links against `gstbase_dep`, `gstaudio_dep`, `gstvideo_dep`; uses shared plugin args/include dirs.
- **Integration role:** Registers sources into plugin build/install flow and plugin docs metadata mapping (`plugin_sources`).
- **Risks:** Feature can be silently omitted when Meson option disables it; downstream expectations must match build options.
- **Study notes:** Installation target is plugin dir (`plugins_install_dir`), so runtime discovery depends on GStreamer plugin path resolution.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/monoscope/monoscope.c`
- **Purpose:** Visualization engine: stabilizes waveform via convolution-based alignment and rasterizes colored bar-style oscilloscope output.
- **Important symbols/config:** `colors_init`, `monoscope_init`, `monoscope_update`, `monoscope_close`; uses `convolver_*` and `scope_*` constants.
- **Dependencies:** GLib macros/types (`g_return_val_if_fail`, `CLAMP`, `MAX`, `guint32`, `gint16`), `convolve` API.
- **Integration role:** Pure rendering/state logic called per-frame by `gstmonoscope.c`; returns raw pixel buffer.
- **Risks:**  
  - Hard constraint to `256x128` despite parameterized API (`g_return_val_if_fail`).  
  - Uses running averages (`avgEq`, `avgMax`) for smoothing, which intentionally trades responsiveness for stability.  
  - No null-check guard around `stateptr->cstate` after `convolve_init`.
- **Study notes:** Output image is repeatedly cleared and redrawn (waveform + grid); color table maps amplitude height to green→yellow→red gradient.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/monoscope/monoscope.h`
- **Purpose:** Declares monoscope renderer constants, state struct, and public renderer API.
- **Important symbols/config:**  
  - Fixed algorithm/display constants: `convolver_depth=8`, `convolver_small=256`, `convolver_big=512`, `scope_width=256`, `scope_height=128`.  
  - `struct monoscope_state` buffers (`copyEq`, `avgEq`, `display`, `colors`) and `convolve_state *cstate`.
- **Dependencies:** `glib.h`, local `convolve.h`.
- **Integration role:** Couples renderer geometry and convolution sizing to caller expectations in GStreamer element.
- **Risks:** Compile-time fixed sizes make adaptability limited; any change must stay consistent across renderer, caps templates, and processing logic.
- **Study notes:** API expects exactly `convolver_big` mono samples per update call; upstream caller must resample/batch accordingly.

