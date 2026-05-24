# Research: sources/multimedia/sof/src/audio/mux/CMakeLists.txt

Source group: `group-025784-7d34fc18d9f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/mux/CMakeLists.txt`

- Purpose: Build wiring for MUX component, selecting static sources vs modular `llext` build.
- Important symbols/config:
  - `CONFIG_COMP_MUX == "m"` + `CONFIG_LLEXT`: builds subdir `llext` and adds `app -> mux` dependency.
  - Else builds local sources: `mux.c`, `mux_generic.c`, and IPC-specific file (`mux_ipc3.c` or `mux_ipc4.c`).
- Dependencies: SOF build helpers (`add_local_sources`, `add_subdirectory`), Kconfig symbols for IPC major and module mode.
- Integration role: Chooses compile path matching firmware packaging model (built-in vs loadable module) and IPC ABI.
- Risks:
  - Wrong config combination can omit required IPC backend.
  - `demux` path is not explicitly separate here; behavior relies on shared sources.
- Study notes: This file is the top switchboard; actual behavior split is in `mux.c` and IPC files.

## `sources/multimedia/sof/src/audio/mux/Kconfig`

- Purpose: Defines feature gate for MUX/Demux component.
- Important symbols/config:
  - `COMP_MUX` is `tristate`, default `y`.
  - `select COMP_BLOB` ensures blob config infrastructure.
  - `depends on COMP_MODULE_ADAPTER` binds to module-adapter framework.
- Dependencies: Kconfig dependency graph for component framework.
- Integration role: Enables compile-time inclusion/module build of mux logic and config transport.
- Risks:
  - `select COMP_BLOB` can pull blob support transitively even if minimal configs wanted.
- Study notes: `tristate` aligns with CMake `CONFIG_COMP_MUX == "m"` modular branch.

## `sources/multimedia/sof/src/audio/mux/README.md`

- Purpose: High-level architecture and config pointers for mux/demux.
- Important symbols/config:
  - Mentions `COMP_MUX`, `mux.c`, `mux_generic.c`, IPC-specific files, `mux.toml`, topology conf path, UUIDs.
- Dependencies: Documentation references topology tooling and module manifests.
- Integration role: Links source code to topology/module configuration pipeline.
- Risks:
  - Potential drift vs code: README says demux exists generally, while `mux.c` notes demux manifest currently disabled for llext.
- Study notes: Useful map for where runtime identity/config originates (Kconfig + TOML + topology).

## `sources/multimedia/sof/src/audio/mux/mux.c`

- Purpose: Core module lifecycle and runtime processing orchestration for mux and (non-module) demux.
- Important symbols/config:
  - `mux_mix_check()`: validates routing matrix is non-mixing.
  - `mux_demux_common_init()`: allocates `comp_data`, initializes blob handler, enforces `MUX_BLOB_MAX_SIZE`.
  - `mux_process()` / `demux_process()`: frame processing entry points.
  - `mux_prepare()`: calls `mux_params()` and selects format-specific function via `mux_get_processing_function()` / `demux_get_processing_function()`.
  - `mux_set_config()` / `mux_get_config()`: blob control handlers.
  - `CONFIG_COMP_MUX_MODULE`: controls llext manifest vs static module adapter registration.
- Dependencies:
  - Module adapter framework, blob APIs, buffer/component iteration macros, audio stream helpers.
  - IPC-specific `mux_params()` implementation from `mux_ipc3.c` or `mux_ipc4.c`.
- Integration role:
  - Connects config blob -> validated internal config -> lookup-based copy functions.
  - Handles cross-pipeline demux trigger behavior (`overrun_permitted` on foreign sinks).
- Risks:
  - `mux_mix_check()` warning path in IPC3 code logs but doesn’t obviously hard-fail mux branch (depends on caller logic).
  - Runtime mapping relies on pipeline IDs; missing/duplicate IDs cause errors at process time.
  - Demux llext manifest intentionally disabled; deployment asymmetry possible.
- Study notes:
  - `mux_reset()` returns `PPL_STATUS_PATH_STOP` in specific playback state conditions to avoid downstream reset side effects.
  - Active lookup is filtered by runtime channel counts to prevent out-of-range channel access.

## `sources/multimedia/sof/src/audio/mux/mux.h`

- Purpose: Public/internal definitions for mux/demux data model, limits, function contracts, and ABI-relevant structs.
- Important symbols/config:
  - `MUX_MAX_STREAMS`: IPC3=4, else 2.
  - `struct sof_mux_config` + `struct mux_stream_data`: routing mask schema (packed/aligned).
  - `struct mux_data` (IPC4): base/reference/output format bundle.
  - `struct comp_data`: runtime state, lookup tables, blob handler, function pointers.
  - `MUX_BLOB_MAX_SIZE`: IPC4 uses `sizeof(struct mux_data)`, IPC3 uses mux-config + streams.
  - `MUX_UUID` alias differs by IPC major (`mux4_uuid` vs `mux_uuid`).
- Dependencies: platform limits (`PLATFORM_MAX_CHANNELS/STREAMS`), module adapter types, IPC4 format structs.
- Integration role: Shared contract across `mux.c`, `mux_generic.c`, and IPC-specific param loaders.
- Risks:
  - Packed structs + deprecated fields imply ABI compatibility burden.
  - `copy_elem` array sized by `PLATFORM_MAX_CHANNELS`; matrix density assumptions matter.
- Study notes: Header comments clearly document mask semantics for mux vs demux, critical for topology/config debugging.

## `sources/multimedia/sof/src/audio/mux/mux.toml`

- Purpose: Module manifest/config entry for IPC4-style MUX module instance metadata.
- Important symbols/config:
  - `name = "MUX"`, `uuid = UUIDREG_STR_MUX4`, `instance_count = "15"`.
  - `pin` declares two inputs + one output-like pin descriptors.
  - `mod_cfg` contains opaque scheduler/module parameters including `IS_BYTES`, `CPS`, `IBS`, `OBS`.
  - `LOAD_TYPE` macro allows external override.
- Dependencies: SOF module loader/parser for TOML-like module entries.
- Integration role: Declares module identity/resources to firmware build/runtime catalog.
- Risks:
  - Field meanings are partially implicit; wrong `pin/mod_cfg` values can misconfigure runtime buffers/capabilities.
  - Demux is not represented here (matches comment in `mux.c`).
- Study notes: Keep aligned with code expectations (`MUX_MAX_STREAMS=2` in IPC4 path and `mux4` UUID usage).

## `sources/multimedia/sof/src/audio/mux/mux_generic.c`

- Purpose: Frame-format-specific data movement engine for mux/demux plus lookup-table preparation and function dispatch.
- Important symbols/config:
  - Processing funcs: `mux_s16le`, `demux_s16le`, `mux_s32le`, `demux_s32le` (S24 uses 32-bit path).
  - Wrap handling: `mux_check_for_wrap`, `demux_check_for_wrap`.
  - Lookup builders: `mux_prepare_look_up_table()`, `demux_prepare_look_up_table()`.
  - Dispatcher: `mux_func_map`, `mux_get_processing_function()`, `demux_get_processing_function()`.
- Dependencies:
  - Audio stream ring-buffer APIs (`audio_stream_get_rptr/wptr`, `frames_without_wrap`, `wrap`).
  - Frame-format compile-time flags (`CONFIG_FORMAT_*`).
- Integration role:
  - Executes per-frame channel copy according to precomputed routing map.
  - Bridges config masks to runtime pointer arithmetic.
- Risks:
  - CPU cost scales with `frames * num_elems`; heavy routing maps can be expensive.
  - Assumes lookup entries valid and sources present; active lookup filtering in `mux.c` is important.
  - No mixing/accumulation; copy-only semantics.
- Study notes: S16 and S32 paths are structurally parallel; useful for auditing bug parity across formats.

## `sources/multimedia/sof/src/audio/mux/mux_ipc3.c`

- Purpose: IPC3 config ingestion/validation path for mux/demux.
- Important symbols/config:
  - UUID/trace registration: `mux_uuid`, `demux_uuid`, `mux_tr`, `demux_tr`.
  - `mux_params()`: reads blob into `cd->config`, checks size, calls `mux_set_values()`.
  - `mux_set_values()`: validates stream count, unique pipeline IDs, non-mixing masks, builds lookup tables, refreshes proc function when active.
- Dependencies:
  - Blob handler (`comp_get_data_blob`), safe memcpy (`memcpy_s`), platform channel limits.
- Integration role:
  - Converts host-provided IPC3 blob into internal routing tables used by `mux_generic.c`.
- Risks:
  - Validation path logs mixing error for mux in one branch without obvious immediate return, so behavior depends on surrounding logic.
  - Strong reliance on host-provided `pipeline_id` correctness.
- Study notes: This is the main policy gate for IPC3 topology-authored matrices.

## `sources/multimedia/sof/src/audio/mux/mux_ipc4.c`

- Purpose: IPC4 config path deriving mux routing from module/base/reference formats rather than explicit IPC3-style matrix blob.
- Important symbols/config:
  - UUID registration uses `mux4_uuid`.
  - `build_config()`: synthesizes stream masks from channel counts of base and reference inputs.
  - `set_mux_params()`: sets stream params, updates sink/source buffer formats, captures pipeline IDs by queue ID, prepares lookup.
  - `mux_params()`: blob size check, build + apply config.
- Dependencies:
  - IPC4 base config structs/APIs (`ipc4_audio_format`, `ipc4_update_buffer_format`, queue ID macros).
  - Buffer lists and stream params in module adapter.
- Integration role:
  - Adapts IPC4 module descriptor into runtime mux mapping and buffer format negotiation.
- Risks:
  - Hardcoded 2-input model (`base` + `reference`) and queue mapping assumptions.
  - If input pin 0 absent, comment in header implies no output; behavior depends on connection state elsewhere.
- Study notes: Unlike IPC3, routing is generated algorithmically from pin/channel metadata, not arbitrary host matrix.

