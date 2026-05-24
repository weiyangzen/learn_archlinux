# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2vidorient.c

Source group: `group-025049-1c673c833e95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstv4l2sink.c`
- **Purpose:** Implements `v4l2sink` (`GstVideoSink`) for rendering frames to V4L2 output/overlay devices.
- **Key symbols/config:** `DEFAULT_PROP_DEVICE="/dev/video1"`, overlay/crop properties (`overlay-*`, `crop-*`), `gst_v4l2sink_sync_overlay_fields()`, `gst_v4l2sink_sync_crop_fields()`, state transitions (`NULL->READY` open, `READY->NULL` stop+close), `show_frame()` buffer-pool push path.
- **Dependencies:** `GstV4l2Object`, `GstV4l2BufferPool`, tuner/color-balance/video-orientation helper macros, V4L2 ioctls (`VIDIOC_G/S_FMT`, `VIDIOC_G/S_CROP`).
- **Integration role:** Terminal sink path in V4L2 plugin family; shares common property plumbing with other V4L2 elements.
- **Risks:** Overlay/crop updates depend on device-open timing; ioctl failures are warnings and may silently keep previous geometry; pool activation failure is fatal.
- **Study notes:** Track caps->format->pool activation sequence and how `enable-last-sample` modifies allocation min buffers.

## `gstv4l2sink.h`
- **Purpose:** Defines `GstV4l2Sink`/class layout.
- **Key symbols/config:** `v4l2object`, cached `video_width/height`, `overlay`/`crop` `v4l2_rect`, `overlay_fields_set`/`crop_fields_set` bitmasks.
- **Dependencies:** `gstvideosink`, `gstv4l2object`, `gstv4l2bufferpool`.
- **Integration role:** Shared state contract for sink implementation and interface macros.
- **Risks:** Bitmask-driven deferred application means property state can differ from driver state until sync.
- **Study notes:** Overlay/crop storage is sink-local (not in `GstV4l2Object`), important for property semantics.

## `gstv4l2src.c`
- **Purpose:** Implements `v4l2src` (`GstPushSrc`) capture element with negotiation, crop controls, URI handler, and timestamp/offset handling.
- **Key symbols/config:** `DEFAULT_PROP_DEVICE="/dev/video0"`, crop properties (`crop-top/left/bottom/right`, `crop-bounds`), `prepare-format` signal, preferred caps logic (`PreferredCapsInfo`), `pending_set_fmt`, `renegotiation_adjust`, resolution-change path (`GST_V4L2_FLOW_RESOLUTION_CHANGE`).
- **Dependencies:** `GstV4l2Object`, `GstV4l2BufferPool`, tuner/color-balance/orientation interfaces, V4L2 input/DV timing ioctls.
- **Integration role:** Primary live capture source; drives upstream negotiation and downstream live timing/latency reporting.
- **Risks:** Complex renegotiation path can fail on buggy drivers; timestamp sanity fallback toggles to synthetic timing; source-change/crop interactions may alter probed caps.
- **Study notes:** Read `negotiate()`, `fixate()`, `decide_allocation()`, and `create()` together; they form the critical runtime state machine.

## `gstv4l2src.h`
- **Purpose:** Defines `GstV4l2Src` state.
- **Key symbols/config:** `offset`, `next_offset_same`, `renegotiation_adjust`, crop config/bounds/rect, `pending_set_fmt`, timestamp sanity fields, `no_signal`.
- **Dependencies:** `gstv4l2object`, `gstv4l2bufferpool`.
- **Integration role:** Holds cross-call state for capture loop, negotiation, and QoS signaling.
- **Risks:** Many mutable fields are coordination points between negotiation/allocation/create paths.
- **Study notes:** `offset` and `renegotiation_adjust` are central to frame continuity across streamoff/streamon.

## `gstv4l2transform.c`
- **Purpose:** Abstract V4L2 mem2mem converter (`GstBaseTransform`) handling format conversion/scaling via output+capture queues.
- **Key symbols/config:** `disable-passthrough`, open/close shared fd objects, custom `query`, `transform_caps`, heavy `fixate_caps` DAR/PAR logic, `prepare_output_buffer()` queue/dequeue processing.
- **Dependencies:** `GstBaseTransform`, `GstV4l2Object`, `GstV4l2BufferPool`, caps features (`SYSTEM_MEMORY`, `DMABUF`, interlaced).
- **Integration role:** Base for runtime-registered transform elements (`gst_v4l2_transform_register`).
- **Risks:** Fixation logic is dense and overflow-sensitive; allocation/pool activation errors degrade to runtime failures; passthrough toggling affects event/flush behavior.
- **Study notes:** Focus on `caps_remove_format_info()` + `fixate_caps()` + `prepare_output_buffer()` for negotiation and data path behavior.

## `gstv4l2transform.h`
- **Purpose:** Declares abstract transform object/class and registration helpers.
- **Key symbols/config:** dual objects (`v4l2output`/`v4l2capture`), `probed_*caps`, `incaps/outcaps`, `disable_passthrough`, `gst_v4l2_is_transform()`, `gst_v4l2_transform_register()`.
- **Dependencies:** GStreamer base transform + V4L2 core helpers.
- **Integration role:** Interface boundary for dynamically created converter subclasses.
- **Risks:** Header macro typo risk: `GST_IS_V4L2_TRANSFORM_CLASS` uses `klass` token mismatch.
- **Study notes:** Dynamic subclass registration strategy mirrors decoder/encoder registration patterns.

## `gstv4l2tuner.c`
- **Purpose:** Implements V4L2-backed `GstTuner` operations (channels, norms, frequency, signal strength).
- **Key symbols/config:** `GstV4l2TunerChannel`, `GstV4l2TunerNorm`, `gst_v4l2_tuner_set/get_*` wrappers, notify helpers.
- **Dependencies:** `GstV4l2Object` channel/norm lists and low-level V4L2 tuner calls.
- **Integration role:** Shared utility used by source/sink elements exposing tuner interface.
- **Risks:** Strong reliance on pre-populated channel/norm lists; operations fail if current channel mismatch or missing flags.
- **Study notes:** Validate open-device preconditions and containment checks before control calls.

## `gstv4l2tuner.h`
- **Purpose:** Public tuner types/APIs and macro to inject tuner interface methods into element classes.
- **Key symbols/config:** `GST_IMPLEMENT_V4L2_TUNER_METHODS` macro wiring virtuals to `this->v4l2object`.
- **Dependencies:** legacy `tuner.h`, `gstv4l2object`.
- **Integration role:** Boilerplate reduction for tuner-capable V4L2 elements.
- **Risks:** Macro-heavy integration can obscure call graph and compile-time errors.
- **Study notes:** Useful map for where element-level tuner callbacks originate.

## `gstv4l2videodec.c`
- **Purpose:** Abstract hardware video decoder (`GstVideoDecoder`) on V4L2 mem2mem.
- **Key symbols/config:** dual queue objects, source-change event handling, capture thread (`gst_v4l2_video_dec_loop`), drain/flush with `VIDIOC_DECODER_CMD`, dynamic resolution support (`V4L2_FMT_FLAG_DYN_RESOLUTION`), codec-based subclass registration.
- **Dependencies:** `GstV4l2Object/BufferPool`, codec helper modules (H264/H265/VP8/VP9/AV1/MPEG2/MPEG4), DRM caps conversion.
- **Integration role:** Base engine for per-codec decoder elements auto-registered from probed caps.
- **Risks:** High concurrency complexity (stream locks + pad tasks + unlock/stop paths); driver bugs explicitly worked around (early EOS, bad frame numbering, bogus timestamps).
- **Study notes:** Understand lifecycle by following `open/start/set_format/handle_frame/loop/finish/flush/stop`.

## `gstv4l2videodec.h`
- **Purpose:** Declares decoder base object/class and registration predicates.
- **Key symbols/config:** `input_state`, `active`, `output_flow`, `wait_for_source_change`, `draining`, `supports_source_change`.
- **Dependencies:** GStreamer video decoder + V4L2 abstractions.
- **Integration role:** Shared state contract for all V4L2 decoder subclasses.
- **Risks:** `active` and `output_flow` synchronization correctness is critical.
- **Study notes:** Flags map directly to control paths in `handle_frame()` and output-loop exit logic.

## `gstv4l2videoenc.c`
- **Purpose:** Abstract hardware video encoder (`GstVideoEncoder`) on V4L2 mem2mem.
- **Key symbols/config:** runtime properties `bitrate`, `gop-size` (mutable in PLAYING), profile/level negotiation and control-setting, capture task loop, flush/finish with `VIDIOC_ENCODER_CMD`, subclass registration with codec caps filtering.
- **Dependencies:** `GstV4l2Object/BufferPool`, `GstV4l2Codec` helpers for profile/level mapping/probing.
- **Integration role:** Base implementation for codec-specific encoders (e.g., VP8/VP9/H264 etc. depending on registration).
- **Risks:** Negotiation may fail when downstream profile/level constraints mismatch hardware; thread/task and pool activation ordering is sensitive.
- **Study notes:** Key control plane: `negotiate_profile_and_level()` + `set_format()` + `decide_allocation()`.

## `gstv4l2videoenc.h`
- **Purpose:** Declares encoder base state/class and registration API.
- **Key symbols/config:** `v4l2_profile`, `bitrate`, `gop_size`, `codec_name`, `codec` pointer on class.
- **Dependencies:** `gstvideoencoder`, V4L2 core, codec helper interface.
- **Integration role:** Contract for codec-specific encoders and generic registration logic.
- **Risks:** Class `codec` metadata must be correctly set by subclasses/registrars for profile-level handling.
- **Study notes:** Registration API includes both discovered `src_caps` and codec template caps, enabling capability narrowing.

## `gstv4l2vidorient.c`
- **Purpose:** V4L2-backed `GstVideoOrientation` helpers.
- **Key symbols/config:** get/set wrappers for `V4L2_CID_HFLIP`, `V4L2_CID_VFLIP`, and reset controls used as h/v center.
- **Dependencies:** `GstV4l2Object` attribute getter/setter.
- **Integration role:** Utility module invoked by interface macro-generated methods in elements.
- **Risks:** Uses PAN/TILT reset controls for center semantics (historical naming), may be unsupported on many drivers.
- **Study notes:** Very thin wrapper layer; behavior mainly depends on control availability in driver.

## `gstv4l2vidorient.h`
- **Purpose:** Declares orientation API and macro to bind element interface vfuncs.
- **Key symbols/config:** `GST_IMPLEMENT_V4L2_VIDORIENT_METHODS`.
- **Dependencies:** `gst/videoorientation.h`, `gstv4l2object`.
- **Integration role:** Standardized bridge from element instance to V4L2 controls.
- **Risks:** Macro expansion complexity; limited runtime validation beyond underlying control calls.
- **Study notes:** Mirrors tuner macro style; good reference for interface plumbing pattern.

## `gstv4l2vp8codec.c`
- **Purpose:** VP8 profile mapping helper implementing `GstV4l2Codec` adapter.
- **Key symbols/config:** profile string `<->` integer mappings `0..3`, `profile_cid=V4L2_CID_MPEG_VIDEO_VPX_PROFILE`, singleton via `g_once_init`.
- **Dependencies:** V4L2 controls header, codec abstraction struct.
- **Integration role:** Shared by VP8 encoder/decoder registration to negotiate profile fields.
- **Risks:** Unsupported profile strings/values only warn; no level mapping here.
- **Study notes:** Minimal codec descriptor pattern reused by VP9 and others.

## `gstv4l2vp8codec.h`
- **Purpose:** Exposes `gst_v4l2_vp8_get_codec()`.
- **Key symbols/config:** returns `const GstV4l2Codec *`.
- **Dependencies:** `gstv4l2codec.h`.
- **Integration role:** Compile-time link between generic encoder/decoder and VP8-specific mapping.
- **Risks:** None beyond caller misuse.
- **Study notes:** Small but central for profile negotiation support.

## `gstv4l2vp8enc.c`
- **Purpose:** Concrete VP8 encoder type deriving from `GstV4l2VideoEnc`.
- **Key symbols/config:** src template caps `video/x-vp8, profile={0,1,2,3}`, class metadata, sets `baseclass->codec_name="VP8"`, registration via generic video-enc registrar with VP8 codec helper.
- **Dependencies:** generic v4l2 encoder base + VP8 codec mapping module.
- **Integration role:** Thin specialization; most behavior inherited from `gstv4l2videoenc.c`.
- **Risks:** Property handlers are TODO stubs (no extra VP8-specific controls).
- **Study notes:** Useful as a template for adding codec-specific properties later.

## `gstv4l2vp8enc.h`
- **Purpose:** Declares VP8 encoder type and register/check helpers.
- **Key symbols/config:** simple subclass struct with no additional fields.
- **Dependencies:** `gstv4l2videoenc.h`.
- **Integration role:** Type exposure for plugin factory/registration.
- **Risks:** None major; inherits all runtime complexity from base encoder.
- **Study notes:** Minimal wrapper confirms codec specialization lives mostly in registration metadata.

## `gstv4l2vp9codec.c`
- **Purpose:** VP9 profile mapping helper (`GstV4l2Codec`) parallel to VP8.
- **Key symbols/config:** profile mapping `0..3`, `profile_cid=V4L2_CID_MPEG_VIDEO_VPX_PROFILE`.
- **Dependencies:** V4L2 controls + codec abstraction.
- **Integration role:** Supplies profile translation used by VP9 encoder/decoder paths.
- **Risks:** Same as VP8 mapping (warn-only on unsupported values).
- **Study notes:** Intentional duplication with VP8 codec helper; candidates for shared utility if refactoring.

## `gstv4l2vp9codec.h`
- **Purpose:** Exposes `gst_v4l2_vp9_get_codec()`.
- **Key symbols/config:** single API declaration.
- **Dependencies:** `gstv4l2codec.h`.
- **Integration role:** Hook for generic V4L2 codec negotiation pipeline.
- **Risks:** None significant.
- **Study notes:** Small API surface.

## `gstv4l2vp9enc.c`
- **Purpose:** Concrete VP9 encoder subclass of generic V4L2 video encoder.
- **Key symbols/config:** src caps `video/x-vp9, profile={0,1,2,3}`, class metadata, `codec_name="VP9"`, registration through generic encoder registrar + VP9 codec helper.
- **Dependencies:** `gstv4l2videoenc` base and VP9 codec mapping.
- **Integration role:** Codec-specific factory/type while reusing shared mem2mem encode engine.
- **Risks:** VP9-specific property handlers are TODO stubs.
- **Study notes:** Parallels VP8 encoder almost exactly; compare both when adding codec-specific tuning.

## `gstv4l2vp9enc.h`
- **Purpose:** Declares VP9 encoder type and register/check helpers.
- **Key symbols/config:** subclass with no additional fields.
- **Dependencies:** generic V4L2 encoder header.
- **Integration role:** Public type for plugin registration and element discovery.
- **Risks:** No unique risks beyond inherited base behavior.
- **Study notes:** Another thin specialization shell over the shared encoder core.

