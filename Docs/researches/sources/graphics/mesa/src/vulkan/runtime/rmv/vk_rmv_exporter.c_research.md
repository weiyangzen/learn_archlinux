# Research: sources/graphics/mesa/src/vulkan/runtime/rmv/vk_rmv_exporter.c

Source group: `group-021840-dc513fbdac35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/vulkan/runtime/rmv/vk_rmv_common.c`
- **Purpose**: Runtime-side RMV trace lifecycle and lightweight event logging. Owns token buffer setup/teardown, resource-handle→resource-id mapping, and helpers for emitting a few token types.
- **Important symbols/config**
  - `vk_memory_trace_init` / `vk_memory_trace_finish`: enable/disable tracing, init mutex/dynarray/hash table, cleanup token-owned heap memory.
  - `vk_rmv_emit_token`: stamps with `os_time_get_nano()`, copies typed payload via `vk_rmv_token_size_from_type`.
  - `vk_rmv_get_resource_id_locked` / `vk_rmv_destroy_resource_id_locked`: stable per-handle ID assignment using `_mesa_hash_table_u64`.
  - Logging helpers: `vk_rmv_log_buffer_create`, `vk_rmv_log_cpu_map`, `vk_rmv_log_misc_token`.
- **Dependencies**
  - Vulkan runtime internals: `vk_device`, `vk_buffer`.
  - Mesa utils: `util_dynarray`, `simple_mtx`, `hash_table_u64`, `os_time`.
- **Integration role**
  - Producer side of the RMV pipeline: gathers in-memory token stream that `vk_rmv_exporter.c` serializes to `.rmv`.
- **Risks**
  - Requires callers to respect locking contract on `_locked` helpers.
  - Manual token-owned memory cleanup only for known token subtypes; future token payloads with heap pointers must be added to cleanup path.
  - Leak warning at device destroy is diagnostic only (stderr), not enforced.
- **Study notes**
  - Resource IDs are monotonic and not reused for re-created handles (good for timeline clarity).
  - Trace disable flag short-circuits all logging hot paths.

---

### FILE: `sources/graphics/mesa/src/vulkan/runtime/rmv/vk_rmv_common.h`
- **Purpose**: Public/shared RMV tracing data model for Vulkan runtime: device metadata, memory-domain metadata, trace state, and logging/export API.
- **Important symbols/config**
  - Memory location taxonomy: `enum vk_rmv_memory_location` (`DEVICE`, `DEVICE_INVISIBLE`, `HOST`).
  - VRAM type taxonomy: `enum vk_rmv_memory_type`.
  - Device metadata payload: `struct vk_rmv_device_info` (PCI IDs, clocks, bus width, bandwidth, per-domain memory info).
  - Trace state: `struct vk_memory_trace_data` (`tokens`, `token_mtx`, `is_enabled`, `handle_table`, `next_resource_id`).
  - API surface: init/finish, emit/log calls, `vk_dump_rmv_capture`, locked ID map helpers.
- **Dependencies**
  - Mesa util infra (`hash_table`, `simple_mtx`, `u_dynarray`, debug macros).
  - Vulkan core headers and RMV token schema (`vk_rmv_tokens.h`).
- **Integration role**
  - Contract between token producers (runtime object/event hooks) and exporter.
- **Risks**
  - ABI/layout sensitivity if structs are consumed across compilation units with differing assumptions.
  - `device_name[128]` fixed-size copy semantics rely on producer discipline for null-termination.
- **Study notes**
  - Header explicitly documents mutex precondition for ID map helpers; this is key for correctness audit.

---

### FILE: `sources/graphics/mesa/src/vulkan/runtime/rmv/vk_rmv_exporter.c`
- **Purpose**: RMV/RMT file serializer. Converts `vk_memory_trace_data` tokens + device/system metadata into binary `.rmv` capture files consumable by Radeon Memory Visualizer.
- **Important symbols/config**
  - File format constants: `RMT_FILE_MAGIC_NUMBER`, version fields, chunk enums/headers.
  - Large Vulkan→RMT translation tables:
    - `vk_to_rmt_format`
    - `vk_to_rmt_descriptor_type`
    - domain/heap/type mappings and per-resource usage flag reinterpretation.
  - Bit-packing core: `rmt_file_write_bits`, `rmt_file_write_token_bits`.
  - Chunk fillers: header/system/segment/adapter/snapshot/data chunk builders.
  - Token dumpers: resource create/bind/reference/destroy, virtual alloc/free, page-table update, userdata, misc, cpu-map.
  - Orchestration: `rmt_dump_data`, public `vk_dump_rmv_capture`.
- **Dependencies**
  - Shared RMV schemas (`vk_rmv_common.h`, `vk_rmv_tokens.h`).
  - Mesa format utilities (`util_format_description`, `vk_format_to_pipe_format`), process helpers (`util_get_process_name`), libc file/time/process APIs.
  - Linux-specific `/proc/cpuinfo` parsing in system-info chunk.
- **Integration role**
  - Terminal stage of tracing: consumes in-memory tokens, sorts by timestamp, emits timing deltas + typed payload stream, writes capture under `/tmp/<proc>_YYYY.MM.DD_hh.mm.ss.rmv`.
- **Risks**
  - **Platform dependence**: CPU info path assumes Linux `/proc/cpuinfo`.
  - **Data truncation by design**: clamps descriptor counts to 65535; masks addresses to 48 bits; maps unknown formats/types to fallback or skips.
  - **Strict enum assumptions**: many `UNREACHABLE` branches can hard-fail on unexpected new Vulkan enum values.
  - **Bit-pack edge case**: `rmt_file_write_bits` assertion uses `(1ULL << width)`; width==64 is undefined behavior in C shift semantics.
  - **Potential field bug to verify**: command-buffer dump writes scratch heap bits to `4..7` again (same as executable heap), likely intended later bit range.
  - **Timestamp scaling quirks**: forced 1 MHz semantics and `/32` packing may lose precision; required for RMV memory behavior compatibility.
- **Study notes**
  - The serializer mutates token timestamps temporarily during export, then restores them; supports repeated exports from same in-memory trace.
  - Static size assertions guard binary layout drift against RMV spec expectations.

---

### FILE: `sources/graphics/mesa/src/vulkan/runtime/rmv/vk_rmv_tokens.h`
- **Purpose**: Canonical token/type schema for RMV event capture in Vulkan runtime.
- **Important symbols/config**
  - Token type enum: `enum vk_rmv_token_type` (userdata/misc/memory mapping/resource lifecycle/etc.).
  - Resource kind enum: `enum vk_rmv_resource_type`.
  - Per-token payload structs (resource bind/reference, page table updates, virtual alloc/free, CPU map, resource create/destroy).
  - Rich resource descriptions (image, buffer, heap, pipeline, descriptor pool, command buffer).
  - Unified token envelope: `struct vk_rmv_token { type, timestamp, union data }`.
  - `vk_rmv_token_size_from_type`: authoritative payload-size dispatcher for safe `memcpy` in emit path.
- **Dependencies**
  - Vulkan core types and flags.
  - Mesa `os_time` include (for timestamp ecosystem), debug macro use via `UNREACHABLE`.
- **Integration role**
  - Shared schema used by:
    - producers (`vk_rmv_common.c`) to emit correctly shaped payloads,
    - exporter (`vk_rmv_exporter.c`) to serialize each payload.
- **Risks**
  - Several payloads contain raw pointers (`userdata.name`, descriptor pool `pool_sizes`), so ownership/lifetime must be handled externally.
  - Enum growth requires synchronized updates to exporter mappings and cleanup logic.
  - Size/packing changes can silently break binary export compatibility if not mirrored in serializer.
- **Study notes**
  - The token schema is deliberately close to Vulkan concepts, while exporter handles impedance mismatch to RMV’s packed RMT format.

