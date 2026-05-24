# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/cutter/gstcutter.h

Source group: `group-024975-b58a7584fa6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/cutter/README`
- **Purpose:** High-level behavior spec for the `cutter` plugin: detect audio activity via RMS threshold crossing and indicate start/stop of “cut” regions.
- **Important symbols/configuration:** `threshold`, `threshold_dB`, `runlength`, `prelength`; conceptual events `CUT_START`/`CUT_STOP`; pre-record buffering semantics.
- **Dependencies:** Conceptual dependency on RMS computation and timing windows; no build/runtime linkage info here.
- **Integration role:** Serves as user-facing contract for pipeline behavior and tuning knobs (activity thresholding + hysteresis via run length + pre-roll).
- **Risks:** Describes “signals” (`CUT_START`/`CUT_STOP`), while implementation emits bus **element messages** (`"cutter"` with `above` boolean). Also states threshold range “0..1”, but code property bounds are wider.
- **Study notes:** Keep this as intent/reference, but treat runtime behavior as authoritative from `gstcutter.c` docs and bus-message schema.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/cutter/filter.func`
- **Purpose:** Minimal sample-level square-sum/mean-square helper (returns `squaresum / num_samples`).
- **Important symbols/configuration:** `data[]`, `num_samples`, `squaresum`; assumes interleaved 8/16-bit sample stream.
- **Dependencies:** Pure C math loop; no explicit GStreamer API in this snippet.
- **Integration role:** Appears to be a standalone/legacy helper template; not referenced by `meson.build` (not compiled into plugin here).
- **Risks:** Potentially stale documentation/code drift versus actual in-tree implementation macros in `gstcutter.c`.
- **Study notes:** Use `gst_cutter_calculate_*` in `gstcutter.c` as canonical runtime path, not this file.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/cutter/gstcutter.c`
- **Purpose:** Full GStreamer element implementation for silence/activity detection with optional pre-buffering and optional `GstAudioLevelMeta` tagging.
- **Important symbols/configuration:**
  - Defaults: `CUTTER_DEFAULT_THRESHOLD_LEVEL=0.1`, `CUTTER_DEFAULT_THRESHOLD_LENGTH=500ms`, `CUTTER_DEFAULT_PRE_LENGTH=200ms`.
  - Properties: `threshold`, `threshold-dB`, `run-length`, `pre-length`, `leaky`, `audio-level-meta` (since 1.24).
  - Pads/caps: always `sink`/`src`, `audio/x-raw`, formats `{S8,S16}`, interleaved layout.
  - Core flow: `gst_cutter_chain()` computes RMS, tracks `silent_run_length`, flips `silent` state, posts `"cutter"` message (`above`, `timestamp`, `stream-time`, `running-time`), flushes/maintains pre-buffer, pushes/drops based on `leaky`.
- **Dependencies:** `gst/gst.h`, `gst/audio/audio.h`, `math.h`; links against GStreamer base/audio and `libm`.
- **Integration role:** Audio filter/editor plugin registered as `cutter`; interacts with bus messaging (not signal emission) and downstream timing via `GstSegment`.
- **Risks:**
  - `PROP_THRESHOLD_DB` getter uses `20 * log(...)` (natural log), setter uses `pow(10, dB/20)` (base-10), so dB round-trip is inconsistent.
  - Time fields (`threshold_length`, `pre_length`, run-length accumulators) stored as `double` though sourced from nanosecond integers; long-duration precision drift possible.
  - `audio-level-meta` writes `-RMSdB` into `guint8`; extreme low RMS may exceed 8-bit range.
  - Threshold property allows negative/very large doubles; behavior outside expected [0,1] is user-footgun.
- **Study notes:** Message semantics are “above threshold” edges, with hysteresis implemented by `run-length`; pre-buffer acts as delayed output cache until activity resumes.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/cutter/gstcutter.h`
- **Purpose:** Public/instance/class definitions and type macros for `GstCutter`.
- **Important symbols/configuration:**
  - Type macros: `GST_TYPE_CUTTER`, `GST_CUTTER(...)`, etc.
  - `struct _GstCutter` fields map directly to runtime state: threshold params, silence/prebuffer state, `leaky`, `audio_level_meta`, `GstAudioInfo`, `GstSegment`.
  - Class hooks: `cut_start` / `cut_stop` function pointers.
  - Registration declarations: `gst_cutter_get_type()`, `GST_ELEMENT_REGISTER_DECLARE(cutter)`.
- **Dependencies:** `gst/gst.h`; relies on `GstAudioInfo` usage aligned with `.c` include set.
- **Integration role:** ABI/API surface for the plugin internals and registration.
- **Risks:** Header exposes class callbacks for cut events, but `.c` currently uses bus messages; may confuse readers about actual notification mechanism. Include guard end comment typo (`__GST_STEREO_H__`) is cosmetic but signals legacy copy/edit residue.
- **Study notes:** Treat struct fields as the state machine model for silence detection and pre-roll buffering.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/cutter/meson.build`
- **Purpose:** Build wiring for the `gstcutter` plugin shared library.
- **Important symbols/configuration:**
  - Sources: `gstcutter.c`; headers: `gstcutter.h`.
  - Option gate: `if get_option('cutter').disabled() subdir_done()`.
  - Library target: `library('gstcutter', ...)`, installed to `plugins_install_dir`.
  - Plugin doc/source mapping via `plugin_sources += { 'cutter': ... }`.
- **Dependencies:** `gstbase_dep`, `gstaudio_dep`, `libm`; compile args `gst_plugins_good_args`; include dir `configinc`.
- **Integration role:** Registers this element as part of `gst-plugins-good` build/install pipeline.
- **Risks:** `filter.func` is not in `cutter_sources`, reinforcing that it is non-build artifact/stale helper.
- **Study notes:** Build metadata confirms supported runtime math/audio dependencies and optional compilation via Meson feature option.

