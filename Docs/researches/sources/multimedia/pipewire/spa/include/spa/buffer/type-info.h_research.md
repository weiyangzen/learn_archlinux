# Research: sources/multimedia/pipewire/spa/include/spa/buffer/type-info.h

Source group: `group-025548-1586ba3be538`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/include/spa/buffer/alloc.h`

- **Purpose:** Header-only helpers to compute layout, materialize, and allocate `spa_buffer` objects with metadata/data/chunk memory either inlined in a skeleton block or placed in separate memory.
- **Important symbols/config:**
  - `struct spa_buffer_alloc_info`: central plan object (`flags`, counts, pointers, computed sizes like `skel_size`, `mem_size`, `max_align`).
  - Flags: `SPA_BUFFER_ALLOC_FLAG_INLINE_META`, `INLINE_CHUNK`, `INLINE_DATA`, `INLINE_ALL`, `NO_DATA`.
  - APIs: `spa_buffer_alloc_fill_info`, `spa_buffer_alloc_layout`, `spa_buffer_alloc_layout_array`, `spa_buffer_alloc_array`.
- **Dependencies:** Relies on `spa/buffer/buffer.h` types (`spa_buffer`, `spa_data`, `spa_meta`, `spa_chunk`) and SPA utility macros (`SPA_ROUND_UP_N`, `SPA_PTROFF`, `SPA_PTR_ALIGN`, `SPA_FLAG_IS_SET`, `SPA_MAX`).
- **Integration role:** Provides canonical memory packing for buffer pools/allocators so producers and consumers can share consistent buffer skeleton + payload layout.
- **Risks/edge cases:**
  - `data_aligns[i]` is trusted; bad/zero alignment can break pointer math.
  - `NO_DATA` leaves `spa_data.data` unset by design; downstream must tolerate it.
  - Caller must provide sufficient `skel_mem`/`data_mem` sizes from computed `skel_size`/`mem_size`; no runtime bounds checks.
  - `spa_buffer_alloc_array` forces inline-all in one allocation and returns only pointer array; lifecycle/`free` contract must be respected by caller.
- **Study notes:** Trace how negotiated `SPA_PARAM_Buffers` metadata/data constraints are converted into `metas[]`, `datas[]`, `data_aligns[]` before calling these helpers.

## `sources/multimedia/pipewire/spa/include/spa/buffer/buffer.h`

- **Purpose:** Defines core buffer data model exchanged between SPA node ports: data planes (`spa_data`), valid region per plane (`spa_chunk`), metadata list (`spa_meta`), and container (`spa_buffer`).
- **Important symbols/config:**
  - `enum spa_data_type`: `MemPtr`, `MemFd`, `DmaBuf`, `MemId`, `SyncObj`.
  - `struct spa_chunk` flags: `CORRUPTED`, `EMPTY`.
  - `struct spa_data` flags: `READABLE`, `WRITABLE`, `DYNAMIC`, `MAPPABLE`.
  - Lookup helpers: `spa_buffer_find_meta`, `spa_buffer_find_meta_data`, `spa_buffer_has_meta_features`.
- **Dependencies:** Includes `spa/utils/defs.h` and `spa/buffer/meta.h`; metadata feature matching depends on feature encoding described in `meta.h`.
- **Integration role:** ABI-level contract between buffer producers/consumers across plugins and nodes; helper lookups reduce repetitive metadata scanning.
- **Risks/edge cases:**
  - `type` in `spa_data` can be a bitmask during allocation phase, not always a single enum value.
  - `chunk.offset/size` must be validated/clamped against `maxsize` by users; comments warn but code does not enforce.
  - Metadata feature check uses upper/lower 16-bit packing; misuse of type encoding can produce false matches.
- **Study notes:** Follow where `fd`, `mapoffset`, and `MAPPABLE` are interpreted to understand when simple mmap is valid vs. specialized APIs (notably DMABUF/syncobj paths).

## `sources/multimedia/pipewire/spa/include/spa/buffer/meta.h`

- **Purpose:** Declares metadata taxonomy and payload structs attached to buffers (timing/header, crop/damage, cursor/bitmap, controls, busy counters, transform, explicit sync timeline).
- **Important symbols/config:**
  - `enum spa_meta_type` plus feature range (`SPA_META_START_features`) and packing macro `SPA_META_TYPE_FEATURES`.
  - Base `struct spa_meta { type, size, data }`.
  - Iteration helpers/macros: `spa_meta_first`, `spa_meta_end`, `spa_meta_check`, `spa_meta_for_each`.
  - Key payload structs: `spa_meta_header`, `spa_meta_bitmap`, `spa_meta_cursor`, `spa_meta_control`, `spa_meta_busy`, `spa_meta_videotransform`, `spa_meta_sync_timeline`.
  - Validation helpers: `spa_meta_region_is_valid`, `spa_meta_bitmap_is_valid`, `spa_meta_cursor_is_valid`.
- **Dependencies:** Uses `spa/utils/defs.h`, `spa/pod/pod.h`, and geometry types like `spa_region`, `spa_rectangle`, `spa_point`; `spa_meta_control` embeds `spa_pod_sequence`.
- **Integration role:** Extends raw buffer memory with portable side-channel semantics required by media graph scheduling, rendering hints, input cursor updates, and explicit synchronization.
- **Risks/edge cases:**
  - `spa_meta_for_each` depends on correct `size`; malformed metadata can overrun if producer sets invalid size.
  - Cursor/bitmap offsets are intra-struct offsets; must validate `>= sizeof(...)` before dereference.
  - Sync timeline metadata requires extra negotiated fds; using struct without fd contract causes unusable sync points.
- **Study notes:** Map each meta type to negotiation parameters (`metaType`) and to consumer behavior to understand which metadata is mandatory vs optional in specific pipelines.

## `sources/multimedia/pipewire/spa/include/spa/buffer/type-info.h`

- **Purpose:** Provides SPA type-introspection tables and string namespaces for buffer-related enums and metadata identifiers.
- **Important symbols/config:**
  - Type info namespace macros: `SPA_TYPE_INFO_Buffer`, `...Data...`, `...Meta...`.
  - Tables: `spa_type_data_type`, `spa_type_meta_videotransform_type`, `spa_type_meta_type`.
  - Includes specialized bases for fd-backed data and meta subcategories (region/array/transform).
- **Dependencies:** Pulls numeric constants from `buffer.h` and `meta.h`, plus `spa/utils/type.h` (`struct spa_type_info`, `SPA_TYPE_*` tokens).
- **Integration role:** Supports reflective tooling/serialization/debugging layers that need stable mappings from numeric IDs to typed names.
- **Risks/edge cases:**
  - Static tables must be kept in sync with enum additions; missing entries silently degrade introspection quality.
  - Name hierarchy is string-convention based; downstream code may rely on exact prefixes.
- **Study notes:** Check where `spa_type_info` walkers are used (pod/type systems, logging, negotiation dumps) to see runtime impact when extending buffer/meta enums.

