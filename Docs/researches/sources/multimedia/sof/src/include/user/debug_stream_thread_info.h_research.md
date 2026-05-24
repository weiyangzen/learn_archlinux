# Research: sources/multimedia/sof/src/include/user/debug_stream_thread_info.h

Source group: `group-025903-b214e9abc824`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/include/user/abi_dbg.h`
- **Purpose**: Defines the user-space ABI version for SOF debug interfaces.
- **Important symbols/config**: `SOF_ABI_DBG_MAJOR/MINOR/PATCH` = `5.3.0`; `SOF_ABI_DBG_VERSION` via `SOF_ABI_VER(...)`.
- **Dependencies**: `<kernel/abi.h>` for ABI version macro composition.
- **Integration role**: Version gate between firmware/debug producers and host-side consumers.
- **Risks**: Any struct/protocol change without version bump can silently break tooling compatibility.
- **Study notes**: Compare against other `abi_*` headers to understand SOF’s ABI compatibility policy.

### `sources/multimedia/sof/src/include/user/audio_feature.h`
- **Purpose**: Generic container for exported audio feature payloads.
- **Important symbols/config**: `enum sof_audio_feature_type` (`MFCC`, `SOUND_DOSE_MEL`); `struct sof_audio_feature` with timestamp, feature count, `data_size`, flexible `data[]`.
- **Dependencies**: Uses fixed-width integer types and `size_t` (type visibility depends on includer/toolchain headers).
- **Integration role**: Shared envelope for feature-producing DSP modules and host parsers.
- **Risks**: `__attribute__((packed))` + `size_t` can create cross-arch ABI ambiguity (32/64-bit host differences). Parsing must trust `data_size` carefully.
- **Study notes**: Verify whether SOF constrains `size_t` width in UAPI context; if not, this is a portability hot spot.

### `sources/multimedia/sof/src/include/user/debug_stream.h`
- **Purpose**: Core wire format for real-time debug stream records.
- **Important symbols/config**: `DEBUG_STREAM_IDENTIFIER`; `debug_stream_hdr`; `debug_stream_record {id, seqno, size_words, data[]}`; record IDs (`UNINITIALIZED`, `THREAD_INFO`, `TEXT_MSG`).
- **Dependencies**: None beyond integer types/packing conventions.
- **Integration role**: Base protocol reused by transport-specific layers and record-specific payload types.
- **Risks**: Record size is in words, not bytes; consumers must enforce alignment and bounds to avoid desync.
- **Study notes**: Track how `seqno` is used for loss/overrun detection in host decoders.

### `sources/multimedia/sof/src/include/user/debug_stream_slot.h`
- **Purpose**: Describes debug-stream transport over a debug window memory slot (shared memory ring buffers).
- **Important symbols/config**: `debug_stream_section_descriptor`; `debug_stream_slot_hdr`; per-core `debug_stream_circular_buf {next_seqno, w_ptr, data[]}`; API `debug_stream_slot_send_record(...)`.
- **Dependencies**: Includes `<user/debug_stream.h>`, `<stdint.h>`; relies on `CONFIG_DCACHE_LINE_SIZE` and error codes (`-ENODEV`, `-ENOMEM`) from broader build.
- **Integration role**: Bridges abstract debug records to per-core shared-memory circular buffers.
- **Risks**: Cache-line alignment and producer/consumer ordering are critical; partial-write handling and wrap logic can corrupt parsing if violated.
- **Study notes**: Read implementation to confirm memory barriers and “write record then advance `w_ptr`” ordering guarantees.

### `sources/multimedia/sof/src/include/user/debug_stream_text_msg.h`
- **Purpose**: Text-message record type and send helpers for debug stream.
- **Important symbols/config**: `struct debug_stream_text_msg { debug_stream_record hdr; char msg[]; }`; `ds_msg(...)`, `ds_vamsg(...)`; feature tied to `CONFIG_SOF_DEBUG_STREAM_TEXT_MSG`.
- **Dependencies**: `<user/debug_stream_slot.h>`, `<stdarg.h>`.
- **Integration role**: Convenience layer for printf-style messages over debug stream transport.
- **Risks**: Variadic formatting + bounded record space can truncate or overflow if implementation lacks strict checks.
- **Study notes**: Inspect formatter limits and whether NUL termination is guaranteed in payload.

### `sources/multimedia/sof/src/include/user/debug_stream_thread_info.h`
- **Purpose**: Defines thread/cpu-load telemetry record payload schema.
- **Important symbols/config**: `thread_info_record_hdr` with `load` and `thread_count`; per-thread `thread_info {stack_usage, cpu_usage, name_len, name[]}`.
- **Dependencies**: `<user/debug_stream_slot.h>`.
- **Integration role**: Structured introspection record for host debugging/monitoring tools.
- **Risks**: Variable-length names require strict length validation; fixed-point U(0,8) interpretation must match host decoder.
- **Study notes**: Confirm endian assumptions and how host reconstructs arrays from packed variable-length entries.

### `sources/multimedia/sof/src/include/user/eq.h`
- **Purpose**: User ABI for FIR/IIR EQ configuration blobs.
- **Important symbols/config**: FIR/IIR size limits, max responses, packed structs (`sof_eq_fir_config`, `sof_eq_iir_config`, `sof_eq_iir_header`, `sof_eq_iir_biquad`), helper macros `SOF_EQ_IIR_NHEADER/NBIQUAD`.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Canonical blob layout for EQ coefficient/control delivery to DSP components.
- **Risks**: Many implicit constraints (even channel count, FIR length multiple of 4, Q-format correctness). Invalid blobs can cause init failure or bad audio.
- **Study notes**: Build a parser checklist from comments; pay attention to sign/scale in Q formats (`Q1.15`, `Q2.30`, `Q2.14`).

### `sources/multimedia/sof/src/include/user/fir.h`
- **Purpose**: ABI for generic FIR coefficient block.
- **Important symbols/config**: `SOF_FIR_MAX_LENGTH`; `sof_fir_coef_data {length, out_shift, reserved[4], coef[]}`; `SOF_FIR_COEF_NHEADER`.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Reusable FIR payload format likely used by multiple components.
- **Risks**: Incorrect `length`/payload sizing can break blob parsing; shift interpretation affects headroom/clipping.
- **Study notes**: Check where `SOF_FIR_COEF_NHEADER` is consumed to validate expected element units (`int16_t` words).

### `sources/multimedia/sof/src/include/user/igo_nr.h`
- **Purpose**: ABI for Intelligo noise-reduction parameters/config.
- **Important symbols/config**: `struct IGO_PARAMS` (version + mode/AGC/NR knobs); `sof_igo_nr_config` adds `active_channel_idx` and extra `data[]`.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Vendor-specific NR tuning/config blob handed to DSP processing block.
- **Risks**: Opaque vendor fields reduce self-descriptiveness; wrong version/field semantics may fail silently.
- **Study notes**: Identify expected `igo_params_ver` values and how trailing `data[]` is interpreted by runtime.

### `sources/multimedia/sof/src/include/user/kpb.h`
- **Purpose**: Configuration for KPB (keyword/pipeline buffering) component.
- **Important symbols/config**: `sof_kpb_config {size, caps, channels, history_depth, sampling_freq, sampling_width}`.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Defines memory/capture buffering behavior prior to trigger/keyword events.
- **Risks**: Misconfigured history depth or sample format can cause memory pressure or unusable buffered data.
- **Study notes**: Map `caps` to `SOF_MEM_CAPS_` definitions to understand memory placement constraints.

### `sources/multimedia/sof/src/include/user/mfcc.h`
- **Purpose**: Rich ABI for MFCC extraction configuration.
- **Important symbols/config**: Window/pad/log/norm/DCT enums; `sof_mfcc_config` with many DSP parameters (frame sizes, mel bins, Q-format coefficients, compatibility flags).
- **Dependencies**: `<stdbool.h>`, `<stdint.h>`; macro `Q_CONVERT_FLOAT` expected from broader build headers.
- **Integration role**: Controls feature extraction pipeline used by speech/ML preprocessing.
- **Risks**: High parameter coupling; wrong Q-format or unsupported flag combo can produce degraded/incompatible features. Packed bool layout must match compiler ABI assumptions.
- **Study notes**: Validate “must be” flags (`dct`, `htk_compat`, `round_to_power_of_two`, `snip_edges`, etc.) against implementation defaults.

### `sources/multimedia/sof/src/include/user/rtnr.h`
- **Purpose**: ABI for Realtek RTNR configuration.
- **Important symbols/config**: `SOF_RTNR_MAX_SIZE`; `sof_rtnr_params {enabled, sample_rate, reserved}`; `sof_rtnr_config {size, reserved[4], params}`.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Compact on/off + rate control interface for RTNR component.
- **Risks**: Limited fields imply hidden defaults elsewhere; alignment/packing attributes require consistent toolchain behavior.
- **Study notes**: Check valid sample rates and whether `size` is enforced during IPC/blob parsing.

### `sources/multimedia/sof/src/include/user/selector.h`
- **Purpose**: Configuration for selector component (channel selection/passthrough behavior).
- **Important symbols/config**: `sof_sel_config` with input/output channel counts and `sel_channel`.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Route/choose channels in pipeline topology.
- **Risks**: Acceptable values are constrained by comments (0/2/4 in, 0/1/2/4 out); invalid combos may misroute audio.
- **Study notes**: Verify runtime validation and exact semantics of variable (`0`) channel mode.

### `sources/multimedia/sof/src/include/user/smart_amp.h`
- **Purpose**: ABI for smart amplifier component configuration.
- **Important symbols/config**: `sof_smart_amp_config {size, feedback_channels, source_ch_map[], feedback_ch_map[]}`.
- **Dependencies**: `<stdint.h>`; `PLATFORM_MAX_CHANNELS` must be defined externally.
- **Integration role**: Describes source/feedback channel mapping for closed-loop smart amp processing.
- **Risks**: Channel-map arrays depend on platform constant; map inconsistencies can break feedback pairing.
- **Study notes**: Trace `PLATFORM_MAX_CHANNELS` and expected map value conventions (`-1` invalid? index domain?).

### `sources/multimedia/sof/src/include/user/sound_dose.h`
- **Purpose**: ABI for sound-dose controls and exported dose/loudness metrics.
- **Important symbols/config**: Param IDs (`SETUP/VOLUME/GAIN/PAYLOAD`); dB range macros; structs `sof_sound_dose`, `sound_dose_setup_config`, `sound_dose_volume_config`, `sound_dose_gain_config`.
- **Dependencies**: `<kernel/abi.h>`, `<kernel/header.h>`, `<user/audio_feature.h>`.
- **Integration role**: Enables host control of calibration/gain and retrieval of MEL/DBFS-based safety metrics.
- **Risks**: Fixed-point dB x100 fields need strict range validation to avoid invalid safety behavior.
- **Study notes**: Confirm how `SOF_AUDIO_FEATURE_SOUND_DOSE_MEL` payload maps to `sof_sound_dose` records in IPC/pathways.

### `sources/multimedia/sof/src/include/user/tone.h`
- **Purpose**: Defines index constants for tone-generator parameter vector.
- **Important symbols/config**: `SOF_TONE_IDX_*` for frequency/amplitude multipliers, length/period/repeats, linear ramp.
- **Dependencies**: None.
- **Integration role**: Shared positional contract for control arrays.
- **Risks**: Pure index-based ABI is brittle if producer/consumer disagree on ordering.
- **Study notes**: Locate the corresponding array/IPC structure using these indexes to document units and value ranges.

### `sources/multimedia/sof/src/include/user/trace.h`
- **Purpose**: User-facing trace/logging constants and log entry header format.
- **Important symbols/config**: Log enable/disable and level constants; `TRACE_ID_LENGTH=12`; packed `log_entry_header` with bitfields `id_0/id_1/core_id`, timestamp, ELF log entry address.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Base metadata for decoding firmware trace events on host.
- **Risks**: Bitfield layout can be compiler/endian sensitive; host decoder must match exact packing/order.
- **Study notes**: Verify whether ABI documents bitfield ordering assumptions; if not, this is a compatibility risk across toolchains/architectures.

