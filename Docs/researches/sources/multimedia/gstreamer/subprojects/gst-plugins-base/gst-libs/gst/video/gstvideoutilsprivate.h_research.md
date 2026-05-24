# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoutilsprivate.h

Source group: `group-024782-199d7d44030b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideotimecode.c`
- **Purpose:** Implements SMPTE-style video timecode creation, validation, math, serialization, comparison, and GType/GValue integration for `GstVideoTimeCode` and `GstVideoTimeCodeInterval`.
- **Important symbols/config:** `gst_video_time_code_is_valid()`, `gst_video_time_code_add_frames()`, `gst_video_time_code_frames_since_daily_jam()`, `gst_video_time_code_to_string()`, `gst_video_time_code_to_date_time()`, drop-frame rules, interlaced `field_count`, boxed-type registration via `G_DEFINE_BOXED_TYPE_WITH_CODE`.
- **Dependencies:** GLib (`GDateTime`, `GValue`, boxed types), GStreamer core utils (`gst_util_uint64_scale*`, debug macros), local header `gstvideotimecode.h`.
- **Integration role:** Core timecode utility used by video elements/metadata paths that need frame-accurate temporal labeling, string I/O, and date-time anchoring via `latest_daily_jam`.
- **Risks:** Many edge-case branches (drop-frame legality, `<1 fps`, `1001`-based fractional rates); behavior depends on caller providing valid configs; string parse helpers default to invalid `fps` (`0/1`) until reconfigured.
- **Study notes:** `gst_video_time_code_init_from_date_time_full()` and `gst_video_time_code_add_interval()` are the most subtle logic; compare path changes behavior when `latest_daily_jam` is missing.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideotimecode.h`
- **Purpose:** Public API/ABI definition for video timecode structs, flags, constructors, conversions, arithmetic, and interval helpers.
- **Important symbols/config:** `GstVideoTimeCodeFlags` (`DROP_FRAME`, `INTERLACED`, `DISCONT`), `GstVideoTimeCodeConfig`, `GstVideoTimeCode`, `GstVideoTimeCodeInterval`, `GST_VIDEO_TIME_CODE_INIT`, boxed type getters.
- **Dependencies:** `gst/gst.h`, `video-prelude.h`, GLib/GObject types.
- **Integration role:** Contract consumed by decoders/encoders/metadata code and introspection bindings; deprecation markers steer callers to `*_full` date-time init/new APIs.
- **Risks:** Header docs mention supported rates primarily as integer and selected `x/1001`; validity enforcement actually lives in `.c`, so misuse is easy if callers skip `gst_video_time_code_is_valid()`.
- **Study notes:** Track versioned API additions (`DISCONT` since 1.30, `_full` constructors since 1.16) for compatibility analysis.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoutils.c`
- **Purpose:** Implements boxed refcounted utility objects for codec pipeline internals: `GstVideoCodecFrame` and `GstVideoCodecState`.
- **Important symbols/config:** `gst_video_codec_frame_ref/unref`, `gst_video_codec_state_ref/unref`, `_gst_video_codec_frame_free`, `_gst_video_codec_state_free`, user-data attach/get API on frame.
- **Dependencies:** GStreamer buffer/caps/event lifetimes, GLib atomics, `gst/video/video.h`, `gstvideoutils.h`.
- **Integration role:** Shared memory/lifetime management primitives used by `GstVideoDecoder`/`GstVideoEncoder` class implementations.
- **Risks:** Refcount correctness is critical; freeing paths include optional callback execution (`user_data_destroy_notify`) and event list ownership, so double-ownership mistakes in callers can crash.
- **Study notes:** Good anchor for understanding codec-frame lifecycle and what exactly gets released when frame/state drops to zero refs.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoutils.h`
- **Purpose:** Public declarations for codec state/frame structs, flags/macros, ref/unref APIs, and frame user-data helpers.
- **Important symbols/config:** `GstVideoCodecState`, `GstVideoCodecFrame`, `GstVideoCodecFrameFlags` (`DECODE_ONLY`, `SYNC_POINT`, `FORCE_KEYFRAME`, `CORRUPTED`), convenience macros for flag manipulation, autoptr cleanup funcs.
- **Dependencies:** `video.h`, `video-hdr.h`, `video-prelude.h`, GLib/GStreamer types.
- **Integration role:** ABI surface for plugin implementers building custom encoders/decoders on top of base classes.
- **Risks:** Structs expose many fields directly; external code can violate invariants if it writes internals incorrectly.
- **Study notes:** `padding[]` and `abidata` union are ABI evolution points; avoid assuming private fields’ semantics in external modules.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoutilsprivate.c`
- **Purpose:** Internal helper implementations for video caps proxying and format conversion math between bytes/frames/time.
- **Important symbols/config:** `__gst_video_element_proxy_getcaps()`, internal `__gst_video_element_proxy_caps()`, `__gst_video_rawvideo_convert()`, `__gst_video_encoded_video_convert()`.
- **Dependencies:** Pad/caps query APIs, `GstVideoCodecState` video info fields, scaling helpers (`gst_util_uint64_scale*`).
- **Integration role:** Used by internal base-class code to propagate downstream constraints upstream and to answer position/seek conversions.
- **Risks:** Conversion quality depends on availability of metadata (`vidsize`, fps, encoded bytes/time totals); caps proxying only forwards selected video fields.
- **Study notes:** Distinguish raw vs encoded conversion paths; encoded conversion intentionally refuses when aggregate `bytes/time` are not yet known.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/gstvideoutilsprivate.h`
- **Purpose:** Internal header exposing non-public video utility helpers.
- **Important symbols/config:** `G_GNUC_INTERNAL` declarations for proxy getcaps and conversion helpers.
- **Dependencies:** `gst/video/video.h`, `gst/gst.h`.
- **Integration role:** Shared internally across `gst-libs/gst/video` implementation units without exporting to public SDK consumers.
- **Risks:** Private API drift can break internal callsites if signatures evolve without synchronized updates.
- **Study notes:** Useful map of “hidden” utilities that public headers intentionally omit.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/meson.build`
- **Purpose:** Build manifest for `gstvideo` library sources/headers, enum generation, ORC codegen fallback, GIR generation, install/export wiring.
- **Important symbols/config:** `video_sources`, `video_headers`, `video_mkenum_headers`, `gnome.mkenums_simple`, ORC `custom_target`, `library('gstvideo-@api_version@')`, `pkgconfig.generate`, `declare_dependency`.
- **Dependencies:** `allocators_dep`, `gst_base_dep`, `orc_dep`, `libm`, optional `orcc`, optional GIR pipeline.
- **Integration role:** Central composition point that ensures these files are compiled into `gstreamer-video-1.0` and exported to downstream builds.
- **Risks:** Header/source list omissions silently drop APIs from docs/introspection; ORC tool availability changes generated code path.
- **Study notes:** This file is authoritative for which symbols become part of installed SDK and GIR metadata.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/navigation.c`
- **Purpose:** Implements `GstNavigation` interface behavior plus full API for creating/parsing navigation events, queries, and element messages.
- **Important symbols/config:** `gst_navigation_send_event_simple()`, `gst_navigation_event_new_*`, `gst_navigation_event_parse_*`, `gst_navigation_query_*`, `gst_navigation_message_*`, type-dispatch by structure names/`"type"` fields.
- **Dependencies:** GStreamer event/query/message/structure APIs, enum types (`video-enumtypes.h`), interface macros from `navigation.h`.
- **Integration role:** Provides the standard user-interaction channel (mouse, key, touch, DVD-like commands) between app sinks/sources and upstream elements.
- **Risks:** Stringly-typed event/query/message fields must match exact keys; malformed custom structures degrade to INVALID types.
- **Study notes:** There is a compatibility bridge between deprecated structure-based send API and new event-based API since 1.22.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/navigation.h`
- **Purpose:** Public interface and enums for navigation events/queries/messages and command dispatch.
- **Important symbols/config:** `GstNavigationInterface`, `GstNavigationCommand`, `GstNavigationEventType`, `GstNavigationModifierType`, deprecated wrappers and modern `gst_navigation_send_event_simple()`.
- **Dependencies:** `gst/gst.h`, `video-prelude.h`, GObject interface machinery.
- **Integration role:** External contract for elements/apps supporting interactive controls (DVD menus, pointer/touch interactions, command signaling).
- **Risks:** Mixed deprecated/new APIs can cause migration confusion; command/event semantics rely on strict enum and field conventions.
- **Study notes:** Modifier-state support is newer (`Since: 1.22`) and should be checked when targeting older runtime versions.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-anc.c`
- **Purpose:** Implements ancillary/VBI/closed-caption utilities: ANC parser/encoder, caption type<->caps mapping, and metadata APIs (`Caption`, `Ancillary`, `AFD`, `Bar`).
- **Important symbols/config:** `GstVideoVBIParser`/`Encoder`, `gst_video_vbi_parser_get_ancillary()`, `gst_video_vbi_encoder_add_ancillary()`, SMPTE S291 checksum/parity handling, meta registration/get-info/add helpers.
- **Dependencies:** `video-anc.h`, `gst/base/gstbytereader.h`, `GstVideoInfo`/format helpers, buffer-meta framework.
- **Integration role:** Bridges SDI/VBI wire-format ancillary packets to in-pipeline metadata and supports writing ANC packets back into line data.
- **Risks:** Format support is intentionally narrow (`v210`, `UYVY`); SD vs HD path split at width `<1280`; checksum/parity or offset mistakes can silently reject packets.
- **Study notes:** Parser/encoder conversion routines and checksum logic are key for debugging CC/VANC interoperability.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-anc.h`
- **Purpose:** Public declarations for ancillary packet structs/enums, ANC/AFD/Bar/Caption metadata, and VBI parser/encoder APIs.
- **Important symbols/config:** `GstVideoAncillary`, `GstAncillaryMeta`, `GstVideoAFDMeta`, `GstVideoBarMeta`, `GstVideoCaptionMeta`, `GstVideoVBIParser`/`Encoder`, convenience macros for buffer meta access.
- **Dependencies:** `video-format.h`, `video-info.h`, GStreamer meta/buffer APIs.
- **Integration role:** SDK interface for plugins/apps extracting/injecting ANC and caption data and annotating buffers with broadcast metadata.
- **Risks:** Macro `gst_buffer_get_ancillary_meta` in snippet appears to have unmatched parentheses; if present in source, it would be a compile/preprocessor issue.
- **Study notes:** Distinguish 8-bit `GstVideoAncillary` payload semantics from 10-bit-with-parity representation in `GstAncillaryMeta` fields.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-blend.c`
- **Purpose:** Implements utility blending/scaling for overlay composition across RGBA/AYUV-like unpacked paths, including 8-bit and 16-bit destination support.
- **Important symbols/config:** `gst_video_blend_scale_linear_RGBA()`, `gst_video_blend()`, color matrix helpers (`rgb<->yuv`), alpha compositing macros (`OVER00/01/10/11`), ORC resample/merge helpers.
- **Dependencies:** `video-blend.h`, `video-orc.h`, `GstVideoFrame` pack/unpack funcs from format info, debug category support.
- **Integration role:** Used by overlay/subtitle style code paths that need software blending with clipping, format conversion, and alpha handling.
- **Risks:** Legacy helper status (“may be deprecated” note for scaling), heavy macro math, and premultiplied-alpha combinations increase correctness/perf risk.
- **Study notes:** Blend correctness hinges on unpack format assumptions (`8-bit source unpack`, `8/16-bit dest unpack`), and on RGB/YUV matrix selection logic.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/video/video-blend.h`
- **Purpose:** Public prototypes for blend/scale helper functions.
- **Important symbols/config:** `gst_video_blend_scale_linear_RGBA()`, `gst_video_blend()`.
- **Dependencies:** `gst/gst.h`, `gst/video/video.h`, `GST_VIDEO_API` export macros.
- **Integration role:** Thin API surface exposing software blending utilities to other GStreamer video components.
- **Risks:** API names imply RGBA-focused scaling path; callers may overuse instead of newer scaler APIs.
- **Study notes:** Pair with `.c` to understand expected frame mapping/preconditions and output ownership (`dest_buffer` allocation behavior).

