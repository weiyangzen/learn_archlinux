# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/nvcuvid.h

Source group: `group-024586-d0cb8e48de5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/nvcuvid.h`

**Purpose**
- NVIDIA NVDECODE public C header that defines source/parser-side API contracts (`CUvideosource`, `CUvideoparser`) and packet/callback structures used to feed compressed video into CUDA-backed decode pipelines.

**Important symbols / configuration**
- Opaque handles and timestamp type: `CUvideosource`, `CUvideoparser`, `CUvideotimestamp`.
- Source state and packet flags: `cudaVideoState`, `CUvideopacketflags`.
- Core data contracts: `CUVIDEOFORMAT`, `CUVIDEOFORMATEX`, `CUAUDIOFORMAT`, `CUVIDSOURCEDATAPACKET`, `CUVIDPARSERPARAMS`, `CUVIDPARSERDISPINFO`.
- Callback ABI: `PFNVIDSEQUENCECALLBACK`, `PFNVIDDECODECALLBACK`, `PFNVIDDISPLAYCALLBACK`, `PFNVIDOPPOINTCALLBACK`, `PFNVIDSEIMSGCALLBACK`.
- AV1/SEI extensions: `CUVIDOPERATINGPOINTINFO`, `CUVIDSEIMESSAGEINFO`, `HEVCSEITIMECODE`.
- Platform gate: source helper APIs (`cuvidCreateVideoSource*`, etc.) are excluded on `__APPLE__`.

**Dependencies**
- Directly depends on `cuviddec.h` for CUDA/NVDEC core types (`CUresult`, `cudaVideoCodec`, `CUVIDPICPARAMS`, `CUDAAPI`).
- Assumes C ABI compatibility and exact struct layout/bitfields.

**Integration role**
- Acts as the ABI boundary between GStreamer nvcodec code and NVIDIA driver/runtime decode APIs.
- Defines how parser callbacks are invoked and how decode/display sequencing metadata is exchanged.

**Risks / gotchas**
- ABI sensitivity: reserved fields must be zeroed; bitfields and struct packing mismatches can break calls.
- Callback return semantics are strict (0/fail vs >=1/success; special meanings for sequence/op-point callbacks).
- Surface-count handling is easy to misconfigure (`min_num_decode_surfaces` vs parser/decode creation settings).
- Cross-platform divergence: helper source APIs not available on Apple.
- Feature drift risk as NVIDIA extends structs via reserved/padded unions.

**Study notes**
- Track where `CUVIDPARSERPARAMS` and `CUVIDSOURCEDATAPACKET` are filled in GStreamer nvdec path.
- Verify handling of AV1 operating point callback and SEI callback wiring in decoder modules.
- Confirm all reserved fields are explicitly initialized in caller code.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/plugin.c`

**Purpose**
- Main GStreamer nvcodec plugin entrypoint: initializes CUDA/NVENC/NVDEC runtime, discovers device capabilities, registers encoder/decoder elements, and sets up CUDA utility elements.

**Important symbols / configuration**
- Dynamic library names by OS: `CUDA_LIBNAME`, `NVCUVID_LIBNAME`, `NVENC_LIBNAME`, `NVRTC_LIBNAME`.
- Plugin lifecycle: `plugin_init()`, `plugin_deinit()`.
- Runtime compiler probe: `check_runtime_compiler()` (NVRTC load + test kernel compile).
- Device capability cache model:
  - `DeviceCachedCodecs` (UUID/LUID + decoder/encoder lists).
  - `gst_nvcodec_get_or_build_cache()` (cache validation/invalidation by CUDA API major/minor + device UUID keying).
  - serialization helpers for decoder/encoder and encoder capability fields (`GST_NV_ENCODER_DEVICE_CAPS_FIELDS` X-macro).
- Registration flow:
  - Decoder registration per codec (`gst_nv_h264_dec_register`, etc., fallback `gst_nvdec_plugin_init`).
  - Encoder registration per codec and optional Windows D3D11 path.
  - Auto-select encoder element registration from collected class data.
  - Always registers CUDA IPC + memcopy; `cudaconvert/cudascale/cudacompositor` only if NVRTC available.

**Dependencies**
- GStreamer core/plugin APIs, gst-cuda, nvcodec-specific modules (`gstnvdec`, `gstnvenc`, codec-specific files), and on Windows gst-d3d11.
- CUDA/NVENC/NVDEC loader shims (`gst_cuda_load_library`, `gst_nvenc_load_library`, `gst_cuvid_load_library`).

**Integration role**
- Central orchestrator joining low-level hardware/runtime discovery with GStreamer element registration and ranks.
- Persists probed hardware capabilities into plugin cache to reduce repeated startup probing.

**Risks / gotchas**
- Cache correctness depends on CUDA API version + UUID logic; capability changes without version change may stale-cache.
- Memory ownership complexity in cache load/save (`GList`, `GValue`, caps/class-data refs) can leak if parse failures are partial.
- Partial availability handling (NVENC present, NVDEC absent, etc.) changes which elements exist at runtime.
- Windows-specific LUID refresh per boot is handled, but cross-path consistency (CUDA vs D3D11 mode) is subtle.
- Feature gating on NVRTC means some CUDA processing elements silently disappear if runtime compiler is unavailable.

**Study notes**
- Review free/unref paths for `DeviceCachedCodecs` contents after registration to confirm no leaks.
- Inspect `gst_nvcodecutils` and per-codec `*_inspect/register` implementations for how caps/profiles/device_caps are produced.
- Validate plugin cache schema compatibility across upgrades (added/removed capability fields).

