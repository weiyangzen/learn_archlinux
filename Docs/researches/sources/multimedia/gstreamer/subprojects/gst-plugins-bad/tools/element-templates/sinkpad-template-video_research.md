# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/sinkpad-template-video

Source group: `group-024698-d602ea4560a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Work item `group-024698-d602ea4560a9` research notes

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/audiodecoder`
- **Purpose:** Template fragment for generating a `GstAudioDecoder`-based plugin skeleton.
- **Important symbols/config:** `% ClassName GstAudioDecoder`, `% pads srcpad-audio sinkpad-simple`, class vfunc wiring via `audio_decoder_class->...`.
- **Dependencies:** `gstreamer-audio-1.0`, header `gst/audio/gstaudiodecoder.h`, core types `GstAdapter`, `GstBuffer`, `GstQuery`, `GstEvent`.
- **Integration role:** Supplies lifecycle/format/parse/frame/allocation hooks that generator injects into a concrete element (`GstReplace` placeholder).
- **Risks:** All callbacks are stubs (`TRUE`/`GST_FLOW_OK`), so generated code compiles but does no decoding, no error propagation, and no real caps/allocation handling.
- **Study notes:** Decoder-specific extension points here are `parse`, `handle_frame`, `set_format`, and negotiation/allocation hooks; these are the minimal places to implement real codec logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/audioencoder`
- **Purpose:** Template for `GstAudioEncoder` plugin scaffolding.
- **Important symbols/config:** `% pads srcpad-simple sinkpad-audio`; includes `getcaps`, `set_format`, `handle_frame`, `pre_push`, allocation hooks.
- **Dependencies:** `gstreamer-audio-1.0`, `gst/audio/gstaudioencoder.h`, audio info/caps/event/query types.
- **Integration role:** Provides encoder-class vfunc mapping and method bodies for generated element source.
- **Risks:** `gst_replace_getcaps` returns `NULL` by default (dangerous for negotiation); other methods return permissive defaults without encoding or timestamp policy.
- **Study notes:** Real encoder must define output caps policy (`getcaps`), configure frame accumulation/latency, and emit packets in `handle_frame`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/audiofilter`
- **Purpose:** Skeleton for `GstAudioFilter`/`GstBaseTransform`-style audio transforms.
- **Important symbols/config:** vfuncs `setup`, `transform`, `transform_ip`; dual class handles (`GstAudioFilterClass`, `GstBaseTransformClass`).
- **Dependencies:** `gstreamer-audio-1.0`, `gst/audio/gstaudiofilter.h`, `GstBuffer` and base transform API.
- **Integration role:** Lets generated element support either out-of-place (`transform`) or in-place (`transform_ip`) processing.
- **Risks:** Both transform paths return `GST_FLOW_OK` without writing output; negotiation/setup is non-functional.
- **Study notes:** Choose one transform mode clearly; ensure buffer writability and format-dependent sample math are implemented.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/audiosink`
- **Purpose:** Template for low-level `GstAudioSink` device sink.
- **Important symbols/config:** vfuncs `open/prepare/unprepare/close/write/delay/reset`.
- **Dependencies:** `gstreamer-audio-1.0`, `gst/audio/gstaudiosink.h`, `GstAudioRingBufferSpec`.
- **Integration role:** Defines hardware/device interaction points in generated sink plugin.
- **Risks:** `write` returns `0` and `delay` returns `0`; this would imply no data consumed and broken playback timing.
- **Study notes:** Implement ringbuffer/backend IO carefully; `prepare` must configure device to negotiated format and period size.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/audiosrc`
- **Purpose:** Template for low-level `GstAudioSrc` capture source.
- **Important symbols/config:** vfuncs `open/prepare/unprepare/close/read/delay/reset`.
- **Dependencies:** `gstreamer-audio-1.0`, `gst/audio/gstaudiosrc.h`, `GstAudioRingBufferSpec`, timestamps.
- **Integration role:** Generated source plugin uses this for capture backend operations and latency reporting.
- **Risks:** `read` returns `0` bytes with no timestamp logic; stream would stall or produce invalid timing.
- **Study notes:** `read` and `delay` define capture pacing and latency; robust blocking/unlock behavior is required for state changes.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/baseparse`
- **Purpose:** Template for parser elements built on `GstBaseParse`.
- **Important symbols/config:** vfuncs for `set_sink_caps`, `handle_frame`, `pre_push_frame`, `convert`, `detect`.
- **Dependencies:** `gstreamer-base-1.0`, `gst/base/gstbaseparse.h`.
- **Integration role:** Used for framed/byte-stream parsing plugins before decode stages.
- **Risks:** `get_sink_caps` returns `NULL`; frame handling/detection are empty, so parser behavior is undefined.
- **Study notes:** Key parser responsibilities are sync detection, frame boundary signaling, and byte<->time conversion.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/basesink`
- **Purpose:** Broad sink skeleton for `GstBaseSink` subclasses.
- **Important symbols/config:** Full suite: caps negotiation, pull activation, timing, allocation proposal, render/preroll paths, event/query/unlock.
- **Dependencies:** `gstreamer-base-1.0`, `gst/base/gstbasesink.h`.
- **Integration role:** Foundation for non-audio/video-specific sink implementations.
- **Risks:** `get_caps`/`fixate` return `NULL`; render methods do nothing; query/event handling always `TRUE` may hide unsupported paths.
- **Study notes:** Real sink usually chains to parent selectively and must implement scheduling semantics (`get_times`, render latency).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/basesrc`
- **Purpose:** Generic `GstBaseSrc` source template with push/pull/seek support points.
- **Important symbols/config:** vfuncs include caps negotiation, allocation, size/seekability, seek handling, create/alloc/fill split.
- **Dependencies:** `gstreamer-base-1.0`, `gst/base/gstbasesrc.h`.
- **Integration role:** Generates source-side plumbing for file/network/device style elements.
- **Risks:** `get_caps`/`fixate` return `NULL`; `get_size`/`is_seekable` return `TRUE` without values, leading to inconsistent behavior.
- **Study notes:** Pick either `create` or `alloc+fill` strategy coherently; seek and unlock logic are critical for stable pipelines.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/basetransform`
- **Purpose:** Comprehensive `GstBaseTransform` template for negotiated transforms.
- **Important symbols/config:** Caps conversion (`transform_caps`, `fixate_caps`, `transform_size`), allocation/meta hooks, event/query paths, transform and transform_ip.
- **Dependencies:** `gstreamer-base-1.0`, `gst/base/gstbasetransform.h`.
- **Integration role:** Central reusable pattern for codecs/filters that change payload or metadata.
- **Risks:** Mixed defaults: some methods chain to parent, others stub `TRUE`/`OK`/`NULL`; inconsistent behavior if not completed.
- **Study notes:** `transform_caps` currently copies input caps with comments; real impl must express actual format mapping or passthrough policy.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/element`
- **Purpose:** Generic `GstElement` class-level template (pad request/release, state change, clock/index, event/query).
- **Important symbols/config:** `change_state` pre/post switch blocks around parent call; hooks for dynamic pads and custom query handling.
- **Dependencies:** `gstreamer-1.0`, `gst/gst.h`.
- **Integration role:** Base non-specialized element skeleton when not using higher-level base classes.
- **Risks:** Several methods return `NULL`/`TRUE` placeholders; dynamic pad ops unimplemented; index API is legacy and often unused.
- **Study notes:** `change_state` scaffold indicates where to allocate/release runtime resources by transition phase.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/gobject`
- **Purpose:** GObject lifecycle/property template fragment for plugin instances.
- **Important symbols/config:** `set_property`, `get_property`, `dispose`, `finalize`; warns on unknown property IDs.
- **Dependencies:** GObject runtime via GStreamer object model.
- **Integration role:** Injected into generated element to define object properties and cleanup paths.
- **Risks:** No real properties enumerated; missing property install leads to dead setter/getter code.
- **Study notes:** `dispose` for releasing references/cycles, `finalize` for final memory cleanup; both must chain to parent (already scaffolded).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/sinkpad`
- **Purpose:** Legacy-style explicit sink pad creation + function callbacks.
- **Important symbols/config:** Instance member `GstPad *sinkpad`; static template caps `application/unknown`; full callback set (`chain`, `event`, `query`, activation, bufferalloc, internal links).
- **Dependencies:** Core `GstPad` APIs; uses older callback setters like `gst_pad_set_getcaps_function`.
- **Integration role:** For custom elements managing pads manually instead of relying on base classes.
- **Risks:** Uses deprecated/old pad APIs in modern GStreamer; `bufferalloc` and caps setters are simplistic and may violate negotiation expectations.
- **Study notes:** Shows canonical parent ref/unref around pad callbacks; good for understanding direct pad-level control flow.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/sinkpad-audio`
- **Purpose:** Minimal sink pad template for raw audio caps.
- **Important symbols/config:** Caps string `audio/x-raw, format=S16LE, rate=[1,max], channels=[1,max], layout=interleaved`.
- **Dependencies:** GStreamer caps system; no method overrides.
- **Integration role:** Declarative pad capability fragment used by other element templates.
- **Risks:** Hardcoded single sample format (`S16LE`) may be too narrow unless expanded.
- **Study notes:** Useful baseline for fixed-format prototypes; production plugins typically advertise broader format sets.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/sinkpad-simple`
- **Purpose:** Minimal sink pad template with generic caps.
- **Important symbols/config:** `GST_STATIC_CAPS ("application/unknown")`.
- **Dependencies:** Core GStreamer pad template API.
- **Integration role:** Default placeholder when no concrete media type is known yet.
- **Risks:** Generic caps hinder autoplugging/negotiation until replaced.
- **Study notes:** Intended as scaffold-only; should be specialized early in plugin development.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/sinkpad-template`
- **Purpose:** Variant of simple sink pad template using `element_class` symbol.
- **Important symbols/config:** Same unknown caps; base-init uses `gst_element_class_add_static_pad_template (element_class, ...)`.
- **Dependencies:** Core element class template registration.
- **Integration role:** Alternate include target depending on surrounding generated class code conventions.
- **Risks:** Same negotiation ambiguity as `sinkpad-simple`.
- **Study notes:** Difference from `sinkpad-simple` is mostly integration variable naming (`klass` vs `element_class` context).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/sinkpad-template-video`
- **Purpose:** Video sink pad template fragment with explicit format macro.
- **Important symbols/config:** `VIDEO_SINK_CAPS` via `GST_VIDEO_CAPS_MAKE("{ I420, Y444, Y42B, UYVY, RGBA }")`.
- **Dependencies:** GStreamer video caps/macros.
- **Integration role:** Reusable video pad declaration for encoder/filter/sink templates.
- **Risks:** Format list is fixed and marked FIXME; missing formats can block linking.
- **Study notes:** Uses dynamic `gst_pad_template_new` + `gst_caps_from_string` instead of static template macro.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/srcpad`
- **Purpose:** Legacy explicit source pad creation and callback wiring.
- **Important symbols/config:** Instance member `GstPad *srcpad`; callbacks include `getrange` for pull mode plus activation/event/query/link.
- **Dependencies:** Core pad APIs, default handlers (`gst_pad_event_default`, `gst_pad_query_default`).
- **Integration role:** Manual src-pad behavior scaffold for custom source elements.
- **Risks:** Older callback APIs; `getrange` is stubbed and returns `GST_FLOW_OK` without data, unsafe for pull-mode.
- **Study notes:** Mirrors `sinkpad` structure and demonstrates push/pull activation branching.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/srcpad-audio`
- **Purpose:** Minimal raw-audio src pad declaration.
- **Important symbols/config:** Same constrained raw audio caps as `sinkpad-audio`.
- **Dependencies:** Caps template registration only.
- **Integration role:** Paired with decoder/source/filter templates needing audio src capability.
- **Risks:** Limited format advertisement may force converters upstream/downstream.
- **Study notes:** Keeps template small by omitting per-pad callbacks.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/srcpad-simple`
- **Purpose:** Generic source pad template.
- **Important symbols/config:** `application/unknown` caps on always-available `src`.
- **Dependencies:** Core pad template macros.
- **Integration role:** Placeholder for generic/non-finalized element types.
- **Risks:** Poor discovery/negotiation until specialized.
- **Study notes:** Equivalent role to `sinkpad-simple` on source side.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/srcpad-template`
- **Purpose:** Alternate simple src pad template variant.
- **Important symbols/config:** Same unknown caps; registration uses `element_class`.
- **Dependencies:** Core element class API.
- **Integration role:** Generator compatibility variant.
- **Risks:** Same as other unknown-caps templates.
- **Study notes:** Mostly a syntactic integration variant, not behavioral.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/srcpad-template-video`
- **Purpose:** Video src pad template with predefined format list.
- **Important symbols/config:** `VIDEO_SRC_CAPS` macro with `{ I420, Y444, Y42B, UYVY, RGBA }`; duplicate `% instance-init` marker appears.
- **Dependencies:** GStreamer video caps support.
- **Integration role:** Reusable src caps definition for video-producing elements.
- **Risks:** Duplicate `% instance-init` token may be benign or generator-noise; fixed format list may be incomplete.
- **Study notes:** Same pattern as video sink template; ensure parser for template DSL tolerates duplicate section markers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/videodecoder`
- **Purpose:** Template for `GstVideoDecoder` subclass plugins.
- **Important symbols/config:** Hooks for parse, set_format, reset, finish, handle_frame, negotiation/allocation/events.
- **Dependencies:** `gstreamer-video-1.0`, `gst/video/video.h`, `gst/video/gstvideodecoder.h`.
- **Integration role:** Decoder-specific scaffold that bridges bitstream input to raw video output.
- **Risks:** All methods are placeholders; no frame output/state management; always-success event hooks can mask errors.
- **Study notes:** Critical implementation points are `parse` + `handle_frame` + output state negotiation (`set_format`/`negotiate`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/videoencoder`
- **Purpose:** Template for `GstVideoEncoder` subclass plugins.
- **Important symbols/config:** `set_format`, `handle_frame`, `pre_push`, `getcaps`, reset/finish, allocation/event hooks.
- **Dependencies:** `gstreamer-video-1.0`, `gstvideoencoder` API.
- **Integration role:** Encodes raw video sink-pad input to coded output on src pad.
- **Risks:** `getcaps` returns `NULL`; no encoded frame production or header/state handling.
- **Study notes:** Encoder output caps and frame ownership/lifetime (codec frame APIs) are primary complexity areas.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/videofilter`
- **Purpose:** Template for `GstVideoFilter` transforms.
- **Important symbols/config:** Base-transform start/stop plus video-specific `set_info`, `transform_frame`, `transform_frame_ip`.
- **Dependencies:** `gstreamer-video-1.0`, `gstvideofilter` and `GstVideoFrame`.
- **Integration role:** Frame-wise video processing scaffold with negotiated input/output video infos.
- **Risks:** Transform stubs return success without modifying/outputting meaningful frame data.
- **Study notes:** `set_info` is where stride/format/resolution-dependent setup should occur before per-frame path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tools/element-templates/videosink`
- **Purpose:** Minimal `GstVideoSink` sink template.
- **Important symbols/config:** Single required vfunc `show_frame`.
- **Dependencies:** `gstreamer-video-1.0`, `gstvideosink` API.
- **Integration role:** Lightweight rendering sink scaffold (compared with broader `basesink` template).
- **Risks:** `show_frame` stub returns `GST_FLOW_OK` without displaying or queueing frames.
- **Study notes:** For real sink backends, this hook is the core rendering path; timing/sync often inherited from base class unless customized.

