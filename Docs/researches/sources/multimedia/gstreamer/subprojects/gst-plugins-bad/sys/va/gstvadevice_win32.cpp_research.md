# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvadevice_win32.cpp

Source group: `group-024607-c9f89c267eee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvadeinterlace.c`
- **Purpose:** Implements `vadeinterlace`, a VA-API `GstVaBaseTransform` that converts interlaced input into progressive output (typically 2 output fields per input frame).
- **Important symbols/config:** `GstVaDeinterlace` state (`history[8]`, `hdepth`, `hcurr`, `curr_field`, `method`, `default_duration`), `gst_va_deinterlace_generate_output()`, `gst_va_deinterlace_transform_caps()`, `gst_va_deinterlace_fixate_caps()`, `gst_va_filter_install_deinterlace_properties()`.
- **Dependencies:** GStreamer base transform/video APIs, VA-API VPP/deinterlace caps, internal `GstVaFilter`/`GstVaBaseTransform` helpers.
- **Integration role:** Dynamically builds deinterlace filter buffers from driver caps, negotiates caps/framerate behavior, and registers per-device element type via `gst_va_deinterlace_register()`.
- **Risks:** Backward references are forcibly disabled due to missing drain path in `GstBaseTransform` (quality/algorithm limitations near EOS); hard history cap (`hdepth > 8` error); latency estimate depends on fallback FPS (25) when upstream FPS is unknown; unsupported input interlace modes (`ALTERNATE`, `FIELDS`).
- **Study notes:** Track field selection logic in `_set_field()` (rate-direction aware) and timestamp/duration splitting in `generate_output()`; this is key to A/V sync and reverse playback behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvadeinterlace.h`
- **Purpose:** Public registration entrypoint for deinterlace element.
- **Important symbols/config:** `gst_va_deinterlace_register(GstPlugin*, GstVaDevice*, guint rank)`.
- **Dependencies:** `GstVaDevice` definition.
- **Integration role:** Used by plugin init/feature factory code to register per-device deinterlace element variants.
- **Risks:** None in header itself; behavior depends entirely on `.c` registration logic.
- **Study notes:** Minimal ABI surface; changes here affect plugin registration signatures.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvadevice.h`
- **Purpose:** Defines discoverable VA device abstraction (`GstVaDevice`) as a `GstMiniObject`.
- **Important symbols/config:** `display`, `render_device_path`, `index`; APIs `gst_va_device_find_devices()` and `gst_va_device_list_free()`.
- **Dependencies:** Core GStreamer miniobject APIs and `gst/va/gstva.h` display type.
- **Integration role:** Device enumeration feeds per-device element registration and naming.
- **Risks:** Lifetime/refcount correctness is critical because device structs own display objects.
- **Study notes:** Distinguish miniobject semantics from GObject semantics when tracing ownership.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvadevice_linux.c`
- **Purpose:** Linux VA device discovery implementation.
- **Important symbols/config:** `gst_va_device_find_devices()` with `HAVE_GUDEV` path (DRM subsystem query + `renderD*` filtering) and fallback `/dev/dri/renderD128..135` scan.
- **Dependencies:** GUdev (optional), DRM render nodes, `gst_va_display_drm_new_from_path()`.
- **Integration role:** Produces validated device list by attempting display creation per node before exposing device.
- **Risks:** Fallback mode only probes first 8 render nodes; implicit dependence on naming conventions (`renderD` prefix).
- **Study notes:** GUdev path sorts by device file for deterministic ordering.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvadevice_win32.cpp`
- **Purpose:** Windows VA device discovery using DXGI adapters.
- **Important symbols/config:** `CreateDXGIFactory1`, adapter `LUID` conversion to string, `gst_va_display_win32_new(luid_str)`.
- **Dependencies:** DXGI/WRL COM APIs plus GStreamer VA display wrapper.
- **Integration role:** Maps each usable adapter to `GstVaDevice` with stable incremental index.
- **Risks:** Adapter identity is stringified LUID (integration code must treat `render_device_path` as opaque on Windows).
- **Study notes:** Lifecycle mirrors Linux implementation (miniobject + list-free pattern) despite platform-specific discovery.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvadisplay_priv.c`
- **Purpose:** Internal capability-query helpers over `GstVaDisplay`/libva.
- **Important symbols/config:** `gst_va_display_get_profiles()`, `gst_va_display_get_image_formats()`, `gst_va_display_has_vpp()`, and encoder attribute readers via `__get_config_attrib()` macro wrapper.
- **Dependencies:** libva query APIs (`vaQueryConfigProfiles`, `vaGetConfigAttributes`, etc.), profile/codec mapping helpers, VA video-format conversion helpers.
- **Integration role:** Centralizes low-level capability probing for encoder/filter/element setup and property exposure.
- **Risks:** Mixed return semantics (`0`, `-1`, `FALSE`) require careful caller handling; driver `VA_ATTRIB_NOT_SUPPORTED` paths can silently downgrade behavior.
- **Study notes:** Attribute helpers intentionally separate “query failed” vs “unsupported”; this distinction drives fallback decisions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvadisplay_priv.h`
- **Purpose:** Internal declarations for VA display capability helpers.
- **Important symbols/config:** Prototypes for profile/image-format/VPP checks and encoder attribute accessors.
- **Dependencies:** `gst/va/gstva.h`, `va/va.h`.
- **Integration role:** Shared internal contract across encoder/filter/codec modules.
- **Risks:** ABI mismatch risk if function signatures drift from implementation.
- **Study notes:** This is private plumbing, not end-user plugin API.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvaencoder.c`
- **Purpose:** Stateful VA encoder core object (`GstVaEncoder`) handling config/context lifecycle, reconstruct surfaces, caps derivation, and picture submission.
- **Important symbols/config:** Setup/open/close chain (`gst_va_encoder_setup`, `open_2`, `open`, `close`), recon pool management (`_get_reconstructed_buffer_pool`), picture object lifecycle (`gst_va_encode_picture_new/free`), rate-control enum synthesis.
- **Dependencies:** libva encode APIs (`vaCreateConfig/Context/Buffer`, `vaBegin/Render/EndPicture`), VA allocators/pools, display-capability helpers, caps/profile helpers.
- **Integration role:** Reusable backend for codec-specific encoders to create params/buffers and submit encoded pictures while abstracting pool/config reuse.
- **Risks:** State transitions are lock-sensitive; reconfiguration paths (`_skip_setup`, `_skip_open`) can hide stale assumptions; many hard failures on pool/buffer creation; setup requires consistent chroma/rt-format between encoder and reconstruct pool.
- **Study notes:** Read along lifecycle edges: `setup -> open -> set recon -> encode -> close`; coded-buffer and param-buffer destruction correctness is a critical reliability point.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvaencoder.h`
- **Purpose:** Public API for `GstVaEncoder` and `GstVaEncodePicture`.
- **Important symbols/config:** Open/setup/close methods, reconstruct pool config APIs, caps queries, param/packed-header helpers, encode call.
- **Dependencies:** `gst/va`, `gst/video`, libva types.
- **Integration role:** Contract used by codec-specific VA encoders.
- **Risks:** Call-order dependent API (`setup/open` preconditions) is easy to misuse.
- **Study notes:** `GstVaEncodePicture` carries both raw/reconstruct buffers and VA coded buffer handle; ownership rules matter.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvafilter.c`
- **Purpose:** Generic VA VPP/filter engine (`GstVaFilter`) for capabilities, filter property installation, processing pipeline, composition, orientation/cropping, and color metadata mapping.
- **Important symbols/config:** `gst_va_filter_open/close/process/compose`, dynamic filter cap discovery (`gst_va_filter_ensure_filters`), deinterlace property enum generation, `gst_va_filter_get_caps`, color mapping (`_config_color_properties`), surface flag helper `gst_va_buffer_get_surface_flags`.
- **Dependencies:** libva VPP APIs, GStreamer video/caps/colorimetry/crop metadata APIs, internal VA caps/display helpers.
- **Integration role:** Shared processing backend for elements like postproc/deinterlace; also exports plugin-facing enums and property installation based on runtime driver support.
- **Risks:** Open/close marked “not thread-safe”; driver-specific quirks (Intel iHD/i965, Gallium) alter accepted formats/features; filter buffer lifecycle errors can leak VA buffers; deinterlace method enum type is static-first-build behavior.
- **Study notes:** Understand three layers: capability discovery, filter buffer programming, and per-frame pipeline buffer submission; bugs usually appear at boundaries between them.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvafilter.h`
- **Purpose:** Public interface/types for VA filter subsystem.
- **Important symbols/config:** `GstVaDeinterlaceMethods`, property ID enum (`GST_VA_FILTER_PROP_*`), `GstVaSample`, composition transaction structs, process/caps/orientation/crop APIs.
- **Dependencies:** GStreamer VA/video types and libva VPP headers.
- **Integration role:** Shared API used by VA elements and helper layers.
- **Risks:** Property ID stability matters for class install/set/get consistency.
- **Study notes:** `GstVaSample` contains both public inputs and private resolved surface/rect fields used internally by `process`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvah264dec.c`
- **Purpose:** VA-API-backed H.264 decoder element implementation on top of `GstH264Decoder` + `GstVaBaseDec`.
- **Important symbols/config:** H264->VA parameter translation (`_fill_vaapi_pic`, `_fill_ref_pic_list`, `_fill_pred_weight_table`), decode callbacks (`new_sequence`, `start_picture`, `decode_slice`, `end_picture`, `output_picture`), profile/RT-format selection (`_get_profile`, `_get_rtformat`), sink caps completion with synthetic profiles.
- **Dependencies:** GStreamer codecparser/h264 decoder framework, VA decode picture/buffer helpers, VA profile/caps helpers.
- **Integration role:** Converts parser/DPB state into VA parameter/slice buffers, drives decode submission, and negotiates output format/interlace/cropping with base decoder.
- **Risks:** Profile support is selective (many mappings intentionally absent/commented); 4:4:4 scaling-list limitations are explicitly noted; negotiation changes on SPS/interlace/crop updates must stay consistent with downstream caps/allocation; class-data leak flags are intentionally set for uninstantiated types.
- **Study notes:** Focus on `new_sequence` (state/negotiation policy) and `start_picture` (param packing) to understand decode correctness and renegotiation behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvah264dec.h`
- **Purpose:** Registration prototype for VA H.264 decoder element.
- **Important symbols/config:** `gst_va_h264_dec_register(plugin, device, sink_caps, src_caps, rank)`.
- **Dependencies:** `GstVaDevice`, `GstCaps`.
- **Integration role:** Plugin init uses this to register per-device/per-capability decoder factories.
- **Risks:** Header-level only; functional behavior is in `.c`.
- **Study notes:** Signature indicates registration is capability-driven (`sink_caps`/`src_caps`) rather than fixed static caps.

