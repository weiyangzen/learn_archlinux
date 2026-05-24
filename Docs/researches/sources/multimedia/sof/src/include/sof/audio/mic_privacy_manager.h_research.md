# Research: sources/multimedia/sof/src/include/sof/audio/mic_privacy_manager.h

Source group: `group-025866-da82af30cd84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/include/sof/audio/audio_buffer.h`
- **Purpose:** Defines `sof_audio_buffer` as a polymorphic base for buffer implementations (legacy `comp_buffer` and newer `ring_buffer`) with unified source/sink APIs.
- **Important symbols/config:** `BUFFER_TYPE_*`; `struct audio_buffer_ops` (`free` mandatory, others optional); `audio_buffer_init/free/reset`; state helpers (`audio_buffer_set_state`, `set_eos`, hw params helpers); `CONFIG_PIPELINE_2_0` secondary-buffer bridge (`attach/sync`).
- **Dependencies:** `sink_api.h`, `source_api.h`, IPC topology/stream params, coherent/common infra.
- **Integration role:** Core adapter between old pipeline buffer model and source/sink abstraction; also supports temporary hybrid buffering in pipeline 2.0 transition.
- **Risks:** `container_of` helpers are unsafe if passed non-audio-buffer sink/source; secondary buffer recursion and periodic sync are correctness-critical; shared stream param pointer must stay coherent across users/cores.
- **Study notes:** Read implementation of wrapper callbacks (`audio_buffer_*_set_ipc_params` etc.) and secondary sync path to understand data-movement cadence and state propagation.

## `sources/multimedia/sof/src/include/sof/audio/audio_stream.h`
- **Purpose:** Circular audio buffer API with format-aware helpers for bytes/samples/frames and producer-consumer pointer accounting.
- **Important symbols/config:** `struct audio_stream` (`avail/free/r_ptr/w_ptr/runtime_stream_params`); wrap/rewind helpers; `audio_stream_produce/consume/reset`; alignment API (`audio_stream_set_align`, `*_aligned`); underrun/overrun-permitted semantics; format conversion mapping helper `audio_stream_fmt_conversion`.
- **Dependencies:** format helpers (`get_frame_bytes/get_sample_bytes`), cache ops, DMA status (Zephyr), IPC stream/base config enums.
- **Integration role:** Fundamental data plane primitive used by `comp_buffer`, converters, and copy paths in most components.
- **Risks:** Pointer math/wrap assumptions are strict; incorrect `end_addr` or frame format/channels causes silent corruption; underrun/overrun-permitted modes intentionally alter “empty/full” interpretation and can mask XRUN-like conditions.
- **Study notes:** Track invariants after every produce/consume; review alignment recalculation and where `align_frame_cnt` is consumed by components.

## `sources/multimedia/sof/src/include/sof/audio/buffer.h`
- **Purpose:** Legacy pipeline-1.0 component buffer type `comp_buffer`, embedding `sof_audio_buffer` + `audio_stream` plus graph linkage.
- **Important symbols/config:** trace macros `buf_*`; `comp_buffer` fields (`source/sink`, lists, flags/core); alloc APIs (`buffer_alloc*`, `buffer_new`, `buffer_set_size*`); produce/consume update hooks; param helpers; list attach/detach.
- **Dependencies:** `audio_stream.h`, `audio_buffer.h`, `pipeline.h`, list/coherent/cache/trace infrastructure.
- **Integration role:** Concrete connector between components in legacy graph; bridges to source/sink via wrapper accessors.
- **Risks:** Transitional layer (“legacy wrappers”) can hide API ownership; shared-buffer cache maintenance only under `CONFIG_INCOHERENT`; list-head assumptions in attach/detach require caller discipline.
- **Study notes:** Pair this header with buffer allocation and update implementations to understand memory placement and cache-coherency behavior.

## `sources/multimedia/sof/src/include/sof/audio/channel_map.h`
- **Purpose:** Small helpers for IPC channel map payload sizing and lookup.
- **Important symbols/config:** `chmap_get_size()` using `popcount(ch_mask)`; `chmap_get()` declaration.
- **Dependencies:** IPC channel-map structs, `popcount` from common utilities.
- **Integration role:** Used by channel-remap/mixer-style modules parsing variable-size channel map blobs.
- **Risks:** `ch_mask` and coeff array length must stay consistent; malformed IPC payload can break sizing assumptions.
- **Study notes:** Check `chmap_get()` implementation for bounds/validation behavior.

## `sources/multimedia/sof/src/include/sof/audio/component.h`
- **Purpose:** Main component framework contract: states, triggers, driver ops (`comp_ops`), device/driver structs, common helpers.
- **Important symbols/config:** `COMP_STATE_*`; `COMP_TRIGGER_*`; `struct comp_ops` large vtable; `comp_dev`, `comp_driver`, `comp_ipc_config`; iteration macros over producer/consumer buffers; `comp_set_state`, copy-limit APIs, XRUN helpers.
- **Dependencies:** buffer/pipeline/core RTOS, IPC controls/topology, scheduling, DAI and telemetry interfaces.
- **Integration role:** Central abstraction all modules/components implement; orchestrates lifecycle, streaming control, parameter propagation, and performance accounting.
- **Risks:** Complex state machine correctness; many optional ops require robust defaults; shared/multi-core behavior and task scheduling interactions can cause subtle race/ordering bugs.
- **Study notes:** Keep state-transition diagram in sync with code; audit each component for required ops (especially DAI/timestamping components).

## `sources/multimedia/sof/src/include/sof/audio/component_ext.h`
- **Purpose:** Infrastructure-side helpers wrapping `comp_ops` with local/remote dispatch and IPC3/IPC4 differences.
- **Important symbols/config:** `comp_new*`, `comp_params/trigger/prepare/reset`, `comp_bind/unbind`, remote IDC message wrappers, `comp_get_requested_state`, endpoint helpers.
- **Dependencies:** `component.h`, `idc`, scheduler, IPC topology and IPC-major conditionals.
- **Integration role:** Glue layer used by core pipeline/infrastructure to invoke component operations safely across cores and IPC versions.
- **Risks:** Remote payload marshalling (notably pointer-carrying payloads) is sensitive; behavior differs across IPC major versions; scheduling side effects on trigger require consistency with component state.
- **Study notes:** Follow each inline wrapper path for shared-vs-local devices and confirm matching remote handlers exist.

## `sources/multimedia/sof/src/include/sof/audio/data_blob.h`
- **Purpose:** API for runtime configuration blob management (including double-buffered “seamless update” mode).
- **Important symbols/config:** `comp_data_blob_handler`; `comp_get_data_blob`, `comp_is_new_data_blob_available`, init/set/get IPC handlers, IPC4 large-config setter, validator registration, single vs double blob allocation mode.
- **Dependencies:** module adapter generic types, IPC control structures, component device.
- **Integration role:** Standardized config transport/update mechanism for modules with binary tuning/config payloads.
- **Risks:** Single-blob mode restricts active-time updates; validator omission accepts arbitrary blobs; fragment offset/block handling errors can corrupt config assembly.
- **Study notes:** Inspect handler implementation for lock/swap semantics and CRC usage timing.

## `sources/multimedia/sof/src/include/sof/audio/format.h`
- **Purpose:** Shared fixed-point math/audio format utility macros and saturation/multiply helpers with architecture-specific backends.
- **Important symbols/config:** Q-format constants/macros (`Q_SHIFT*`, `Q_MULT*`, conversions), dB constants, `sign_extend_s24`, backend selection (`__AUDIO_FORMAT_GENERIC__` vs `__AUDIO_FORMAT_HIFI3__`).
- **Dependencies:** IPC stream enums, stdint, included backend headers.
- **Integration role:** Low-level numeric foundation used by DSP processing modules/converters.
- **Risks:** Macro misuse with wrong Q domains can overflow/clip silently; backend selection changes semantics/perf characteristics.
- **Study notes:** Prefer inline helpers for type safety when possible; verify shift bounds (`Q_SHIFT_BITS_*`) in algorithm code.

## `sources/multimedia/sof/src/include/sof/audio/format_generic.h`
- **Purpose:** Generic C saturation primitives (`sat_int32/24/16/8`).
- **Important symbols/config:** Range-clamp implementations using INT limits and `INT24_*` constants.
- **Dependencies:** stdint and constants from parent include context.
- **Integration role:** Default fallback when HiFi3 intrinsics backend is unavailable.
- **Risks:** Must be included in contexts where `INT24_*` are defined (provided by `format.h` include order).
- **Study notes:** Compare against HiFi3 equivalents when validating bit-exact behavior across builds.

## `sources/multimedia/sof/src/include/sof/audio/format_hifi3.h`
- **Purpose:** HiFi3 intrinsic-optimized saturation/vector helpers.
- **Important symbols/config:** `sat_int32/24/16/8` plus vector variants (`vec_sat_*`), Xtensa intrinsics use.
- **Dependencies:** Xtensa HiFi3 headers/config.
- **Integration role:** Performance backend for DSP targets with HiFi3 support.
- **Risks:** Target-specific behavior/instruction semantics; portability limited; requires careful equivalence checks vs generic path.
- **Study notes:** Benchmark and bit-compare with generic backend in unit/regression tests.

## `sources/multimedia/sof/src/include/sof/audio/ipc-config.h`
- **Purpose:** Generic IPC config payload structs for host/DAI/volume/SRC/ASRC/tone/process/file and DMA channel map extensions.
- **Important symbols/config:** `ipc_dma_config` (+ `GET_IPC_DMA_CONFIG*` macros), gateway DMA constants (`GTW_DMA_*`), `ipc_config_host/dai/...`.
- **Dependencies:** stdint/stdbool and IPC4 audio-format/gateway-related types.
- **Integration role:** Common schema used during component creation/configuration across IPC flows.
- **Risks:** Packed struct/layout assumptions are ABI-critical; pointer fields in config (`host_dma_config[]`, `gtw_fmt`) require careful ownership/lifetime handling.
- **Study notes:** Validate payload size and alignment parsing paths, especially for appended DMA config blobs.

## `sources/multimedia/sof/src/include/sof/audio/kpb.h`
- **Purpose:** Internal definitions for Key Phrase Buffer (KPB): buffering limits, states, client/draining/history structures, and fast-mode task structures.
- **Important symbols/config:** platform-specific `KPB_MAX_BUFF_TIME`; state enums (`kpb_state`, `kpb_client_state`); buffer/time macros; draining/history structs; FMT-related device list structures.
- **Dependencies:** trace, component/buffer forward declarations, Xtensa feature detection.
- **Integration role:** Governs pre-roll/history buffering and draining workflows for keyword-detection audio paths.
- **Risks:** Many compile-time constants strongly affect memory usage/latency; state machine complexity (documented externally) can regress easily; typo’d enum names (`DRAINNING`) are compatibility artifacts.
- **Study notes:** Cross-check with referenced KPB state diagram docs and implementation handling of draining timing math.

## `sources/multimedia/sof/src/include/sof/audio/mic_privacy_manager.h`
- **Purpose:** Mic privacy control API (policy/state propagation, ramp/zeroing behavior, processing-time gain/zeroing helpers).
- **Important symbols/config:** `mic_privacy_data`, `mic_privacy_settings`, `privacy_capabilities`, `enum mic_privacy_state`; manager/process function declarations.
- **Dependencies:** Zephyr Intel mic privacy driver API, notifier, IPC4 base config, copier gain header.
- **Integration role:** Coordinates hardware/privacy policy with audio gateway data muting/fading in pipeline processing.
- **Risks:** Policy/state mismatch between HW and DSP paths can leak audio or over-mute; fade timing derives from audio rate/bytes and must be accurate.
- **Study notes:** Inspect implementations of `mic_privacy_process` and gateway-state update functions for race handling and policy transitions.

## `sources/multimedia/sof/src/include/sof/audio/pcm_converter.h`
- **Purpose:** PCM format conversion interface and converter lookup tables for circular/linear data paths, with optional remapping and valid/container-bit variants.
- **Important symbols/config:** `pcm_converter_func`, `pcm_converter_lin_func`, `pcm_func_map` / `pcm_func_vc_map` extern tables, lookup helpers, `pcm_convert_as_linear`, `just_copy`, `DUMMY_CHMAP`.
- **Dependencies:** IPC frame/gateway enums, `audio_stream` type, architecture feature flags.
- **Integration role:** Common conversion dispatch used by copier/gateway/mixing components when formats differ.
- **Risks:** Lookup returns `NULL` if mapping absent; call sites must handle gracefully; remap support is compile-time gated.
- **Study notes:** Review table definitions to know supported format matrix and where fallback copy paths are used.

## `sources/multimedia/sof/src/include/sof/audio/pipeline-trace.h`
- **Purpose:** Pipeline-specific trace context and macros for class/device logging (Zephyr log vs trace backend).
- **Important symbols/config:** `pipe_tr`, `pipe_cl_*`, `pipe_*`, IPC-major-specific format strings.
- **Dependencies:** SOF trace infra, Zephyr logging conditionals.
- **Integration role:** Uniform diagnostics for pipeline lifecycle/streaming/XRUN operations.
- **Risks:** Logging format differences across IPC major versions can affect tooling/parsing expectations.
- **Study notes:** Useful anchor when tracing runtime issues across pipeline operations.

## `sources/multimedia/sof/src/include/sof/audio/pipeline.h`
- **Purpose:** Pipeline graph/runtime/scheduling/error-handling API and core `struct pipeline`.
- **Important symbols/config:** statuses and direction constants; `pipeline` fields (sched/source/sink comps, trigger pending state, task links); graph ops (`connect/complete/for_each_comp`), runtime ops (`params/prepare/trigger/copy`), scheduling/xrun APIs.
- **Dependencies:** CPU/mailbox/list/task/spinlock, component/buffer abstractions, IPC topology.
- **Integration role:** Top-level orchestration of end-to-end audio flow execution and scheduling across components/cores.
- **Risks:** Trigger sequencing (`PRE_*` vs actual) and pending-abort semantics are delicate; cross-pipeline scheduling linkage (`sched_next/prev`) can cascade failures.
- **Study notes:** Follow trigger and walk-context flows to understand ordering and when components are skipped (`skip_incomplete`).

## `sources/multimedia/sof/src/include/sof/audio/ring_buffer.h`
- **Purpose:** Lockless async cross-core-capable ring buffer definition and constructor API.
- **Important symbols/config:** `struct ring_buffer` (`_write_offset/_read_offset` with doubled-range logic), extensive invariants in comments, `ring_buffer_create(dev,min_available,min_free_space,is_shared,id)`.
- **Dependencies:** source/sink/audio_buffer/audio_stream APIs, coherent/common utilities.
- **Integration role:** Alternative buffer backend for pipeline 2.0 and hybrid paths, especially for lockless cross-core communication.
- **Risks:** Correctness relies on strict rate assumptions and size rule (`2*max(IBS,OBS)`); violations cause underrun/overrun instability not prevented by API.
- **Study notes:** Verify producer/consumer ownership of offsets and coherence behavior in shared mode implementation.

## `sources/multimedia/sof/src/include/sof/audio/selector.h`
- **Purpose:** Channel selector/mixer component interface, configs, and function-dispatch types for IPC3 and IPC4 variants.
- **Important symbols/config:** selector gain constant `SEL_COEF_ONE_Q10`; IPC3/IPC4 channel limits; IPC4 coeff config structs and config IDs; `comp_data` private state; processing function map and `sel_get_processing_function`.
- **Dependencies:** module adapter generic APIs, IPC stream/base config, user selector config.
- **Integration role:** Supplies channel routing/upmix/downmix behavior via selected processing function and configurable coefficient blobs.
- **Risks:** Multiple OS-specific IPC4 init payload forms increase parsing complexity; runtime reconfig (`new_config`) must synchronize with processing path.
- **Study notes:** Check how `passthrough` and coeff profile selection (`num_configs`) are decided in implementation.

## `sources/multimedia/sof/src/include/sof/audio/sink_api.h`
- **Purpose:** SOF-level sink API wrappers/extensions over `module/audio/sink_api.h`.
- **Important symbols/config:** `sink_init`, processed-bytes counters (`get/reset`), overrun query, minimum free-space setter.
- **Dependencies:** module-level sink API definitions and shared stream params.
- **Integration role:** Standard sink-facing control plane used by buffer implementations and components.
- **Risks:** `audio_stream_params` coherence requirement is explicit; cross-core misuse can break state visibility.
- **Study notes:** Pair with source API and buffer wrappers to trace parameter propagation end-to-end.

## `sources/multimedia/sof/src/include/sof/audio/sink_source_utils.h`
- **Purpose:** Utility helpers for common source/sink operations: copy, silence fill, and drop.
- **Important symbols/config:** `source_to_sink_copy`, `sink_fill_with_silence`, `source_drop_data`.
- **Dependencies:** source and sink APIs.
- **Integration role:** Shared helper layer to reduce duplicated transactional source/sink logic in modules.
- **Risks:** Must respect source/sink transactional semantics (acquire/commit/release in implementation).
- **Study notes:** Inspect implementation for chunking and error handling behavior.

## `sources/multimedia/sof/src/include/sof/audio/source_api.h`
- **Purpose:** SOF-level source API wrappers/extensions over `module/audio/source_api.h`.
- **Important symbols/config:** `source_init`; processed-bytes counters; parameter setters (`frm_fmt/valid/rate/channels/underrun/buffer_fmt`), `source_set_params`, alignment constants setup.
- **Dependencies:** module source API, IPC frame/params types.
- **Integration role:** Standard source-facing control used by buffers/components for runtime format and flow control.
- **Risks:** Misconfigured alignment constants can stall copy logic (explicit warning in comments); params updates may require force semantics.
- **Study notes:** Trace where `source_set_alignment_constants` is invoked in prepare/params paths.

## `sources/multimedia/sof/src/include/sof/audio/stream.h`
- **Purpose:** Minimal generic stream-parameter wrapper (`PCM` or `Vorbis`) for higher-level stream typing.
- **Important symbols/config:** `enum stream_type`; `struct stream_params` union of `sof_ipc_pcm_params*` and `sof_ipc_vorbis_params*`.
- **Dependencies:** IPC stream parameter structs (forward declarations).
- **Integration role:** Lightweight type tag used where code needs to carry alternative stream parameter kinds.
- **Risks:** Union pointer validity depends entirely on correct `type`.
- **Study notes:** Limited surface here; value comes from call sites that interpret and populate `stream_params`.

