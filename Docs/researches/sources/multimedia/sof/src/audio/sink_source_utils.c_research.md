# Research: sources/multimedia/sof/src/audio/sink_source_utils.c

Source group: `group-025729-5f568b98a913`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/host-zephyr.c`

- Purpose: Host copier component implementation for Zephyr SOF, handling host<->local DMA data movement, stream position reporting, and lifecycle (`new/params/prepare/trigger/copy/reset/free`).
- Important symbols/configuration: `host_common_params()`, `host_copy_normal()`, `host_copy_one_shot()`, `host_common_update()`, `host_common_one_shot()`, `host_get_copy_bytes_normal()`, `host_get_status()`, `host_common_trigger()`, `host_common_reset()`, `comp_host` driver ops. Key compile-time switches include `CONFIG_FORCE_DMA_COPY_WHOLE_BLOCK`, `CONFIG_HOST_DMA_RELOAD_DELAY_ENABLE`, `CONFIG_HOST_DMA_STREAM_SYNCHRONIZATION`, `CONFIG_XRUN_NOTIFICATIONS_ENABLE`, telemetry/perf options.
- Dependencies: SOF DMA API (`sof_dma_*`), buffer/audio stream APIs, pipeline timestamp/mailbox IPC APIs, copier/host_copier internals, IPC4 fast-mode and xrun notification paths.
- Integration role: Core transport endpoint between host memory and DSP pipeline buffers; drives DMA channel config/reload cadence and informs host driver via mailbox/IPC position updates.
- Risks: Alignment/down-rounding can split logical audio frames (explicit FIXME); HDA-specific sync path relies on hardware status semantics; many mode-dependent code paths increase regression surface; one-shot splitting and SG boundary math are correctness-critical.
- Study notes: Follow the state/copy-mode matrix first (`COMP_COPY_NORMAL` vs one-shot), then trace `params -> trigger -> copy -> dma_cb -> update/reset`. Validate interaction between `partial_size`, reload thresholds, and grouped stream synchronization.

## `sources/multimedia/sof/src/audio/kpb.c`

- Purpose: Key Phrase Buffer component that continuously buffers microphone history and supports event-triggered draining to host while optionally forwarding real-time audio (including mic selection mode).
- Important symbols/configuration: `struct comp_data` (state machine + history/draining/client state), `kpb_prepare()`, `kpb_copy()`, `kpb_buffer_data()`, `kpb_init_draining()`, `kpb_draining_task()`, `kpb_reset()`, `kpb_set_large_config()`, micselect copy helpers, IPC4 bind/unbind and fast-mode module-list helpers. States like `KPB_STATE_RUN/DRAINING/HOST_COPY/RESETTING` are central.
- Dependencies: SOF component/pipeline/buffer APIs, scheduler EDF tasking, notifier or AMS messaging, IPC3/IPC4 config structures, optional HiFi3 intrinsics, PM runtime, host sink component attributes (`COMP_ATTR_COPY_TYPE`).
- Integration role: Acts as an always-on pre-roll/history cache for keyword detection workflows; on trigger, drains historical audio to host sink and then can transition to live host copy path.
- Risks: Complex concurrent state transitions (copy path, event callbacks, draining task, reset); history buffer is multi-block linked memory with wrap arithmetic; host sync assumptions can cause XRUN/data overwrite if params are poor; several TODO/unimplemented client events (`UNREGISTER/STOP_DRAINING`).
- Study notes: Build a state-transition table from `kpb_change_state()` call sites; inspect draining timing control (`drain_interval`, `adjust_drain_interval`) and sink backpressure behavior; verify micselect channel math and produced/consumed byte accounting.

## `sources/multimedia/sof/src/audio/kpb.toml`

- Purpose: IPC4 module manifest entry for KPB component registration and default pin/module configuration.
- Important symbols/configuration: `name="KPB"`, `uuid=UUIDREG_STR_KPB4`, `module_type=0xB`, scheduling caps, two-pin descriptor in `pin = [...]`, and `mod_cfg = [...]` fields (`CPS/IBS/OBS` etc. in comment).
- Dependencies: Consumed by SOF module/topology loading path and IPC4 module manager.
- Integration role: Declares how firmware exposes KPB (instance count, affinity, pin formats/rates, scheduling capability, baseline buffer/time configuration).
- Risks: Packed numeric fields are opaque and error-prone; mismatched pin or `mod_cfg` values can break binding/format assumptions in `kpb.c`.
- Study notes: Cross-check `IBS/OBS` and channel expectations against micselector mode logic in `kpb_prepare()` and IPC4 bind behavior.

## `sources/multimedia/sof/src/audio/sink_api_helper.c`

- Purpose: Small internal helper layer for initializing and managing `sof_sink` bookkeeping fields.
- Important symbols/configuration: `sink_init()`, `sink_get_num_of_processed_bytes()`, `sink_reset_num_of_processed_bytes()`, `sink_get_overrun()`, `sink_set_min_free_space()`.
- Dependencies: `sink_api.h`, `audio_stream` parameter struct linkage.
- Integration role: Shared utility used by sink implementations/components to standardize sink object setup and common counters/limits.
- Risks: Thin wrapper file; correctness depends on external sink ops honoring `min_free_space`/processed byte conventions.
- Study notes: Pair with sink API implementations to see where `num_of_bytes_processed` and `overrun_permitted` are incremented/checked.

## `sources/multimedia/sof/src/audio/sink_source_utils.c`

- Purpose: Generic utility functions for source/sink data movement and buffer maintenance (`copy`, `fill silence`, `drop`) with ring-buffer wrap handling.
- Important symbols/configuration: `source_to_sink_copy()`, `sink_fill_with_silence()`, `source_drop_data()`, uses `INT_MAX` in release/commit APIs to mean “all acquired”.
- Dependencies: Source/sink abstract APIs, `memcpy_s`/`memset_s`, SOF math macros (`MIN`), exported symbols for reuse.
- Integration role: Reusable transport primitives for components that operate on abstract `sof_source`/`sof_sink` instead of direct `comp_buffer`.
- Risks: Caller must pass coherent `size`; partial get/commit semantics rely on source/sink ops contract; misuse of `free` flag in `source_to_sink_copy()` can accidentally retain data.
- Study notes: Verify expected semantics of `source_release_data(..., INT_MAX)` and `sink_commit_buffer(..., INT_MAX)` in respective API backends.

## `sources/multimedia/sof/src/audio/source_api_helper.c`

- Purpose: Internal helper layer for initializing `sof_source` and mutating source-side audio format/runtime parameters.
- Important symbols/configuration: `source_init()`, getters/reset for processed bytes/underrun, setters (`source_set_frm_fmt`, `source_set_valid_fmt`, `source_set_rate`, `source_set_channels`, `source_set_buffer_fmt`, `source_set_underrun`, `source_set_params`, `source_set_alignment_constants`, `source_set_min_available`).
- Dependencies: Source ops callback table (`on_audio_format_set`, `audio_set_ipc_params`, `set_alignment_constants`) and shared stream param struct.
- Integration role: Central adapter that updates source metadata and notifies implementation-specific ops when format-related fields change.
- Risks: Repeated per-field setter calls may trigger multiple `on_audio_format_set` callbacks and intermediate states; behavior varies by backend if callbacks are absent.
- Study notes: Trace which components call individual setters vs bulk `source_set_params()` to assess reconfiguration ordering and callback side effects.

