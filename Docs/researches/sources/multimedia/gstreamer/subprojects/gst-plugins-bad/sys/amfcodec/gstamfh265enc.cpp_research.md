# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfh265enc.cpp

Source group: `group-024520-b147552b249b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfh265enc.cpp`

- **Purpose**: Implements `amfh265enc`, a GStreamer `GstVideoEncoder` subclass (via `GstAmfEncoder`) that drives AMD AMF HEVC hardware encoding, including capability discovery, property exposure, format negotiation, encoder setup, and output buffer creation.
- **Important symbols/configuration**:
  - Type/instance structs: `GstAmfH265Enc`, `GstAmfH265EncClass`, `GstAmfH265EncDeviceCaps`, `GstAmfH265EncClassData`.
  - Public enum GTypes exposed as plugin API: usage, rate-control, preset.
  - Property IDs include core encode controls (`bitrate`, `max-bitrate`, `gop-size`, QP, refs, `aud`) and conditional feature sets (`smart-access-video`, `pre-encode`, extensive pre-analysis `pa-*` options).
  - Caps docs: sink supports `NV12`/`P010_10LE` raw (with D3D11 feature on Windows); src is `video/x-h265` byte-stream AU alignment, profiles `main`/`main-10`.
- **Dependencies**:
  - AMF SDK interfaces (`AMFComponent`, caps/property constants, `AMFVideoEncoder_HEVC`).
  - GStreamer video encoder base + caps/tag APIs.
  - Shared AMF helpers from base AMF encoder layer (`gst_amf_encoder_set_subclass_data`, `gst_amf_encoder_set_pre_analysis_options`, `gst_amf_encoder_check_pa_supported_options`).
- **Integration role**:
  - Registered dynamically per detected AMF context/device via `gst_amf_h265_enc_register`.
  - During class creation it probes AMF caps to build runtime sink/src caps and property ranges/defaults; this makes element behavior hardware-specific.
  - `getcaps` tightens sink format based on downstream requested HEVC profile.
  - `set_format` maps negotiated input/video color metadata into AMF properties, initializes component, applies rate control/QP/GOP and optional HDR metadata.
  - `set_surface_prop` handles per-frame force-IDR and AUD insertion; `create_output_buffer` wraps AMF output and marks sync points for IDR.
- **Risks / edge cases**:
  - Several `SetProperty` calls after init (QP/bitrate paths) ignore return values; silent AMF rejection could leave unexpected runtime behavior.
  - `get_downstream_profiles()` hard-fails setup when downstream profile is absent/any; this is strict and may reduce interoperability with loosely declared downstream caps.
  - Property updates are lock-protected and trigger reconfigure via `property_updated`, but `aud` intentionally bypasses reconfigure; behavior depends on AMF honoring per-surface property every frame.
  - HDR metadata only set when PQ + both mastering and content-light info exist; incomplete HDR pipelines fall back silently to non-HDR signaling.
  - Windows vs non-Windows memory paths differ; D3D11-only requirement on Windows can reject otherwise valid host-memory cases.
- **Study notes**:
  - Compare with `gstamfh264enc.cpp`/`gstamfav1enc.cpp` for consistency in error handling and reconfigure semantics.
  - Trace `gst_amf_encoder_*pre_analysis*` helpers to understand supported-option gating and default behavior.
  - Validate why skip-frame is force-disabled (`need investigation` comment) and whether this is still required for modern AMF runtime.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfh265enc.h`

- **Purpose**: Minimal public header exposing registration entry point for HEVC encoder element.
- **Important symbols/configuration**:
  - `gst_amf_h265_enc_register(GstPlugin*, GST_AMF_PLATFORM_DEVICE*, gpointer context, guint rank)`.
  - Uses `GST_AMF_PLATFORM_DEVICE` abstraction from platform header.
- **Dependencies**:
  - `gstamfencoder.h` for base AMF encoder types.
  - `gstamfplatform.h` for cross-platform device typedef.
- **Integration role**:
  - Called by plugin bootstrap (`plugin.cpp`) after AMF context init; contributes one encoder feature per device/context.
- **Risks**:
  - None in this file itself; correctness depends on caller providing valid AMF context/device pairing.
- **Study notes**:
  - Registration contract is intentionally narrow; most logic lives in `.cpp` class-data creation and class init.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfplatform.h`

- **Purpose**: Platform abstraction typedef for AMF plugin device handle type.
- **Important symbols/configuration**:
  - On Windows: `GST_AMF_PLATFORM_DEVICE` is `GstD3D11Device`.
  - On non-Windows: `GST_AMF_PLATFORM_DEVICE` is `void` (placeholder; effectively unused).
- **Dependencies**:
  - `glib.h`; Windows additionally `gst/d3d11/gstd3d11.h`.
- **Integration role**:
  - Lets shared registration signatures compile on both Windows and Linux while using device-specific data only where needed.
- **Risks**:
  - `void` typedef on non-Windows reduces type safety; accidental misuse would only surface at compile/use sites.
- **Study notes**:
  - This is a thin compatibility seam; real platform branching is in `plugin.cpp` and encoder class-data probing.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfutils.cpp`

- **Purpose**: AMF runtime loader/initializer and AMF error-string utility.
- **Important symbols/configuration**:
  - Globals: `_factory` (AMF factory pointer), `loaded`.
  - `gst_amf_load_library()` loads `AMF_DLL_NAMEA`, resolves `AMF_INIT_FUNCTION_NAME`, calls init with `AMF_FULL_VERSION`.
  - `gst_amf_init_once()` wraps initialization with `g_once_init_enter/leave`.
  - `gst_amf_get_factory()` exposes factory pointer.
  - `gst_amf_result_to_string()` maps many `AMF_RESULT` enums to names.
- **Dependencies**:
  - AMF core headers (`Factory.h`, `Result.h` via header).
  - GLib module loader (`gmodule`).
- **Integration role**:
  - Central bootstrap used by plugin init before any AMF context/component operations.
  - Error formatting macro users (`GST_AMF_RESULT_ARGS`) depend on its result-string mapping for logs.
- **Risks**:
  - `GModule*` handle is not retained globally; lifetime relies on process/module behavior after init call (likely fine in practice, but implicit).
  - Unknown/new AMF result codes map to `"Unknown"`, reducing diagnostics granularity for future SDK versions.
- **Study notes**:
  - Confirm AMF init/library lifetime expectations from AMF SDK docs; this file assumes one-time init and persistent factory validity.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfutils.h`

- **Purpose**: Public declarations for AMF utility functions/macros.
- **Important symbols/configuration**:
  - API: `gst_amf_init_once`, `gst_amf_get_factory`, `gst_amf_result_to_string`.
  - Logging helpers: `GST_AMF_RESULT_FORMAT`, `GST_AMF_RESULT_ARGS(r)`.
- **Dependencies**:
  - `gst/gst.h` and AMF `core/Result.h`.
- **Integration role**:
  - Shared include for AMF codec plugin units needing runtime init, factory access, and consistent result logging.
- **Risks**:
  - Factory is exposed as `gpointer`; consumers must cast correctly.
- **Study notes**:
  - Macro pattern is widely used in this plugin; helpful for fast grep of AMF failure paths.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/meson.build`

- **Purpose**: Build definition for `gstamfcodec` plugin library and source/doc registration.
- **Important symbols/configuration**:
  - Sources include encoder implementations (`h264/h265/av1`), shared encoder base, utils, and plugin bootstrap.
  - Option gate: `amfcodec` Meson option; early exit when disabled.
  - Platform gate: only Windows/Linux accepted.
  - Windows-specific requirements: `gstd3d11`, non-UWP target, `winmm` + `mmsystem.h`.
  - Compiler warning suppressions for non-MSVC due to AMF SDK/header issues.
  - Built as `library('gstamfcodec', ...)` with GST deps + `gmodule`.
- **Dependencies**:
  - GStreamer base/video/pbutils/codecparsers deps.
  - AMF headers from local `include` dir.
  - Platform deps appended conditionally.
- **Integration role**:
  - Controls whether plugin is built/installed, and under what environment constraints.
  - Registers source/header paths for plugin docs metadata aggregation.
- **Risks**:
  - Linux enabled at build-system level, but runtime path depends on Vulkan init support in AMF/driver; possible build-success/runtime-no-feature mismatch.
  - Multiple warning suppressions may hide real regressions in plugin code mixed with SDK noise.
- **Study notes**:
  - Check Meson option defaults and CI matrix to ensure Linux AMF path is actually exercised.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/plugin.cpp`

- **Purpose**: Plugin entrypoint that initializes AMF and registers codec elements per available backend/device.
- **Important symbols/configuration**:
  - `plugin_init_d3d11` (Windows): checks OS version (>= Windows 8), AMF runtime availability, DXGI adapter enumeration, AMD vendor filter (`0x1002`, `0x1022`), D3D11 device/context setup, per-adapter encoder registration.
  - `plugin_init_vulkan` (non-Windows): AMF init + `AMFContext1::InitVulkan(NULL)`, then encoder registration.
  - Ranks: H264/H265 registered as `GST_RANK_PRIMARY`, AV1 as `GST_RANK_NONE`.
  - Final plugin declaration via `GST_PLUGIN_DEFINE`.
- **Dependencies**:
  - AMF factory/context APIs.
  - Windows: D3D11/DXGI/WRL/version helpers.
  - Linux: C++ smart pointer support and AMF Vulkan context path.
  - Encoder register APIs from per-codec headers.
- **Integration role**:
  - Central discovery/orchestration layer connecting runtime hardware/backend detection to concrete GStreamer element registration.
  - Supports multi-GPU AMD systems by registering multiple device-specific element types (as created by per-encoder register functions).
- **Risks**:
  - Failure paths mostly degrade to status warnings and return `TRUE`; plugin loads but may expose no elements, which can confuse users.
  - Linux path uses `InitVulkan(NULL)` with minimal explicit device selection; behavior depends heavily on AMF runtime defaults.
  - AV1 intentionally low rank may hide hardware capability unless explicitly requested.
- **Study notes**:
  - For troubleshooting “plugin present but encoder missing,” start here: status warnings, adapter filter, and context init result checks are decisive.

