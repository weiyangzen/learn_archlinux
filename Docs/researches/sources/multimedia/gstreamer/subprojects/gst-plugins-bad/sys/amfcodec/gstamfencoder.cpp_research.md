# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfencoder.cpp

Source group: `group-024519-6f71bb083192`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfav1enc.cpp`
- **Purpose**: Concrete `GstAmfEncoder` subclass implementing AMF-backed AV1 encode element (`amfav1enc`), including class registration, dynamic capability probing, runtime property handling, format setup, and output buffer conversion.
- **Important symbols/config**:
  - Device capability struct: `GstAmfAv1EncDeviceCaps` (throughput/caps/default QPs/GOP/pre-analysis support).
  - Public enums exposed as plugin API: usage, rate-control, preset.
  - Runtime-reconfigurable properties guarded by `prop_lock`, tracked via `property_updated`.
  - Conditional properties only installed when AMF reports support (`pre-encode`, `smart-access-video`, PA options).
  - Sink/src caps built from AMF IO caps; AV1 output fixed to `profile=main`, `stream-format=obu-stream`, `alignment=tu`.
- **Dependencies**:
  - AMF SDK (`Component.h`, `VideoEncoderAV1.h`, `Factory.h`).
  - Base glue from `gstamfencoder.h` (virtual hooks + PA helper).
  - GStreamer video encoder/pad template/property APIs.
- **Integration role**:
  - Implements subclass hooks: `set_format`, `set_output_state`, `set_surface_prop`, `create_output_buffer`, `check_reconfigure`.
  - `gst_amf_av1_enc_register()` creates AMF component, probes caps, registers per-device element names (`amfav1enc`, `amfav1deviceNenc`).
- **Risks/edge cases**:
  - Force-keyframe path sets `AMF_VIDEO_ENCODER_AV1_FORCE_FRAME_TYPE_NONE`; this looks counterintuitive for a forced keyframe request and should be validated against AMF semantics.
  - Several `SetProperty` calls for dynamic QP/bitrate tuning ignore return status; partial misconfiguration could go unnoticed.
  - BT.601 mapping intentionally disabled due to driver bug; color behavior may differ from input intent for BT.601 content.
- **Study notes**:
  - Good reference for “capability-gated property surface” pattern in GStreamer hardware encoders.
  - HDR metadata path (`AMFHDRMetadata`) is important for HDR10 correctness and worth comparing with other codec elements for parity.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfav1enc.h`
- **Purpose**: Minimal header declaring AV1 encoder registration entrypoint.
- **Important symbols/config**:
  - `gst_amf_av1_enc_register(GstPlugin*, GST_AMF_PLATFORM_DEVICE*, gpointer context, guint rank)`.
- **Dependencies**:
  - `gstamfencoder.h` (base type contracts), `gstamfplatform.h` (platform device abstraction).
- **Integration role**:
  - Called by plugin init/platform enumeration code to register AV1 element per AMF device/context.
- **Risks**:
  - No local risks; thin declaration-only layer.
- **Study notes**:
  - Mirrors structure used by other codec headers; useful for tracing plugin registration flow.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfencoder.cpp`
- **Purpose**: Abstract AMF encoder base class (`GstAmfEncoder`) handling lifecycle, context/device setup, frame upload/surface creation, AMF submit/query loops, timestamp mapping, allocation negotiation, and PA helper utilities.
- **Important symbols/config**:
  - Private state: AMF context/component, internal pool, timestamp queue, DTS offset logic.
  - OS split:
    - Windows: D3D11 path, shared-texture copy/fencing, context query support.
    - Non-Windows: Vulkan AMF context init + host-memory surface path.
  - Virtual hook contract used by subclasses: set format/output state/surface props/output buffer/reconfigure check.
  - PA enums and helpers (`gst_amf_encoder_set_pre_analysis_options`, `gst_amf_encoder_check_pa_supported_options`) centralized here.
- **Dependencies**:
  - AMF core + component APIs.
  - GStreamer `GstVideoEncoder`, buffer pools, video frames/meta.
  - Windows-only: `gst-d3d11`, COM, DXGI, timer APIs.
- **Integration role**:
  - Core execution engine for codec-specific subclasses (AV1/H.264/etc.) with codec logic delegated via class vfuncs.
  - Normalizes platform memory handling and encoded-output correlation to `GstVideoCodecFrame`.
- **Risks/edge cases**:
  - In `gst_amf_encoder_handle_frame`, `gst_video_codec_frame_unref(frame)` is called before passing `frame` into `gst_amf_encoder_submit_input`; lifetime/order should be reviewed for potential use-after-unref.
  - Submit/output loop depends on AMF queue behavior and sleeps (`g_usleep(1000)`); could affect latency under load.
  - Non-Windows path currently copies sysmem (`TODO` mentions missing zero-copy), impacting performance.
- **Study notes**:
  - This file is the key for debugging timing/DTS behavior and memory interop issues.
  - PA option plumbing here is reusable and codec-agnostic; codec files mainly gate/apply it.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfencoder.h`
- **Purpose**: Public/internal contract for the abstract AMF encoder base class and shared PA option types/defaults.
- **Important symbols/config**:
  - Type macros and class layout for `GstAmfEncoder`.
  - Subclass vfuncs: `set_format`, `set_output_state`, `set_surface_prop`, `create_output_buffer`, `check_reconfigure`.
  - PA structs:
    - `GstAmfEncoderPASupportedOptions` (feature flags).
    - `GstAmfEncoderPreAnalysis` (runtime values).
  - PA defaults (`DEFAULT_PA_*`) and enum GTypes.
- **Dependencies**:
  - AMF `Component.h`, `PreAnalysis.h`, GStreamer core/video headers.
- **Integration role**:
  - Defines the ABI/API boundary that AV1/H.264 encoder implementations plug into.
- **Risks**:
  - Header-level risk is mostly compatibility: vfunc/struct changes would ripple across all AMF codec elements.
- **Study notes**:
  - Use this as the canonical map of which settings are shared vs codec-specific.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfh264enc.cpp`
- **Purpose**: Concrete AMF H.264 encoder element (`amfh264enc`) with richer profile/B-frame/interlace/packetization handling than AV1 path.
- **Important symbols/config**:
  - `GstAmfH264EncDeviceCaps` captures H.264-specific capabilities (profiles, B-frame support, interlace, mini-GOP, delta-QP support).
  - Enum GTypes: usage/rate-control/preset.
  - Downstream-aware behavior:
    - `getcaps()` constrains interlace if downstream profile cannot support it.
    - `set_output_state()` parses SPS/PPS and emits caps/codec_data for `avc` stream-format.
  - Dynamic property model similar to AV1 with `property_updated` + mutex.
- **Dependencies**:
  - Base `GstAmfEncoder`, AMF VCE (`VideoEncoderVCE.h`), GStreamer H.264 parser + codec utils.
- **Integration role**:
  - Registers per-device type/feature names and plugs codec-specific behavior into base class hooks.
  - Bridges AMF output format differences (`byte-stream` vs packetized AVC with length-prefixed NAL units).
- **Risks/edge cases**:
  - Capability default query appears suspicious: `default_qp_p` and `default_qp_b` read using `AMF_VIDEO_ENCODER_QP_I` key; may be copy-paste bug affecting defaults shown to users.
  - Several dynamic `SetProperty` calls after `Init()` ignore return status (silent config drift possible).
  - Interlace/profile filtering depends on downstream caps introspection; unexpected caps may fail profile selection.
- **Study notes**:
  - Strong example of combining runtime downstream negotiation with hardware capability gating.
  - Useful reference for codec_data generation and NAL repackaging path.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/gstamfh264enc.h`
- **Purpose**: Minimal header exposing H.264 encoder registration function.
- **Important symbols/config**:
  - `gst_amf_h264_enc_register(GstPlugin*, GST_AMF_PLATFORM_DEVICE*, gpointer, guint)`.
- **Dependencies**:
  - `gstamfencoder.h`, `gstamfplatform.h`.
- **Integration role**:
  - Entrypoint used by plugin init/device scan to register H.264 AMF element variants.
- **Risks**:
  - None beyond standard declaration coupling.
- **Study notes**:
  - Matches AV1 header pattern; confirms registration architecture is codec-module-per-header with shared base runtime.

