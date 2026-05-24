# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/gstwicimagingfactory.cpp

Source group: `group-024615-526dd10002f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/gstwicdecoder.cpp`
- **Purpose:** Abstract `GstVideoDecoder` base for WIC-backed image decoders; handles common input upload, WIC decoder creation, and frame dispatch.
- **Important symbols/config:** `G_DEFINE_ABSTRACT_TYPE_WITH_PRIVATE`, private fields (`GstWicImagingFactory *factory`, `IStream *stream`), virtual contract via class members `codec_id`, `set_format`, `process_output`.
- **Dependencies:** GStreamer video decoder API, Windows COM (`IStream`, `IWICBitmapDecoder`), WRL `ComPtr`, helper APIs from `gstwicimagingfactory`.
- **Integration role:** Shared decode pipeline for concrete elements (`wicjpegdec`, `wicpngdec`): open factory/stream, write compressed buffer to in-memory `IStream`, build codec-specific decoder, extract frame 0, delegate output conversion.
- **Risks:** Reused mutable `IStream` per frame assumes serialized decode calls; no explicit locking. Error path text has typo (`HRSULT`). COM/object-thread assumptions rely on WIC object behavior.
- **Study notes:** Trace lifecycle callbacks (`open/close/stop/set_format/handle_frame`) to understand how subclasses only implement format/output logic.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/gstwicdecoder.h`
- **Purpose:** Public/ABI header for abstract WIC decoder type and subclass vfunc interface.
- **Important symbols/config:** `GstWicDecoder` stores `input_state` and private pointer; `GstWicDecoderClass` defines `codec_id`, `set_format`, `process_output`.
- **Dependencies:** GStreamer core/video headers, `gstwicimagingfactory.h`, WIC interfaces in method signatures.
- **Integration role:** Contract that concrete codec decoders must satisfy; base class uses these hooks at runtime.
- **Risks:** Macro bug: `GST_IS_WIC_DECODER_CLASS(obj)` references `klass` instead of `obj` in macro body.
- **Study notes:** This file is the extension point map for adding new WIC codecs.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/gstwicimagingfactory.cpp`
- **Purpose:** Wraps `IWICImagingFactory` in a `GstObject`, creating COM/WIC context on a dedicated GLib thread with its own main context/loop.
- **Important symbols/config:** `_GstWicImagingFactory` fields (`handle`, `thread`, `lock/cond`, `context`, `loop`), `gst_wic_imaging_factory_new`, `gst_wic_imaging_factory_check_codec_support`.
- **Dependencies:** GLib threads/locks/mainloop, COM (`CoInitializeEx`, `CoCreateInstance`), WIC decoder/encoder creation APIs.
- **Integration role:** Central factory provider for plugin init and all decoder instances; also used to probe codec availability.
- **Risks:** `handle` is a raw COM pointer shared beyond factory thread without explicit synchronization; correctness depends on COM object/threading model. `CoInitializeEx` result is not checked.
- **Study notes:** Thread bootstrap uses idle callback + condition variable to guarantee loop readiness before construction returns.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/gstwicimagingfactory.h`
- **Purpose:** Declares final `GstWicImagingFactory` type and minimal API surface.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, `gst_wic_imaging_factory_new`, `gst_wic_imaging_factory_get_handle`, `gst_wic_imaging_factory_check_codec_support`.
- **Dependencies:** GStreamer object system, WIC/Windows typedefs via `gstwicutils.h`.
- **Integration role:** Shared boundary between plugin/decoders and COM factory implementation.
- **Risks:** Exposes raw `IWICImagingFactory *`, so callers must respect lifetime/threading assumptions from implementation.
- **Study notes:** API is intentionally small: create, fetch handle, probe codec.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/gstwicjpegdec.cpp`
- **Purpose:** Concrete JPEG decoder element (`wicjpegdec`) using WIC, outputting negotiated raw formats.
- **Important symbols/config:** Pad caps (`sink image/jpeg`, `src {BGR,GRAY8,NV12,Y42B,Y444}`), `decoder_class->codec_id = GUID_ContainerFormatJpeg`, output pipeline helpers (`prepare_yuv_output`, `prepare_rgb_output`, `fill_*`, `update_output_state`).
- **Dependencies:** Base `GstWicDecoder`, WIC JPEG-specific interfaces (`IWICJpegFrameDecode`, `IWICPlanarBitmapSourceTransform`), video frame mapping/copy paths.
- **Integration role:** Implements subclass hooks `set_format` and `process_output`; selects native YUV when possible (incl. NV12 preference for 4:2:0), else RGB conversion.
- **Risks:** 4:4:0 explicitly unsupported; CMYK/native unsupported paths force conversion. Multiple memory copies and intermediate bitmaps can cost performance. Interlaced workaround relies on inferred dimension pattern.
- **Study notes:** The most important logic is format selection from `WICJpegFrameHeader::SampleFactors` and downstream state renegotiation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/gstwicjpegdec.h`
- **Purpose:** Type declaration for final JPEG decoder element.
- **Important symbols/config:** `GST_TYPE_WIC_JPEG_DEC`, `G_DECLARE_FINAL_TYPE(..., GstWicDecoder)`.
- **Dependencies:** GStreamer core and `gstwicdecoder.h`.
- **Integration role:** Enables plugin registration/type lookup for `wicjpegdec`.
- **Risks:** None in header itself; behavior is entirely in `.cpp`.
- **Study notes:** Minimal boilerplate, no extra API.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/gstwicpngdec.cpp`
- **Purpose:** Concrete PNG decoder element (`wicpngdec`) using WIC with format normalization/conversion.
- **Important symbols/config:** Pad caps (`sink image/png`, `src {RGBA64_LE,BGRA,RGBA,BGR,RGB,GRAY8,GRAY16_BE}`), `codec_id = GUID_ContainerFormatPng`, helper flow (`prepare_output`, `fill_output`, `update_output_state`).
- **Dependencies:** Base `GstWicDecoder`, WIC bitmap source + format converter, utils for WIC↔GStreamer format mapping.
- **Integration role:** Subclass implementation for PNG path; detects native pixel format, converts indexed/unsupported grayscale/RGB48 cases, allocates and fills output frames.
- **Risks:** Potential format-endianness mismatch deserves verification (`GRAY16_BE` in caps vs mapping uses `GRAY16_LE`). Uses row copy loops with intermediate WIC bitmap allocation.
- **Study notes:** Compared to JPEG path, PNG decode is simpler: no planar YUV transform branch.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/gstwicpngdec.h`
- **Purpose:** Type declaration for final PNG decoder element.
- **Important symbols/config:** `GST_TYPE_WIC_PNG_DEC`, `G_DECLARE_FINAL_TYPE(..., GstWicDecoder)`.
- **Dependencies:** GStreamer core and `gstwicdecoder.h`.
- **Integration role:** Enables element registration/type exposure as `wicpngdec`.
- **Risks:** None in header-level declarations.
- **Study notes:** Boilerplate-only type surface.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/gstwicutils.cpp`
- **Purpose:** Shared WIC utility helpers for pixel format mapping and safe bitmap locking.
- **Important symbols/config:** Static `format_map[]`, `gst_wic_pixel_format_to_gst`, `gst_wic_pixel_format_from_gst`, `gst_wic_lock_bitmap`.
- **Dependencies:** WIC GUID APIs (`IsEqualGUID`), COM `IWICBitmapLock`, GStreamer logging/assert macros.
- **Integration role:** Used by JPEG/PNG decoders to choose/convert formats and to access bitmap memory for copy-out.
- **Risks:** Mapping table is intentionally partial; unmapped formats require converter fallback and can affect fidelity/perf.
- **Study notes:** `gst_wic_lock_bitmap` centralizes lock/stride/pointer retrieval and error reporting.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/gstwicutils.h`
- **Purpose:** Utility declarations and Windows/WIC include hub for the plugin.
- **Important symbols/config:** `GST_WIC_CLEAR_COM` release macro, format conversion function declarations, bitmap lock helper declaration.
- **Dependencies:** Windows headers (`windows.h`, `wincodec.h`, `wincodecsdk.h`) and GStreamer video types.
- **Integration role:** Shared low-level contract across factory and decoders.
- **Risks:** `GST_WIC_CLEAR_COM` uses raw pointer release semantics; misuse with non-COM or ownership confusion would be unsafe.
- **Study notes:** This header is effectively the plugin’s Windows interop boundary.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/meson.build`
- **Purpose:** Build definition for the `gstwic` plugin.
- **Important symbols/config:** Source/header lists, option gate `get_option('wic')`, MSVC-only check, `windowscodecs` discovery, Windows 10 SDK/target checks, conditional `extra_args` to force `WINVER/_WIN32_WINNT` to 0x0A00.
- **Dependencies:** Meson toolchain (`cc`, `cxx`), Windows SDK headers/libs, GStreamer deps (`gstbase_dep`, `gstvideo_dep`).
- **Integration role:** Controls whether WIC plugin is compiled and installed; links `windowscodecs` and registers docs sources for plugin metadata.
- **Risks:** Hard MSVC + Win10 assumptions reduce portability; forced macro bump may diverge from broader project target settings.
- **Study notes:** Build gating is strict and fail-fast when option explicitly enabled but prerequisites missing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/wic/plugin.cpp`
- **Purpose:** Plugin entrypoint; initializes debug categories and conditionally registers WIC JPEG/PNG decoders.
- **Important symbols/config:** `plugin_init`, `GST_PLUGIN_DEFINE`, codec probes via `gst_wic_imaging_factory_check_codec_support`, registrations for `wicjpegdec` and `wicpngdec`.
- **Dependencies:** GStreamer plugin API, imaging factory wrapper, decoder type headers, WIC container GUIDs.
- **Integration role:** Runtime feature detection layer: plugin can load even if one/both codecs unsupported, registering only available elements.
- **Risks:** Returning `TRUE` when factory creation fails means plugin loads with no elements, which can look like silent capability loss.
- **Study notes:** Registration policy is capability-driven rather than compile-time fixed, matching Windows codec availability variability.

