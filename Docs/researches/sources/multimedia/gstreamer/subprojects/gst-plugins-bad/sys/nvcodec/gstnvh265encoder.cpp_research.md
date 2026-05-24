# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvh265encoder.cpp

Source group: `group-024585-5823a0574005`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvh265dec.cpp`
- **Purpose:** Implements `nvh265dec`/`nvh265sldec`, a `GstH265Decoder` subclass that feeds parsed H.265 slices into NVDEC (`gst_nv_decoder_*`) and outputs GPU/system-memory raw video.
- **Key symbols/config:** `GstNvH265Dec` state (bitstream staging buffer, slice offsets, SPS-derived format fields), properties (`num-output-surfaces`, `init-max-width/height`, `max-display-delay`), and SPS/PPS-to-`CUVIDHEVCPICPARAMS` mapping helpers.
- **Dependencies:** GStreamer codec base (`GstH265Decoder`), NV codec bridge (`gstnvdecoder.h`), CUDA/NVDEC structs (`CUVIDPICPARAMS`), video color utilities.
- **Integration role:** Handles negotiation/allocation/query forwarding via `gst_nv_decoder_*`, dynamic reconfigure on sequence changes, and per-picture decode submission (`start_picture`/`decode_slice`/`end_picture`).
- **Risks/study notes:** Large manual field-copy surface (SPS/PPS/refs/scaling lists) is brittle; bounds checks exist for some arrays but correctness depends on parser assumptions. Interlace warning path indicates partial support. Bitstream/slice buffers are manual realloc paths worth stress-testing under malformed streams.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvh265dec.h`
- **Purpose:** Public registration API for the H.265 NVDEC element.
- **Key symbols/config:** `gst_nv_h265_dec_register(plugin, device_id, adapter_luid, rank, sink_caps, src_caps)`.
- **Dependencies:** `gst/gst.h`, `gst/codecs/gsth265decoder.h`.
- **Integration role:** Called by plugin init/inspection code to register per-device element types.
- **Risks/study notes:** Minimal header; behavior complexity is entirely in `.cpp`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvh265encoder.cpp`
- **Purpose:** Implements NVENC-based H.265 encoders (CUDA, D3D11, and auto-GPU-select variants) as `GstNvEncoder` subclasses.
- **Key symbols/config:** Extensive property model (preset/tune/multipass, GOP/B-frames, RC/QP/bitrate/AQ, AUD, slice count); reconfigure flags (`init_param_updated`, `rc_param_updated`, `bitrate_updated`); stream-format handling (`byte-stream`/`hvc1`/`hev1`); caps/profile filtering logic.
- **Dependencies:** NVENC API (`NvEnc*`), `gstnvencoder` base, H.265 parser/SEI helpers, pbutils profile parsing, CUDA/D3D11 memory interop.
- **Integration role:** Negotiates downstream constraints, configures NVENC session, generates codec_data for packetized formats, creates output buffers and optional HDR SEI insertion, handles runtime device selection in auto mode.
- **Risks/study notes:**  
  - Likely bug: in max-QP block, `maxQP.*` is assigned from `self->qp_min` when `qp_max >= 0`.  
  - Potential property-notify mismatch: code notifies `"b-frames"` while installed property is `"bframes"`.  
  - Auto-select D3D11 validation loop uses `cuda_device_id_size` while checking `adapter_luid_list`.  
  - Dynamic RC updates are explicitly not well tested (comment), so runtime property changes may require cautious validation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvh265encoder.h`
- **Purpose:** Declares inspect/register entry points for H.265 NVENC elements.
- **Key symbols/config:** `gst_nv_h265_encoder_inspect`, `gst_nv_h265_encoder_register`, Windows-only `..._register_d3d11`, and `..._register_auto_select`.
- **Dependencies:** `gstnvencoder.h` types (`GstNvEncoderClassData`, device objects).
- **Integration role:** Bridge between device discovery and concrete element registration.
- **Risks/study notes:** API is registration-focused; runtime behavior is in implementation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvjpegenc.cpp`
- **Purpose:** Implements `nvjpegenc`, a JPEG encoder using NVIDIA nvJPEG with optional CUDA kernel preprocessing (notably NV12 conversion path).
- **Key symbols/config:** Dynamic nvJPEG loader (`GModule` + vtable), `GstNvJpegEncPrivate` session/context/stream state, quality property with live update flag, optional NVRTC/PTX/CUBIN kernel cache tables, auto-GPU mode.
- **Dependencies:** GStreamer video encoder base, gst-cuda APIs, CUDA driver API, runtime-loaded nvJPEG symbols, embedded CUDA kernel source (`kernel/gstnvjpegenc.cu`).
- **Integration role:** Negotiates input memory types, uploads/converts to CUDA buffers if needed, invokes nvJPEG encode, retrieves bitstream, and registers per-device/autogpu element variants.
- **Risks/study notes:** Dynamic symbol loading and runtime JIT/module loading add failure modes; stream-ordered alloc path requires sync discipline; auto-GPU mode reinitializes context/session based on first frame memory type, so mixed-memory upstream scenarios are critical test targets.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvjpegenc.h`
- **Purpose:** Declares JPEG encoder registration function.
- **Key symbols/config:** `gst_nv_jpeg_enc_register(plugin, cuda_device_id, rank, have_nvrtc, auto_gpu)`.
- **Dependencies:** `gst/cuda/gstcuda.h`.
- **Integration role:** Used by plugin init to register standard and auto-GPU JPEG encoders.
- **Risks/study notes:** Name in header uses `auto_gpu`, implementation field uses `autogpu`; semantically aligned but worth consistency checks.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvvp8dec.cpp`
- **Purpose:** Implements NVDEC-backed VP8 decoder as `GstVp8Decoder` subclass.
- **Key symbols/config:** `GstNvVp8Dec` with decoder handle + `CUVIDPICPARAMS`; configurable output surface count, init max dimensions, display delay; VP8 reference index mapping (`AltRef/Golden/Last`).
- **Dependencies:** `gstnvdecoder` abstraction, GStreamer VP8 decoder/parser structures, CUDA NVDEC pic params.
- **Integration role:** Converts VP8 parser/frame-header state into NVDEC VP8 params, handles reconfiguration on resolution change, and delegates output/memory negotiation to common NV decoder layer.
- **Risks/study notes:** Single-slice assumption (`nNumSlices = 1`) matches VP8 framing model but still sensitive to parser integrity; reference-surface lookup failures are hard decode errors.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvvp8dec.h`
- **Purpose:** Declares VP8 decoder registration function.
- **Key symbols/config:** `gst_nv_vp8_dec_register(...)`.
- **Dependencies:** `gst/codecs/gstvp8decoder.h`.
- **Integration role:** Plugin-side type/feature registration hook.
- **Risks/study notes:** Thin API surface.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvvp9dec.cpp`
- **Purpose:** Implements NVDEC-backed VP9 decoder as `GstVp9Decoder` subclass with profile-aware output format selection.
- **Key symbols/config:** Profile handling (`0 -> NV12`, `2 -> P010/P012`), frame-header-to-`CUVIDVP9PICPARAMS` mapping, duplicate-picture support carrying NVDEC surface refs, non-keyframe format-change support disabled.
- **Dependencies:** GStreamer VP9 decoder/parser/DPB structures, `gstnvdecoder`, CUDA NVDEC VP9 params.
- **Integration role:** Bridges parsed VP9 syntax and DPB refs into NVDEC submission, integrates with shared negotiation/allocation/query paths.
- **Risks/study notes:** Very dense param mapping with many memcpy/static asserts; correctness relies on structural parity between GStreamer VP9 structs and NVDEC fields. Only profiles 0/2 are accepted, so unsupported profile handling is explicit negotiation failure.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvvp9dec.h`
- **Purpose:** Declares VP9 decoder registration function.
- **Key symbols/config:** `gst_nv_vp9_dec_register(...)`.
- **Dependencies:** `gst/codecs/gstvp9decoder.h`.
- **Integration role:** Entry point for per-device VP9 decoder element registration.
- **Risks/study notes:** Minimal header; operational complexity is in `.cpp`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/meson.build`
- **Purpose:** Build orchestration for `gstnvcodec` plugin, including source selection, platform conditionals, dependency gates, and install/dev env setup.
- **Key symbols/config:** Source groups (`nvcodec_sources`, `nvcodec_dgpu_sources`, platform-specific lists), compile defs (`HAVE_NVCODEC_DGPU`, `HAVE_GST_D3D12`, `HAVE_CUDA_GST_GL`, `NVCODEC_CUDA_PRECOMPILED`), options (`nvcodec`, `nvcodec-cuda-precompile`), dependency checks (`gstcuda`, `gio-unix`, D3D12 headers).
- **Dependencies:** Meson options/deps for GStreamer core/video/pbutils/gl/codecs/cuda, optional D3D11/D3D12, optional nvcc for kernel precompile.
- **Integration role:** Determines whether discrete-GPU codec files (including H265/VP8/VP9/JPEG files above) are compiled, and configures plugin library + preset installation.
- **Risks/study notes:** Feature matrix is heavily conditional (OS, nvbuf presence, optional deps); build/runtime capability mismatches are most likely around cross-platform memory-feature paths and optional precompiled kernel flow.

