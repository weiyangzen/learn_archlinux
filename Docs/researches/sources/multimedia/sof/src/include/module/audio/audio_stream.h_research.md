# Research: sources/multimedia/sof/src/include/module/audio/audio_stream.h

Source group: `group-025859-26e050e9b5fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/include/module/audio/audio_stream.h`
- **Purpose**: Defines shared stream metadata (`sof_audio_stream_params`) and lifecycle state (`sof_audio_buffer_state`) used by source/sink interfaces and stream backends.
- **Important symbols/configuration**:
  - `enum sof_audio_buffer_state`: `INITIAL`, `READY`, `END_OF_STREAM`, `END_OF_STREAM_FLUSH`.
  - `struct sof_audio_stream_params`:
    - Identity/routing: `id`, `pipeline_id`.
    - Format/rate: `frame_fmt`, `valid_sample_fmt`, `rate`, `channels`, `buffer_fmt`.
    - Alignment controls: `align_frame_cnt`, `align_shift_idx` (for aligned frame availability/free-space math).
    - Flow policy: `overrun_permitted`, `underrun_permitted`.
    - Topology: `chmap[SOF_IPC_MAX_CHANNELS]`.
    - Runtime state: `state`.
- **Dependencies**: `../ipc/stream.h` for `enum sof_ipc_frame`, `SOF_IPC_MAX_CHANNELS`, and buffer-format-related IPC types.
- **Integration role**: Core contract object shared across sink/source APIs and implementations (audio_stream, DP queue, hardware-facing components).
- **Risks**:
  - Alignment fields are easy to misuse; incorrect setup can break copy cadence or produce zero effective transfer.
  - `state` transitions are not enforced here; correctness depends on implementation discipline.
- **Study notes**:
  - Track where `align_frame_cnt/align_shift_idx` are computed and consumed.
  - Verify who owns and mutates `sof_audio_stream_params` in runtime paths.

---

### `sources/multimedia/sof/src/include/module/audio/format.h`
- **Purpose**: Inline helpers for sample/frame size derivation from IPC frame format.
- **Important symbols/configuration**:
  - `get_sample_bytes(fmt)`: maps known formats (`S16`, `S24_3LE`, `U8/A_LAW/MU_LAW`) to bytes; defaults to `4`.
  - `get_sample_bitdepth(fmt)`: maps to bit depth; defaults to `32`.
  - `get_frame_bytes(fmt, channels)`: `sample_bytes * channels`.
- **Dependencies**: `../ipc/stream.h` for `enum sof_ipc_frame`.
- **Integration role**: Fundamental utility used by stream/source/sink logic for buffer math and frame-count conversions.
- **Risks**:
  - Default branches silently assume 32-bit/4-byte samples for unknown formats.
  - Distinction between packed (`S24_3LE`) and 4-byte (`S24_4LE`) matters for byte math.
- **Study notes**:
  - Confirm all active frame formats in pipeline are explicitly handled to avoid default-path surprises.

---

### `sources/multimedia/sof/src/include/module/audio/sink_api.h`
- **Purpose**: Abstract write-side API for audio consumers (“sinks”), with pluggable ops for diverse backends.
- **Important symbols/configuration**:
  - `struct sink_ops`: required `get_free_size/get_buffer/commit_buffer/get_lft`; optional hooks for format updates, IPC params, alignment constants, bind/unbind.
  - `struct sof_sink`: runtime API object (`ops`, requested fragment size, processed counter, module OBS via `min_free_space`, bound module pointer, shared `audio_stream_params`).
  - Public API:
    - Capacity/data path: `sink_get_free_size`, `sink_get_buffer*`, `sink_commit_buffer`, `sink_get_free_frames`.
    - Format/params: `sink_set_*`, `sink_set_params`, `sink_set_alignment_constants`.
    - Binding/lifecycle: `sink_bind`, `sink_unbind`, `sink_get_bound_module`, `sink_get_last_feeding_time`.
- **Dependencies**: `audio_stream.h`, `format.h`, IPC stream params, processing module type.
- **Integration role**: Producer-facing side of module processing; bridges module copy loops to concrete sink implementations (ring buffer, device, null sink, etc.).
- **Risks**:
  - Contract depends on strict `get_buffer`→write→`commit_buffer` sequencing.
  - `sink_set_params` is declared twice in this header (maintenance/readability risk).
  - Optional hooks mean behavior differs by backend; callers must tolerate partial feature support.
- **Study notes**:
  - Review `sink_api.c` for enforcement of `requested_write_frag_size` and commit clamping behavior.
  - Check how `min_free_space` (OBS) is set from bind IPC and used in scheduling decisions.

---

### `sources/multimedia/sof/src/include/module/audio/source_api.h`
- **Purpose**: Abstract read-side API for audio producers (“sources”), mirroring sink concepts for data acquisition.
- **Important symbols/configuration**:
  - `struct source_ops`: required `get_data_available/get_data/release_data`; optional format/IPC/alignment/bind hooks.
  - `struct sof_source`: runtime object (`requested_read_frag_size`, processed counter, module IBS via `min_available`, bound module, shared `audio_stream_params`).
  - Public API:
    - Read path: `source_get_data_available`, `source_get_data*`, `source_release_data`, `source_get_data_frames_available`.
    - Metadata access: format/rate/channels/buffer fmt/id/pipeline/state getters.
    - Binding/lifecycle: `source_bind`, `source_unbind`, `source_get_bound_module`.
- **Dependencies**: `audio_stream.h`, `format.h`, IPC stream params, processing module type.
- **Integration role**: Consumer-facing side of module processing; standardizes data pull from backends like DMIC or ring buffers.
- **Risks**:
  - Caller must handle circular-buffer wrap correctly from returned `(data_ptr, buffer_start, buffer_size)`.
  - Correctness depends on `get_data`→process→`release_data` discipline; over/under-release handling is implementation-defined in `.c`.
  - API comments indicate mutable buffer-start semantics between calls; stale pointer assumptions are dangerous.
- **Study notes**:
  - Inspect `source_api.c` for read-fragment accounting and max-release clamping.
  - Compare source/sink alignment-constant handling for symmetry and edge-case differences.

