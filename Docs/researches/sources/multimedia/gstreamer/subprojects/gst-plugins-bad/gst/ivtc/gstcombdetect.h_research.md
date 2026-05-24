# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/ivtc/gstcombdetect.h

Source group: `group-024464-6cb106224dd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/ivtc/gstcombdetect.c`

- **Purpose**
  - Implements `combdetect` (`GstVideoFilter`) to detect combing artifacts on raw video and overlay zebra stripes on detected pixels for visualization/debug.
- **Important symbols/configuration**
  - `G_DEFINE_TYPE_WITH_CODE(GstCombDetect, ..., GST_TYPE_VIDEO_FILTER)` and `GST_ELEMENT_REGISTER_DEFINE(combdetect, ...)`.
  - Caps are constrained by `VIDEO_CAPS`: planar YUV (`I420`, `Y444`, `Y42B`), width `1..2048` (`MAX_WIDTH`), video size/fps ranges.
  - `gst_comb_detect_transform_caps()` advertises/forces `interlace-mode` handling:
    - SRC direction: allows `interleaved|mixed|progressive`.
    - SINK direction: forces `progressive`.
  - `gst_comb_detect_set_info()` caches `GstVideoInfo` in instance (`vinfo`).
  - `gst_comb_detect_transform_frame()`:
    - Copies chroma planes untouched.
    - Luma-plane comb detector uses 3-line neighborhood and run-length-like `thisline[]` accumulation.
    - Marks strong combing (`thisline[i] > 100`) with alternating zebra (`235`/`16`).
- **Dependencies**
  - GStreamer core/video/base transform APIs (`gst/gst.h`, `gst/video/*`), GLib value/caps APIs, libc `memcpy/memset`.
- **Integration role**
  - Built into same plugin as `ivtc`; useful as a diagnostic filter in pipelines to inspect combing presence.
- **Risks**
  - Hard width cap (`MAX_WIDTH=2048`) tied to fixed stack array; wider video unsupported by caps.
  - Uses `static int z` in frame transform (shared across instances/threads), not instance-local.
  - Thresholds are hardcoded (`±5`, `>100`), no runtime tuning properties.
- **Study notes**
  - Detection logic closely mirrors `get_comb_score()` in `gstivtc.c`; compare both to understand scoring vs visualization paths.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/ivtc/gstcombdetect.h`

- **Purpose**
  - Public/private header defining `GstCombDetect` type, class, and registration declaration.
- **Important symbols/configuration**
  - Type macros: `GST_TYPE_COMB_DETECT`, `GST_COMB_DETECT`, etc.
  - `struct _GstCombDetect` extends `GstVideoFilter` and stores `GstVideoInfo vinfo`.
  - `GST_ELEMENT_REGISTER_DECLARE(combdetect)` for plugin registration linkage.
- **Dependencies**
  - `gst/video/video.h`, `gst/video/gstvideofilter.h`.
- **Integration role**
  - Shared contract between implementation and plugin registration (`gstivtc.c` registers this element).
- **Risks**
  - Macro bug: `GST_IS_COMB_DETECT_CLASS(obj)` uses `klass` token in body, likely typo and compile/use hazard if invoked.
- **Study notes**
  - No public properties/signals exposed; element behavior is fixed by implementation constants.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/ivtc/gstivtc.c`

- **Purpose**
  - Implements `ivtc` inverse-telecine filter (`GstBaseTransform`) to reconstruct progressive frames from telecined interlaced input; also hosts plugin init registering both `ivtc` and `combdetect`.
- **Important symbols/configuration**
  - Registration/type: `G_DEFINE_TYPE_WITH_CODE(GstIvtc, ..., GST_TYPE_BASE_TRANSFORM)`, `GST_ELEMENT_REGISTER_DEFINE(ivtc, ...)`.
  - Caps path:
    - `gst_ivtc_transform_caps()` adjusts `interlace-mode` and removes `framerate` field before renegotiation.
    - `gst_ivtc_fixate_caps()` chooses output fps (`24000/1001` for `30000/1001` input, else `24/1` fallback).
  - Runtime setup: `gst_ivtc_set_caps()` loads video infos and computes `field_duration = 1/(2*input_fps)`.
  - Event handling: `gst_ivtc_sink_event()` flushes state on SEGMENT and resets timeline (`current_ts`).
  - Field queueing:
    - `add_field()` derives per-field timestamps using `TFF/RFF/ONEFIELD` flags and maps read frames.
    - Queue bounded by `GST_IVTC_MAX_FIELDS`.
  - Reconstruction/scoring:
    - `similarity()` calls `get_comb_score()` on candidate field pairs.
    - `reconstruct()` combines two complementary-parity fields.
    - `reconstruct_single()` does spatial interpolation (edge-aware luma, simpler chroma) when no good pair.
    - `gst_ivtc_construct_frame()` chooses previous/next/single strategy via threshold (`THRESHOLD=100`), retires used fields, stamps output PTS/DTS/duration, clears interlace flags.
  - Transform loop:
    - `gst_ivtc_transform()` accumulates fields from each input buffer, drops too-old queued fields, outputs frame(s) when enough fields exist, may push extra frames directly via src pad.
- **Dependencies**
  - GStreamer base/video APIs, buffer flags/timestamps/segments, libc (`memcpy/memmove/memset`), math header included but effectively minimal use.
- **Integration role**
  - Core algorithmic element in `gst-plugins-bad` `ivtc` plugin; transforms cadence-converted interlaced content back to progressive timing/content.
- **Risks**
  - Hardcoded `MAX_WIDTH=2048` and stack arrays limit supported widths.
  - Several heuristics are fixed constants; no adaptive/model-based cadence detection.
  - Commented FIXME: duration generation noted as potentially incorrect for some cadence/output scenarios.
  - `gst_ivtc_flush()` drops pending fields without emitting drained output (explicit FIXME).
  - Possible sensitivity to non-telecine interlaced sources and noisy material (threshold-based comb metric).
- **Study notes**
  - Key flow to trace: `transform` -> `add_field` -> `construct_frame` -> `retire_fields`.
  - Understand behavior by inspecting how `TFF/RFF/ONEFIELD` expand one input buffer into 1–3 queued fields.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/ivtc/gstivtc.h`

- **Purpose**
  - Declares `GstIvtc`/`GstIvtcField` data structures and `ivtc` type API.
- **Important symbols/configuration**
  - `GstIvtcField`: `buffer`, `parity`, mapped `GstVideoFrame`, field timestamp.
  - `GST_IVTC_MAX_FIELDS` set to `10` (queue bound).
  - `GstIvtc` stores segment state, sink/src `GstVideoInfo`, timestamp state, field duration, and field queue.
  - `GST_ELEMENT_REGISTER_DECLARE(ivtc)` and type macros.
- **Dependencies**
  - `gst/base/gstbasetransform.h`, `gst/video/video.h`.
- **Integration role**
  - Defines all mutable runtime state consumed by `gstivtc.c` algorithms.
- **Risks**
  - Macro bug parallel to combdetect header: `GST_IS_IVTC_CLASS(obj)` uses `klass` token in body, likely typo.
- **Study notes**
  - Queue size (`10`) and field retirement policy are central to latency/memory behavior.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/ivtc/meson.build`

- **Purpose**
  - Build script for `ivtc` plugin shared library.
- **Important symbols/configuration**
  - Sources: `gstivtc.c`, `gstcombdetect.c`; headers listed for docs aggregation.
  - Option gate: `if get_option('ivtc').disabled() subdir_done()`.
  - Target: `library('gstivtc', ...)` with `gst_plugins_bad_args`, include `configinc`, deps `[gstbase_dep, gstvideo_dep]`, installed to `plugins_install_dir`.
  - Adds docs/source mapping: `plugin_sources += { 'ivtc': pathsep.join(doc_sources) }`.
- **Dependencies**
  - Meson options/environment, GStreamer base/video dependency objects from parent build.
- **Integration role**
  - Produces installable plugin containing both elements (`ivtc`, `combdetect`).
- **Risks**
  - Feature availability depends on Meson option `ivtc`; disabled option silently removes subdir build.
- **Study notes**
  - Registration is centralized in `gstivtc.c::plugin_init`, so both source files must stay linked into one plugin target.

