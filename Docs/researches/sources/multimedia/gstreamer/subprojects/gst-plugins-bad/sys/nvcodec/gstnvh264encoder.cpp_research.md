# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvh264encoder.cpp

Source group: `group-024584-ef3aa6d8b504`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvencoder.cpp`
**Purpose**
- Implements `GstNvEncoder`, the abstract NVENC-backed `GstVideoEncoder` base class used by codec-specific encoders (e.g., H.264).
- Owns session lifecycle, memory interop/upload paths, encode task threading, draining/flush, and shared property/signal behavior.

**Important symbols/configuration**
- `GstNvEncoderPrivate`: central state (device/context handles, `GstNvEncObject`, pools, thread, flow state, NVENC init/config structs).
- Properties:
  - `cc-insert` (`GstNvEncoderSeiInsertMode`)
  - `extern-cuda-bufferpool` (application-provided CUDA pool)
  - `emit-frame-stats` + `frame-stats` signal (`frame-idx`, `frame-avg-qp`)
- Core vfunc flow: `open/close/stop/set_format/handle_frame/finish/flush/propose_allocation/transform_meta`.
- Device modes: CUDA, D3D11 (Windows), auto-select.
- Preset/RC/tune translation utilities: `gst_nv_encoder_preset_to_native*`, enum GTypes, caps query/merge helpers.

**Dependencies**
- GStreamer video/base/CUDA stack (`gstcuda*`, buffer pools, contexts, streams), optional GL interop, optional D3D11/D3D12 interop.
- NVENC API (`nvEncodeAPI.h`) via `GstNvEncObject` wrapper and task/resource abstractions.
- C++ threading/synchronization (`std::thread`, mutexes, atomics).

**Integration role**
- Serves as reusable backend for codec plugins; subclasses provide codec-specific configuration via class callbacks (`set_format`, `set_output_state`, `check_reconfigure`, `select_device`, etc.).
- Bridges upstream memory types (system/CUDA/GL/D3D11/D3D12) to NVENC resources and emits encoded frames downstream.

**Risks**
- Concurrency complexity: stream lock handoff + background output thread + reconfigure/drain path can deadlock/regress if callbacks block.
- Several forced synchronizations (`CuStreamSynchronize`, cross-stream sync) may hurt latency.
- Input interop fallback toggles (`gl_interop` disable on failure) can change runtime behavior mid-stream.
- `gst_nv_encoder_prepare_task_input_d3d11()` appears to `AcquireResource(mem, ...)` from original memory even after creating `upload_buffer` (likely wrong resource source when copy occurred).

**Study notes**
- Trace `gst_nv_encoder_handle_frame()` with `GstNvEncObject` task queue semantics first; it is the main control path.
- Then map per-memory upload branches (CUDA native, stream-ordered copy, GL, D3D12, D3D11).
- Preset conversion helpers are key for understanding legacy property compatibility.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvencoder.h`
**Purpose**
- Public/semi-public interface for `GstNvEncoder` base type and NVENC-related enums/structs used by codec-specific encoders.

**Important symbols/configuration**
- Type/enums: preset, RC mode, SEI insert mode, multipass, tune, device mode, reconfigure type.
- Config/data carriers:
  - `GstNvEncoderPresetOptions` and native-mapped variant.
  - `GstNvEncoderDeviceCaps` (capability bitmap/value aggregate from NVENC caps API).
  - `GstNvEncoderClassData` (caps, device identity, format/profile lists, auto-select lists).
- Class virtuals in `GstNvEncoderClass` define subclass contract (`set_format`, `set_output_state`, etc.).
- Helpers: preset conversion, device-cap querying/merging, error wrapper macro `gst_nv_enc_result`.

**Dependencies**
- GStreamer core/video/CUDA, optional D3D11/D3D12/GL headers, NVENC/CUVID headers.

**Integration role**
- Shared contract between generic encoder backend and concrete codec encoders (`nvh264enc`, likely others like HEVC/AV1 in adjacent files).

**Risks**
- Capability struct is broad and manually maintained; mismatch with NVENC SDK evolution can silently mis-gate features.

**Study notes**
- Read this header before codec-specific encoders; it explains which decisions happen in base vs subclass.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvh264dec.cpp`
**Purpose**
- Implements `nvh264dec`/`nvh264sldec`: H.264 hardware decoder using NVDEC through `GstNvDecoder`, integrated with `GstH264Decoder` parser/DPB framework.

**Important symbols/configuration**
- `GstNvH264Dec`: owns NVDEC wrapper, CUVID picture params, bitstream assembly buffers, slice offsets, sequence state.
- Exposed properties:
  - `cuda-device-id` (read-only)
  - `num-output-surfaces`
  - `init-max-width`, `init-max-height`
  - `max-display-delay`
- H264 decoder callbacks:
  - `new_sequence` handles SPS-driven reconfigure and output format selection (`NV12`/`P010_10LE`, 4:2:0 only).
  - `start_picture/decode_slice/end_picture` fill `CUVIDPICPARAMS` and submit decode.
  - DPB translation logic populates `CUVIDH264DPBENTRY`.

**Dependencies**
- `GstH264Decoder` and codec parser structures (`SPS/PPS/slices/DPB`), `GstNvDecoder` abstraction, CUVID/NVDEC types.
- GStreamer negotiation/allocation/query/event paths.

**Integration role**
- Codec adapter layer between parsed H.264 bitstream semantics and NVDEC hardware submission.
- Delegates device/memory/context negotiations to `GstNvDecoder`.

**Risks**
- Supports only 4:2:0 decode outputs in current logic; non-4:2:0 streams become negotiation failures.
- Manual bitstream/slice buffer growth and per-frame offset handling are error-prone under malformed streams.
- Reconfigure behavior depends on SPS changes and `max_dpb_size`; corner cases may trigger renegotiation churn.

**Study notes**
- Follow frame lifecycle in order: `new_sequence` → `new_picture` → `start_picture` → repeated `decode_slice` → `end_picture` → `output_picture`.
- Compare CUVID param filling against H.264 spec fields when debugging decode artifacts.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvh264dec.h`
**Purpose**
- Minimal registration header for H.264 NVDEC element type creation per device.

**Important symbols/configuration**
- `gst_nv_h264_dec_register(plugin, device_id, adapter_luid, rank, sink_caps, src_caps)`.

**Dependencies**
- GStreamer plugin/type system and caps objects.

**Integration role**
- Used by plugin init/discovery code to register one or more device-specific decoder element factories.

**Risks**
- None in file itself; behavior risk is in caller-provided caps/device metadata correctness.

**Study notes**
- Treat as glue API; main logic is entirely in `.cpp`.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvh264encoder.cpp`
**Purpose**
- Implements NVENC H.264 encoders for CUDA mode (`nvh264enc`), D3D11 mode (`nvd3d11h264enc`, Windows), and auto-GPU mode (`nvautogpuh264enc`).

**Important symbols/configuration**
- `GstNvH264Encoder`: subclass state for runtime properties, parser/SEI insertion, reconfigure flags.
- Rich property surface: preset/tune/multipass, GOP/B-frames, RC/QP/bitrate/lookahead/AQ, zero-latency, CABAC, AUD, SPS/PPS repeat, slices, device selectors.
- Subclass callbacks wired into `GstNvEncoder`:
  - `set_format` maps properties + downstream profile/caps to NVENC init/config.
  - `set_output_state` builds output caps + codec_data and tags.
  - `create_output_buffer` converts Annex B ↔ AVC packetization and inserts HDR-related SEI on IDR.
  - `check_reconfigure` chooses bitrate-only vs full session reconfigure.
  - `select_device` for auto mode based on incoming memory.
- Capability discovery/registration:
  - Per-device class-data creation from NVENC queried formats/profiles/caps.
  - Registration helpers for CUDA, D3D11, and merged auto-select factory.

**Dependencies**
- Base `GstNvEncoder`, NVENC API calls, H.264 parser/utils (`gsth264parser`, `codec-utils`), GStreamer caps/type/plugin APIs.
- Optional Windows D3D11 path.

**Integration role**
- Concrete H.264 policy layer over generic NVENC backend: translates user-facing properties and downstream constraints into NVENC session behavior.

**Risks**
- Likely bug: in max-QP setup, `rc_params->maxQP.*` uses `self->qp_min` when `qp_max >= 0`; should likely use `self->qp_max`.
- Likely bug: D3D11 auto-select loop compares against `klass->cuda_device_id_size` instead of `adapter_luid_size`.
- Runtime property mutation uses flags + locks; reconfigure granularity may still force full drains often.
- Profile/format negotiation is strict; unsupported downstream profile can fail setup even if encoder could produce alternate stream.

**Study notes**
- Start with `gst_nv_h264_encoder_set_format()`; it is the central policy function.
- Then review class-data inspection/registration to understand why property availability is conditional per device caps.
- Track `packetized` path carefully (`avc` vs `byte-stream`) since it affects codec_data and SEI insertion functions.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvh264encoder.h`
**Purpose**
- Declares H.264 encoder inspection/registration entry points across device modes.

**Important symbols/configuration**
- `gst_nv_h264_encoder_inspect`
- `gst_nv_h264_encoder_register`
- `gst_nv_h264_encoder_register_d3d11` (Windows)
- `gst_nv_h264_encoder_register_auto_select`

**Dependencies**
- `gstnvencoder.h` shared base types and class data.

**Integration role**
- Public module interface used by nvcodec plugin init to expose one or multiple H.264 encoder factories.

**Risks**
- None intrinsic; correctness depends on caller ordering/refcount handling of returned `GstNvEncoderClassData`.

**Study notes**
- Pair with `.cpp` registration functions to understand rank adjustments and multi-device factory naming.

