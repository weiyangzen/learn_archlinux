# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevch265decodebin.h

Source group: `group-024280-1f6f74e4a558`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/README.md`
- Purpose: Build/run instructions for enabling the GStreamer `lcevcdecoder` plugin against V-Nova’s external `LCEVCdec` SDK.
- Important config: Requires building `LCEVCdec` first, then passing `-Dgst-plugins-bad:lcevcdecoder=enabled` and a `pkg-config` path to Meson.
- Dependencies: External `LCEVCdec` install, GStreamer build tooling (`meson`, `ninja`, `cmake`), and a base decoder in pipeline (`openh264dec` example).
- Integration role: Operator-facing onboarding doc for manual SDK + plugin wiring.
- Risks/study notes: Contains minor typo (`GStreaner`); assumes local SDK install path is exported correctly; pipeline examples imply enhancement is carried as metadata from demux/parse/decode path.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevcdec.c`
- Purpose: Core `GstVideoDecoder` element (`lcevcdec`) that enhances decoded base frames using attached `GstLcevcMeta` and LCEVC SDK decode APIs.
- Important symbols/config:
  - GObject properties: `verbose`, `max-width`, `max-height`, `max-latency`.
  - Caps use `GST_LCEVC_DEC_UTILS_SUPPORTED_FORMATS`.
  - Lifecycle hooks: `start`, `stop`, `set_format`, `handle_frame`, `decide_allocation`.
  - Internal state: `decoder_handle`, input/output codec states, crop capability, allocation dimensions.
- Dependencies: GStreamer video decoder base class, `gst/codecparsers/gstlcevcmeta.h`, and external `LCEVC/lcevc_dec.h`; utility helpers from `gstlcevcdecutils`.
- Integration role: Sits after base decoder output; consumes base pixels + LCEVC enhancement metadata; updates output caps for resolution/PAR/crop and finishes frames downstream.
- Risks/study notes:
  - Likely bug: crop path calls `ensure_output_resolution(..., out_alloc_width, out_alloc_width)` (height argument appears wrong).
  - `send_enhancement_data()` unmaps `enhancement_data` unconditionally; if map fails, unmap call may be invalid.
  - `send_base_picture()` may leak `picture_handle` on send failure path (no explicit free).
  - Decoder config calls (`LCEVC_ConfigureDecoder*`) are mostly unchecked for failure.
  - Crop handling hard-fails when downstream lacks crop meta support (explicit FIXME says copy-based fallback missing).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevcdec.h`
- Purpose: Public type/state declaration for `GstLcevcDec`.
- Important symbols/config: Declares instance fields for tunables (`verbose`, max bounds/latency), decoder handle, input/output states, crop negotiation flag, and output allocation dimensions.
- Dependencies: `gstvideodecoder.h`, `video-info.h`, and `LCEVC/lcevc_dec.h`.
- Integration role: Shared contract for implementation and plugin registration.
- Risks/study notes: State is mutable across frame handling; reviewers should check thread assumptions and lifecycle correctness around `decoder_handle` and codec state refs.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevcdecodebin.c`
- Purpose: Abstract wrapper bin that composes a base decoder + `lcevcdec`, exposing a single sink/src pair via ghost pads.
- Important symbols/config:
  - Private fields: `base_decoder` property, ghost pads, child elements.
  - `gst_lcevc_decode_bin_find_base_decoder()` auto-selects compatible base decoder by caps/rank.
  - Open/close on state transitions `NULL<->READY`.
  - Overrides `handle_message` to re-emit latency message from bin source.
- Dependencies: GStreamer bin/pbutils APIs, `gstlcevcdec`, and subclass-provided sink caps matcher (`get_base_decoder_sink_caps` virtual).
- Integration role: Reusable framework for codec-specific decode bins (`h264/h265/h266`) without duplicating composition logic.
- Risks/study notes:
  - Potential leak: list head from factory enumeration is advanced and later freed from moved pointer.
  - `g_assert(priv->base_decoder_element)` in close path can abort in unexpected lifecycle/error sequences.
  - Property `base-decoder` only mutable in `NULL` state; callers must configure before startup.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevcdecodebin.h`
- Purpose: Base class API for LCEVC decode wrapper bins.
- Important symbols/config:
  - `GST_LCEVC_DECODE_BIN_RANK_OFFSET` documents intended rank offset policy.
  - Derivable class with virtual `get_base_decoder_sink_caps`.
- Dependencies: Core GStreamer object model.
- Integration role: Extension point used by codec-specific bins to declare base codec compatibility.
- Risks/study notes: Rank policy comment and current concrete element ranks (`NONE`) are intentionally divergent due to autoplugging issues; future rank changes need system-wide autoplug validation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevcdecutils.c`
- Purpose: Utility layer for format mapping and allocating LCEVC picture handles from `GstVideoFrame`.
- Important symbols/config:
  - `gst_lcevc_dec_utils_get_color_format()` maps `GstVideoFormat` to `LCEVC_ColorFormat`.
  - `gst_lcevc_dec_utils_alloc_picture_handle()` fills `LCEVC_PictureDesc`, buffer/plane descriptors, then calls `LCEVC_AllocPictureExternal`.
- Dependencies: GStreamer video frame API and LCEVC SDK picture APIs.
- Integration role: Shared low-level interop used for both base input picture wrapping and enhanced output buffer wrapping.
- Risks/study notes:
  - Format map includes RGB/gray variants, but headers mark these as placeholder/not truly supported in plugin caps.
  - Assumes external memory layout/stride is acceptable to SDK; format additions must verify plane semantics carefully.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevcdecutils.h`
- Purpose: Public utility declarations and supported-format macro.
- Important symbols/config: `GST_LCEVC_DEC_UTILS_SUPPORTED_FORMATS` currently limits caps to YUV/NV formats; declarations for color-format mapping and picture-handle allocation.
- Dependencies: GStreamer core/video headers + LCEVC SDK headers.
- Integration role: Shared include for decoder element and decode bins.
- Risks/study notes: Supported caps and mapping table must remain aligned; drift can cause negotiation success with runtime conversion failure (or vice versa).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevch264decodebin.c`
- Purpose: Concrete `GstLcevcDecodeBin` for `video/x-h264` streams tagged `lcevc=true`.
- Important symbols/config:
  - Sink template caps: `video/x-h264, lcevc=(boolean)true`.
  - Base decoder compatibility caps: `video/x-h264, lcevc=false`.
  - Registered as `lcevch264decodebin` with `GST_RANK_NONE`.
- Dependencies: Inherits shared bin framework from `gstlcevcdecodebin`.
- Integration role: Entry element to decode H.264 base bitstream and apply LCEVC enhancement in one wrapper.
- Risks/study notes: Rank intentionally disabled due to autoplugging concerns; manual insertion or explicit selection may be required in real pipelines.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevch264decodebin.h`
- Purpose: Type declaration/registration declaration for H.264 wrapper bin.
- Important symbols/config: `GST_TYPE_LCEVC_H264_DECODE_BIN`, final type declaration, register declare macro.
- Dependencies: Base decode-bin header.
- Integration role: Compile-time glue for plugin registration and type checks.
- Risks/study notes: Minimal surface; behavior is driven by `.c` class init and inherited base class logic.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevch265decodebin.c`
- Purpose: Concrete wrapper bin for `video/x-h265` + `lcevc=true`.
- Important symbols/config: Same structure as H.264 variant; base decoder match is `video/x-h265, lcevc=false`; element name `lcevch265decodebin`; rank `NONE`.
- Dependencies: Shared decode-bin base and GStreamer type system.
- Integration role: H.265-specific autowrapping path for base decode + LCEVC enhancement.
- Risks/study notes: Same autoplug/rank caveat as other wrappers; metadata string updated to “H.265 + MPEG-5 LCEVC Decode Bin”.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevch265decodebin.h`
- Purpose: Type declaration for H.265 wrapper bin.
- Important symbols/config: Final type macro + registration declaration.
- Dependencies: `gstlcevcdecodebin.h`.
- Integration role: Header counterpart enabling registration and usage.
- Risks/study notes: No additional logic beyond type plumbing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevch266decodebin.c`
- Purpose: Concrete wrapper bin for `video/x-h266` + `lcevc=true`.
- Important symbols/config: Mirrors h264/h265 pattern; base decoder sink caps set to `video/x-h266, lcevc=false`; element `lcevch266decodebin`; rank `NONE`.
- Dependencies: Base decode-bin framework.
- Integration role: VVC/H.266 path for LCEVC wrapping where compatible base decoder exists.
- Risks/study notes: Deployment depends on availability of H.266 decoder factories advertising expected caps.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/gstlcevch266decodebin.h`
- Purpose: Type declaration for H.266 wrapper bin.
- Important symbols/config: Final type and register declaration macros.
- Dependencies: Base wrapper bin header.
- Integration role: Compile-time API for plugin registration/use.
- Risks/study notes: Behavior entirely inherited/implemented in `.c` + base class.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/meson.build`
- Purpose: Build definition for `gstlcevcdecoder` plugin library.
- Important symbols/config:
  - Source/header lists include base element, utils, abstract bin, and codec-specific wrappers.
  - Optional dependency: `dependency('lcevc_dec', version: '>= 4.0.1', required: get_option('lcevcdecoder'))`.
  - Links against `gstpbutils`, `gstvideo`, `gstcodecparsers`, and `lcevc_dec`.
- Dependencies: Meson option `lcevcdecoder` controls whether missing SDK is fatal; plugin is built only when dependency resolves.
- Integration role: Connects extension into gst-plugins-bad plugin build/install pipeline.
- Risks/study notes: Build success depends on correct `pkg-config` visibility for `lcevc_dec`; version floor is explicit and may block older SDKs.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/lcevcdecoder/plugin.c`
- Purpose: Plugin entrypoint registering all LCEVC decoder elements.
- Important symbols/config:
  - Registers `lcevcdec`, `lcevch264decodebin`, `lcevch265decodebin`, `lcevch266decodebin`.
  - `GST_PLUGIN_DEFINE` metadata names plugin `lcevcdecoder`.
- Dependencies: GStreamer plugin loader + element registration macros; includes all local element headers.
- Integration role: Single dynamic plugin exposing both raw enhancer element and codec-specific wrapper bins.
- Risks/study notes:
  - `ret` accumulation uses `ret |= ...` from initial `FALSE`, so success is “any registered” rather than “all registered”.
  - If partial registration is unintended, this can mask missing elements at init time.

