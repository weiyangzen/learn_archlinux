# Research: sources/multimedia/sof/src/include/sof/audio/module_adapter/module/module_interface.h

Source group: `group-025886-f95397b847c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/module/cadence.h`

**Purpose**  
Defines the Cadence codec adapter contract used by SOF module-adapter code: codec/API IDs, per-instance state layout, and lifecycle/config/process function prototypes.

**Important symbols/configuration**  
- `LIB_NAME_MAX_LEN`, `LIB_NO_ERROR`, `LIB_IS_FATAL_ERROR(e)`, `CODEC_GET_API_ID(id)`: normalization helpers around Cadence XA APIs/errors.
- `CADENCE_MP3_ENCODER_DEFAULT_BITRATE`: default MP3 encoder bitrate (320).
- External codec entrypoints: `xa_aac_dec`, `xa_mp3_dec`, `xa_mp3_enc`, etc., plus wrapper `cadence_api_function`.
- `API_CALL(...)`: standard call wrapper invoking `cd->api(cd->self, cmd, sub_cmd, value)`.
- `struct cadence_codec_data`: core runtime state (`self`, `api`, memory tables, setup cfg, IPC4 fields under `CONFIG_IPC_MAJOR_4`).
- `enum cadence_api_id`: stable mapping of logical codec IDs (`0x01..0x0A`).
- IPC4-only packed config: `struct ipc4_cadence_module_cfg`.

**Dependencies**  
- Cadence XA headers: `xa_type_def.h`, `xa_apicmd_standards.h`, `xa_error_standards.h`, `xa_memory_standards.h`.
- SOF module types (`processing_module`, `module_config`, IPC4 structs).

**Integration role**  
- Bridge between generic module adapter and specific Cadence codec libs via `cadence_api_table[]` and resolve/apply/process/free routines.
- Provides API used by module lifecycle: config fragmentation, memory table init/free, process start, sample query, codec object init.

**Risks**  
- API/ID mismatch (`codec_id` vs table/function pointers) can bind wrong codec.
- Memory table ownership is manual (`mem_to_be_freed*`), so leak/double-free risk if lifecycle paths diverge.
- IPC4 packed/aligned struct requires strict layout compatibility.

**Study notes**  
- Next files to inspect: implementation of `cadence_codec_resolve_api_with_id`, `cadence_codec_apply_config`, `cadence_codec_process_data`, and `cadence_api_table` population to verify exact dispatch/error handling.

---

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/module/generic.h`

**Purpose**  
Main public header for SOF module-adapter generic layer: component declaration macro, module resource/memory APIs, processing readiness logic, adapter lifecycle hooks, IPC3/IPC4 compatibility shims.

**Important symbols/configuration**  
- Processing mode helpers: `IS_PROCESSING_MODE_AUDIO_STREAM`, `...RAW_DATA`, `...SINK_SOURCE`.
- `DECLARE_MODULE_ADAPTER(...)`: registers a `comp_driver` with full adapter ops wiring.
- `enum module_state`: disabled/initialized/idle/processing.
- `struct module_param`: TLV-like module config container (`id`, `size`, `data[]`).
- Resource tracking: `struct module_resources`, `struct module_resource`, `enum mod_resource_type`.
- Allocation wrappers: `mod_alloc_ext/mod_free`, `mod_alloc_align`, `mod_zalloc`, `mod_fast_get/put` (conditional).
- Readiness checks: `generic_module_is_ready_to_process`, `module_is_ready_to_process` (LL domain bypass + optional module override).
- IPC major split:
  - IPC3 provides many inline stubs/no-ops (`get/set_attribute`, large config, bind/unbind, stats).
  - IPC4+ exposes full declarations and endpoint `process_audio_stream` path.
- Timing/deadline helpers: `module_get_deadline`, `module_get_lpt`.

**Dependencies**  
- SOF core component/source/sink APIs, object pool, module base/interface headers.
- Zephyr syscall/thread conditionals for full Zephyr app builds.
- Build-time feature flags: `CONFIG_IPC_MAJOR_3/4`, `CONFIG_COMP_BLOB`, `CONFIG_FAST_GET`, etc.

**Integration role**  
- Central glue between SOF component framework (`comp_driver`) and loadable/static module implementations (`module_interface`).
- Standardizes resource lifetime so module allocations are tracked and cleaned on unload.
- Encapsulates IPC-generation differences without changing module-side logic.

**Risks**  
- Heavy `#if` branching can hide behavior differences across build targets (IPC3 stubs vs IPC4 real ops).
- LL-domain “always ready” shortcut may mask data/space guard logic if misapplied.
- Resource APIs rely on consistent use; bypassing wrappers can break auto-free accounting.

**Study notes**  
- Verify how `module_adapter_copy` chooses among `module_process_sink_src`, `module_process_endpoint`, and legacy paths.
- Check implementation of `module_get_deadline` and scheduler interaction for real-time guarantees.

---

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/module/module_interface.h`

**Purpose**  
Defines endpoint-specific operation extensions for module adapters and a helper to map IPC large-config block flags to fragment position enum.

**Important symbols/configuration**  
- `struct module_endpoint_ops` callbacks:
  - accounting (`get_total_data_processed`, `position`)
  - DAI timestamp lifecycle (`dai_ts_config/start/stop/get`)
  - hardware params (`dai_get_hw_params`)
  - trigger (`trigger`)
- `first_last_block_to_frag_pos(first_block, last_block)`: bit-packs to `enum module_cfg_fragment_position`.
- `dai_ts_get` signature varies with `CONFIG_ZEPHYR_NATIVE_DRIVERS`.

**Dependencies**  
- Pulls common module interface from `<module/module/interface.h>` plus SOF source/sink/compiler headers.
- Uses forward-declared SOF component and timestamp types.

**Integration role**  
- Extends generic module interface for endpoint/copier-style components that need transport/hardware control semantics.
- Provides normalized fragment-position conversion used in large-config handling paths.

**Risks**  
- Endpoint modules must implement mandatory DAI ops correctly; partial implementation can break timestamping/hw-query features.
- Bitwise fragment conversion assumes enum encoding alignment with `(last<<1)|first`.

**Study notes**  
- Confirm enum values in `module/module/interface.h` to validate `first_last_block_to_frag_pos` mapping correctness.

---

## `sources/multimedia/sof/src/include/sof/audio/module_adapter/module/modules.h`

**Purpose**  
Top-level module-adapter umbrella header with architectural commentary for Intel IADK/LMDK compatibility and exported adapter interface symbol.

**Important symbols/configuration**  
- Includes `generic.h`.
- Exports `processing_module_adapter_interface` (`extern const struct module_interface ...`).

**Dependencies**  
- Depends on generic module adapter API; conceptually tied to runtime library loading/registration mechanisms described in comments.

**Integration role**  
- Serves as the public include for consumers needing the processing module adapter interface object.
- Documents binary-compatibility intent: preserving IADK-origin C++ ABI-facing shapes via wrappers/shim layers.

**Risks**  
- Header is mostly declarative/commentary; real risk is architectural drift from documented compatibility goals if underlying wrappers change.
- Typo-heavy comments suggest historical text carried forward; implementation should be treated as source of truth over prose.

**Study notes**  
- Inspect where `processing_module_adapter_interface` is defined and how it binds to C++ wrapper calls for actual ABI/behavior guarantees.

