# Research: sources/multimedia/sof/src/audio/buffers/audio_buffer.c

Source group: `group-025738-04446f6335f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/buffers/CMakeLists.txt`
- **Purpose:** Build wiring for buffer subsystem sources.
- **Important symbols/configuration:** `add_local_sources(sof audio_buffer.c comp_buffer.c)` always includes core abstraction + legacy buffer implementation; `add_local_sources_ifdef(CONFIG_PIPELINE_2_0 sof ring_buffer.c)` conditionally enables ring-buffer path for pipeline 2.0.
- **Dependencies:** CMake feature flag `CONFIG_PIPELINE_2_0`.
- **Integration role:** Compile-time switch deciding whether new ring-buffer implementation participates in firmware image.
- **Risks:** Feature skew if runtime/topology expects ring-buffer behavior but build omits `CONFIG_PIPELINE_2_0`.
- **Study notes:** Map this flag to Kconfig/default platform configs to understand where secondary-buffer/DP flow is truly active.

## `sources/multimedia/sof/src/audio/buffers/README.md`
- **Purpose:** High-level architecture note for buffer role in SOF pipelines.
- **Important symbols/configuration:** Documents buffer as producer/consumer ring; references `buffer.conf` topology widget and key params (`size`, `periods`, `channels`, `caps`, default UUID).
- **Dependencies:** Pipeline graph semantics, topology2 component definitions, optional `CONFIG_PIPELINE_2_0` source inclusion.
- **Integration role:** Connects code files to topology authoring and feature-flag behavior.
- **Risks:** README is descriptive; if topology schema or defaults changed elsewhere, this can drift.
- **Study notes:** Cross-check `tools/topology/topology2/include/components/buffer.conf` for current field meanings and auto-size logic.

## `sources/multimedia/sof/src/audio/buffers/audio_buffer.c`
- **Purpose:** Common `sof_audio_buffer` base-layer logic shared by concrete buffer types.
- **Important symbols/configuration:**  
  `audio_buffer_init`, `audio_buffer_free` (virtual-destructor pattern via `ops->free`), source/sink IPC param wrappers, alignment/format callbacks, `audio_buffer_sink_get_lft` latency estimate, and `CONFIG_PIPELINE_2_0` secondary-buffer attach/sync APIs.
- **Dependencies:** `sink_api/source_api`, `sink_source_utils` copy path, `sof_audio_stream_params`, IPC stream params, per-buffer `audio_buffer_ops`.
- **Integration role:** Polymorphic bridge between pipeline data-plane interfaces (`sof_sink`/`sof_source`) and concrete implementations (`comp_buffer`, `ring_buffer`).
- **Risks:** Recursive free of secondary buffers can be dangerous if ownership graph is cyclic/misassigned; LFT calculation depends on rate/frame-byte validity; comments acknowledge current DP-to-DP cache-coherency limitations.
- **Study notes:** Follow call chain from component/module setup to `audio_buffer_*_set_ipc_params`; verify ownership contracts for secondary buffers in pipeline 2.0 paths.

## `sources/multimedia/sof/src/audio/buffers/comp_buffer.c`
- **Purpose:** Legacy component buffer implementation backed by `audio_stream` ring semantics.
- **Important symbols/configuration:**  
  Source/sink ops (`get_data`, `commit_buffer`, etc.), `audio_buffer_ops` overrides (`free/reset/set params/align`), allocation APIs (`buffer_alloc`, `buffer_alloc_range`), resize APIs (`buffer_set_size`, `buffer_set_size_range`), format setup (`buffer_set_params`), attach/detach list linkage.
- **Dependencies:** `audio_stream_*` helpers, cache ops (`buffer_stream_invalidate/writeback`, DMA writeback), alloc backends (`rballoc`, heap, `vregion`), logging/probe configs (`CONFIG_PROBE`, `CONFIG_SOF_LOG_DBG_BUFFER`), userspace LL conditional paths.
- **Integration role:** Main pipeline buffer for classic components; exposes both memory management and stream-transaction operations.
- **Risks:** Concurrency hazards are explicitly documented for attach/detach (interrupt/core interactions); resize paths can fail under memory pressure; correctness depends on cache maintenance when DMA/shared regions are involved.
- **Study notes:** Review `buffer_init_stream` and `audio_stream` internals to validate pointer/avail/free invariants; inspect probe callback lifecycle around free/produce paths.

## `sources/multimedia/sof/src/audio/buffers/ring_buffer.c`
- **Purpose:** Pipeline 2.0 ring-buffer implementation, especially for DP secondary-buffer use and cross-core sharing.
- **Important symbols/configuration:**  
  Shared-cache helpers (`ring_buffer_invalidate_shared`, `ring_buffer_writeback_shared`), offset math with “double area” wrap (`_read_offset/_write_offset` in `[0, 2*size)`), sink/source ops, `ring_buffer_create` sizing rule `3 * max(min_available, min_free_space)` plus cache-line alignment.
- **Dependencies:** Base `audio_buffer` API, component/module alloc context, `vregion`/heap allocators, cache ops, unbind hook for disconnect cleanup.
- **Integration role:** Alternative concrete buffer type selected when `CONFIG_PIPELINE_2_0` is enabled; designed for producer/consumer timing mismatch in DP execution.
- **Risks:** Correctness relies on strict cache operations for shared mode; offset arithmetic assumes bounded increments (`inc <= size`); allocation cleanup paths must stay symmetric across heap/vregion branches.
- **Study notes:** The long 44.1 kHz comment is key design rationale; verify with scheduler timing docs to understand why 3x sizing mitigates starvation.

