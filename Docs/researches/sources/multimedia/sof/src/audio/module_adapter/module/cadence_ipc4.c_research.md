# Research: sources/multimedia/sof/src/audio/module_adapter/module/cadence_ipc4.c

Source group: `group-025775-355f7eaf3e8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/module_adapter/module/README.md`
- **Purpose:** High-level map of adapter implementations under `module_adapter/module`, explaining how SOF `module_interface` is bridged to native modules, IADK modules, and Cadence XA codecs.
- **Important symbols/configuration:** Names the three adapter families (`generic.c`, `modules.c`, `cadence*.c`) and key lifecycle hooks (`init`, config assembly, process loop, memory table setup).
- **Dependencies:** Conceptual dependency on SOF module adapter framework, IADK C/C++ wrappers, and Cadence XA command API.
- **Integration role:** Serves as architecture guidance for maintainers choosing adapter type and understanding expected runtime flow.
- **Risks:** It is descriptive, not normative; implementation details can drift from this doc over time.
- **Study notes:** Use this as orientation, then verify behavior in `generic.c` and `cadence*.c` for real control flow and error handling.

## FILE: `sources/multimedia/sof/src/audio/module_adapter/module/cadence.c`
- **Purpose:** Shared Cadence codec core utilities: API resolution, memory-table allocation/free, config application, process-step execution, and common free path.
- **Important symbols/configuration:** `cadence_api_table[]` (compile-time codec availability), `cadence_codec_get_api_id()`, `cadence_codec_init_memory_tables()`, `cadence_codec_process_data()`, `cadence_codec_set_configuration()`, `cadence_codec_apply_params()`.
- **Dependencies:** Cadence XA API command contract (`XA_API_CMD_*`), module memory helpers (`mod_alloc_align`, `mod_free`), SOF module config fragment assembly via `module_set_configuration()`.
- **Integration role:** Reused by IPC3/IPC4 adapters as the core codec-control layer; IPC-specific files focus on data-path and init/prepare sequencing.
- **Risks:** `api_id` signedness bug in `cadence_codec_resolve_api_with_id()` (`uint32_t api_id` checked with `< 0`) can mask invalid mapping path; non-fatal XA errors are tolerated and may hide degraded behavior; strict memory type expectation rejects unknown XA mem types.
- **Study notes:** Track `codec->mpd.{avail,consumed,produced,init_done,eos_*}` as the central state; follow EOS path in `cadence_codec_process_data()` for end-of-stream semantics.

## FILE: `sources/multimedia/sof/src/audio/module_adapter/module/cadence.toml`
- **Purpose:** Topology/module manifest entry for registering the Cadence adapter instance.
- **Important symbols/configuration:** `name="CADENCE"`, `uuid=UUIDREG_STR_CADENCE_CODEC`, `module_type="31"`, `sched_caps=[1,0x00008000]`, pin descriptors, and `mod_cfg` defaults (`CPS/IBS/OBS` etc.).
- **Dependencies:** Consumed by SOF topology/build tooling; relies on UUID and module adapter registration matching code-side declarations.
- **Integration role:** Defines runtime-instantiable module metadata and pin/mod_cfg defaults for pipeline composition.
- **Risks:** Magic constants (`0xfeef`, `0x45ff`, `module_type=31`) are opaque without schema context; mismatches with codec expectations can break format negotiation or scheduling behavior.
- **Study notes:** Cross-check `IBS/OBS` against `codec->mpd.in_buff_size/out_buff_size` use in processing paths.

## FILE: `sources/multimedia/sof/src/audio/module_adapter/module/cadence_ipc3.c`
- **Purpose:** IPC3-specific Cadence adapter implementation (`init/prepare/process_raw_data/reset/free`) using legacy input/output buffer API.
- **Important symbols/configuration:** `cadence_codec_resolve_api()` (from `snd_codec` ext data), `cadence_codec_prepare()`, `cadence_codec_process()` with `input_stream_buffer`/`output_stream_buffer`, `cadence_codec_deep_buff_allowed()`.
- **Dependencies:** Shared Cadence core from `cadence.c`, IPC3 stream params, buffer list/local raw buffer handling.
- **Integration role:** Connects Cadence XA codecs into IPC3 pipelines with raw-data processing mode.
- **Risks:** Assumes full `in_buff_size` chunks (returns `-ENODATA` otherwise), potentially increasing latency; output-space check is based on sample heuristic for some codecs; wrapper-specific init-done workaround guarded by `CONFIG_CADENCE_CODEC_WRAPPER`.
- **Study notes:** Compare init path versus IPC4: IPC3 does heavier setup in `prepare`, while IPC4 shifts more into `init`.

## FILE: `sources/multimedia/sof/src/audio/module_adapter/module/cadence_ipc4.c`
- **Purpose:** IPC4-specific Cadence adapter (`process` source/sink API), including codec-specific parameterization for MP3/AAC.
- **Important symbols/configuration:** `cadence_configure_*_params()`, `cd->base_cfg.audio_fmt.*` checks, `cadence_codec_process()` ring-buffer wrap-safe copy helpers, IPC4 EOS notification (`SOF_IPC4_NOTIFY_MODULE_EVENTID_COMPR_MAGIC_VAL`), `is_ready_to_process`.
- **Dependencies:** IPC4 base/ext module config, Cadence codec headers (`xa_mp3_*`, `xa_aac_*`), source/sink APIs, IPC messaging.
- **Integration role:** Primary IPC4 Cadence runtime path with explicit format validation and event signaling on EOS.
- **Risks:** In `cadence_codec_prepare()`, `API_CALL(cd, ...)` appears to use undeclared `cd` (build break under wrapper config); direction is parsed from raw init bytes after `struct snd_codec` (layout coupling risk); hardcoded AAC support limited to ADTS.
- **Study notes:** Good file for understanding modern SOF source/sink ring handling and EOS notification behavior.

## FILE: `sources/multimedia/sof/src/audio/module_adapter/module/generic.c`
- **Purpose:** Core module adapter runtime for lifecycle, config-blob assembly, process dispatch, resource bookkeeping, and automatic cleanup.
- **Important symbols/configuration:** `module_init/prepare/process_legacy/process_sink_src/reset/free`, `module_set_configuration()`, resource APIs (`mod_balloc_align`, `mod_alloc_ext`, `mod_free`, `mod_free_all`), per-module state transitions.
- **Dependencies:** SOF allocators (`rballoc`, `sof_heap_alloc`, `vregion_*`), objpool tracking, IPC3/IPC4 conditionals, DP thread IPC shims for userspace mode.
- **Integration role:** Foundation layer used by all adapters; enforces interface contract and centralizes memory/resource lifetime management.
- **Risks:** Fragmented config handling depends on correct offsets/sizes from callers; partial-error paths in module-specific ops can leave state subtle unless reset/free is correct; dual IPC3/IPC4 and userspace branches increase test surface.
- **Study notes:** This is the key file to study first for framework behavior; adapter-specific files mostly plug into these hooks.

## FILE: `sources/multimedia/sof/src/audio/module_adapter/module/modules.c`
- **Purpose:** IADK shim adapter exposing standard `module_interface` while delegating behavior to `iadk_wrapper_*`.
- **Important symbols/configuration:** `processing_module_adapter_interface`, lifecycle wrappers (`modules_init/prepare/process/reset/free`), config getters/setters, processing mode passthrough.
- **Dependencies:** IADK wrapper bridge (`iadk_module_adapter.h`), runtime library/module manager context, module private data contract expected by wrapper.
- **Integration role:** C entrypoint allowing C++ IADK modules to run in SOF without rewriting third-party module internals.
- **Risks:** Thin wrapper means correctness is heavily externalized to IADK bridge; limited local validation of wrapper assumptions and opaque proprietary config payloads.
- **Study notes:** To debug behavior, follow into `iadk_wrapper_*`; this file mostly maps SOF calls one-to-one.

## FILE: `sources/multimedia/sof/src/audio/module_adapter/module/passthrough.c`
- **Purpose:** Minimal example codec adapter showing `module_interface` implementation and ring-buffer copy mechanics.
- **Important symbols/configuration:** `passthrough_codec_prepare()` allocates `in_buff/out_buff` by period bytes; `passthrough_codec_process()` handles source/sink wrap and direct memcpy passthrough.
- **Dependencies:** Generic module adapter hooks, source/sink APIs, `rballoc/rfree`.
- **Integration role:** Reference implementation for simple source->sink processing in adapter framework.
- **Risks:** Uses raw allocations outside module resource tracker helpers (`rballoc` directly), so lifecycle discipline depends on reset/free paths; no format conversion or adaptive chunk sizing.
- **Study notes:** Useful starter file for understanding expected adapter callback structure before reading Cadence/IADK complexity.

