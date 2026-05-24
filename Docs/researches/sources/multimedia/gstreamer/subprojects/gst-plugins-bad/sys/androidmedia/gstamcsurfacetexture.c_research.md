# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gstamcsurfacetexture.c

Source group: `group-024527-98f9e3b9116c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstamcaudiodec.c`
- **Purpose**: Implements `GstAudioDecoder` backed by Android `MediaCodec` for hardware audio decode.
- **Key symbols/config**: `caps_to_mime()`, `gst_amc_audio_dec_set_format()`, `gst_amc_audio_dec_loop()`, `gst_amc_audio_dec_drain()`, `spf` frame aggregation via `GstAdapter`, channel reordering (`positions`, `reorder_map`), `GST_AUDIO_DECODER_ERROR_FROM_ERROR`.
- **Dependencies**: GStreamer audio base classes, `gstamc` codec/format wrappers, `gstamc-constants.h`, optional ORC memcpy.
- **Integration role**: Per-codec subclass gets caps/templates in `base_init`; runtime configures codec from caps and runs a src-pad task that dequeues decoded output.
- **Risks**: heavy lock choreography (stream lock + drain cond) is deadlock-prone; many fatal paths force EOS; output hardcoded to `S16`; `codec_data` lifetime relies on manual heap copies (noted FIXME); timed dequeue loops can spin under bad codec behavior.
- **Study notes**: Compare with video decoder/encoder for shared drain/state patterns; focus on `input_caps_changed` and `spf` behavior for framing-sensitive codecs.

## `gstamcaudiodec.h`
- **Purpose**: Declares `GstAmcAudioDec`/class layout and decoder private state.
- **Key symbols/config**: `codec`, `input_caps`, `codec_datas`, `output_adapter`, `info`, channel reorder fields, drain synchronization (`drain_lock`, `drain_cond`), `downstream_flow_ret`.
- **Dependencies**: `GstAudioDecoder`, `gstamc.h`.
- **Integration role**: Shared state contract used by `gstamcaudiodec.c`.
- **Risks**: macro bug: `GST_IS_AMC_AUDIO_DEC_CLASS(obj)` uses `klass` instead of `obj` (compile/use-site hazard).
- **Study notes**: This header defines most lifecycle invariants (started/flushing/drained) used in all control paths.

## `gstamcsurfacetexture.c`
- **Purpose**: Abstract `GObject` dispatch wrapper for SurfaceTexture operations.
- **Key symbols/config**: virtual forwarders: `update_tex_image`, `attach/detach_to_gl_context`, `get_transform_matrix`, `get_timestamp`, `release`, frame callback setter.
- **Dependencies**: `gstamcsurfacetexture.h` class vfunc table.
- **Integration role**: Decouples decoder GL path from JNI/NDK implementation details.
- **Risks**: no NULL-vfunc guards; subclasses must fully implement methods.
- **Study notes**: Keep in mind this file is pure dispatch; real behavior lives in subclass backends.

## `gstamcsurfacetexture.h`
- **Purpose**: Declares derivable `GstAmcSurfaceTexture` API and vfunc contract.
- **Key symbols/config**: `G_DECLARE_DERIVABLE_TYPE`, callback typedef `GstAmcSurfaceTextureOnFrameAvailableCallback`, vfunc signatures.
- **Dependencies**: GLib object system.
- **Integration role**: Interface boundary used by video decoder GL output flow.
- **Risks**: API consumers assume synchronous success/failure via `GError`; callback thread model is implicit.
- **Study notes**: Useful anchor when mapping JNI class methods to C vfuncs.

## `gstamcvideodec.c`
- **Purpose**: Implements `GstVideoDecoder` using Android `MediaCodec`, with both CPU-copy and GL `SurfaceTexture` output modes.
- **Key symbols/config**: `caps_to_mime()`, `_find_nearest_frame()`, `gst_amc_video_dec_set_src_caps()`, `gst_amc_video_dec_loop()`, `gst_amc_video_dec_decide_allocation()`, `AMC_CODEC_CONFIG_*`, `gl_sync` queue machinery and `GstGLSyncMeta` hooks.
- **Dependencies**: GStreamer video + GL (`gst/gl`, `GstGLMemory`, context negotiation), `gstamc` codec/format/color helpers, `gstamcsurfacetexture`.
- **Integration role**: Central Android hardware video decode element; negotiates downstream GLMemory and routes decoded frames either through SurfaceTexture/OES or software buffer conversion.
- **Risks**: complex cross-thread GL sync heuristics (`gl_ready_frame_count` workaround, 30ms wait timeout) can drop/reorder frames; many early-EOS fatal exits; format-change reinit path is intricate; callback-after-close is explicitly acknowledged.
- **Study notes**: Track three counters (`pushed/ready/released`) and queue order assumptions; understand affine transform inversion + y-flip meta application.

## `gstamcvideodec.h`
- **Purpose**: Declares video decoder object/class state, including GL and codec configuration.
- **Key symbols/config**: `GstAmcCodecConfig` enum, `color_format_info`, `surface`, GL context/display pointers, `oes_mem`, GL sync counters/queue.
- **Dependencies**: `GstVideoDecoder`, `gst/gl`, `gstamc.h`, `gstamcsurfacetexture.h`.
- **Integration role**: State carrier for decoder core and GL synchronization subsystem.
- **Risks**: macro bug mirrors audio header: `GST_IS_AMC_VIDEO_DEC_CLASS(obj)` uses `klass` token.
- **Study notes**: Field grouping maps directly to CPU path vs GL path responsibilities.

## `gstamcvideoenc.c`
- **Purpose**: Implements `GstVideoEncoder` over Android `MediaCodec`.
- **Key symbols/config**: `create_amc_format()`, `caps_from_amc_format()`, runtime properties (`bitrate`, `i-frame-interval`, `i-frame-interval-float`), `_find_nearest_frame()`, `gst_amc_video_enc_loop()`, drain/flush/state transitions.
- **Dependencies**: GStreamer video encoder base, `gstamc` codec/format/color/profile-level mapping utilities, optional ORC memcpy.
- **Integration role**: Hardware video encoding element with caps negotiation and codec config/header handling (`BUFFER_FLAG_CODEC_CONFIG`).
- **Risks**: potential null dereference in `buffer_fill_error` path (`buf->size` after `buf` is freed/NULL); profile/level settings partly disabled (`FIXME` comments); output-format-changed handling assumes unusual encoder behavior; lock/state transitions are delicate.
- **Study notes**: Distinguish bytestream-vs-extradata header paths (`codec_data_in_bytestream`), and dynamic bitrate mutability behavior by Android version support.

## `gstamcvideoenc.h`
- **Purpose**: Declares encoder state and class definition.
- **Key symbols/config**: `codec_lock` for codec lifecycle, `amc_format`, bitrate/i-frame properties, color format info, drain state.
- **Dependencies**: `GstVideoEncoder`, `gstamc.h`.
- **Integration role**: Internal state contract for encoder implementation.
- **Risks**: same macro typo pattern: `GST_IS_AMC_VIDEO_ENC_CLASS(obj)` uses `klass`.
- **Study notes**: `codec_lock` is specific to encoder (decoder lacks equivalent lifecycle lock).

## `gstjniutils.c`
- **Purpose**: JNI utility layer for class/method/field lookup, object/string conversion, Java call wrappers, VM initialization, thread attach/detach, and rich exception-to-`GError` conversion.
- **Key symbols/config**: `gst_amc_jni_initialize()`, `gst_amc_jni_get_env()`, `gst_amc_jni_set_error()`, `get_application_java_vm()`, `check_nativehelper()`, `get_class_loader`, macro-generated call/get wrappers.
- **Dependencies**: JNI, GLib/GModule, pthread TLS keys, GStreamer logging/error domains.
- **Integration role**: Foundational bridge used by all AndroidMedia JNI-backed components.
- **Risks**: `gst_amc_jni_initialize()` uses non-static `GOnce once` (reinitialized each call, likely unintended); fallback VM creation uses debug JVM options and fragile platform assumptions; some cleanup calls may hit `g_return_if_fail` if locals are NULL.
- **Study notes**: Exception reporting is strong (summary + stack trace); thread-local `JNIEnv*` lifetime is managed via `pthread_key` destructor.

## `gstjniutils.h`
- **Purpose**: Public JNI helper API declarations and conversion macros.
- **Key symbols/config**: pointer-width conversion macros `JLONG_TO_GPOINTER`/`GPOINTER_TO_JLONG`, typed call/get method declarations via macros.
- **Dependencies**: JNI, GLib, GStreamer core.
- **Integration role**: Shared header consumed by JNI-facing C modules in this plugin.
- **Risks**: wide macro surface can hide misuse at compile-time; relies on consistent JNI signatures from callers.
- **Study notes**: Pairs with `.c` macro-generated definitions; useful for quickly locating all supported JNI primitive/object operations.

## `gstsensors.h`
- **Purpose**: Sensor caps/type definitions for Android hardware sensor source elements.
- **Key symbols/config**: `GST_SENSOR_FORMATS_ALL`, `GST_SENSOR_CAPS_MAKE(format)`, per-sensor value structs (accelerometer, gyro, rotation vectors, etc.).
- **Dependencies**: GLib types/macros.
- **Integration role**: Shared schema/ABI contract for sensor data representation and caps typing.
- **Risks**: naming inconsistency (`struct GstAHSProximity` typedef’d to `GstAHSProximityValues`); include guard name `_GST_AHSCAPS_H__` doesn’t match filename intent; static string list must stay in sync with producer logic.
- **Study notes**: Mostly data-shape definitions; check downstream parsing expectations for field names and units.

## `meson.build`
- **Purpose**: Build definition for the `androidmedia` plugin, including source lists, feature gating, dependencies, and Java helper installation.
- **Key symbols/config**: `androidmedia_sources`, optional `ndk_sources`, `androidmedia_headers`, `androidmedia_java_sources`, option `androidmedia`, `HAVE_JNI_H`, optional `HAVE_NDKMEDIA`.
- **Dependencies**: requires `gstgl_dep` and Android host; links `gstpbutils`, `gstaudio`, `gstvideo`, `gstphotography`, `gmodule`, `orc`, and optionally `libandroid`.
- **Integration role**: Controls whether plugin is built at all and whether NDK-backed codec path is compiled in.
- **Risks**: plugin hard-disabled outside Android or without JNI headers; NDK support depends on header probe and dynamic loading assumptions; build-time gating can silently skip expected components.
- **Study notes**: Good entry point for understanding feature matrix (JNI-only vs JNI+NDK) and installed Java companion files path.

