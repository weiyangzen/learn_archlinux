# Research: sources/graphics/wlroots/types/buffer/readonly_data.c

Source group: `group-022315-afab2ab8ba5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wlroots/types/buffer/buffer.c`
- **Purpose**: Core `wlr_buffer` lifecycle and capability dispatch layer (init/finish, lock/drop/unlock, dmabuf/shm/data-ptr access, opacity/format helpers).
- **Important symbols/config**: `wlr_buffer_init`, `wlr_buffer_finish`, `wlr_buffer_drop`, `wlr_buffer_lock`, `wlr_buffer_unlock`, `wlr_buffer_begin_data_ptr_access`, `wlr_buffer_end_data_ptr_access`, `wlr_buffer_is_opaque`, `buffer_get_drm_format`; invariants via `assert` on impl hooks and access state.
- **Dependencies**: Wayland signals/lists (`wl_signal_*`), DRM fourcc (`DRM_FORMAT_*`), pixel alpha check (`pixel_format_has_alpha`), addon set API.
- **Integration role**: Base contract used by concrete buffer backends (`client`, `dmabuf`, `readonly_data`); emits `destroy`/`release` events and defers actual free to backend `impl->destroy`.
- **Risks**: Mispaired begin/end access; drop/unlock ordering bugs; reliance on asserts (debug-time enforcement); opacity fast-path special-case only for 1x1 `ARGB8888`.
- **Study notes**: Destruction is two-phase (`drop` + no locks). `release` fires when lock count reaches zero, independent of final destruction.

## `sources/graphics/wlroots/types/buffer/client.c`
- **Purpose**: Wraps a source `wlr_buffer` plus renderer texture as a `wlr_client_buffer`, forwarding buffer access and enabling texture updates with damage.
- **Important symbols/config**: `client_buffer_impl`; `wlr_client_buffer_create`; `wlr_client_buffer_apply_damage`; destroy/source/renderer listeners (`source_destroy`, `renderer_destroy`); `n_ignore_locks` logic in damage apply gating.
- **Dependencies**: `wlr_texture_from_buffer`, `wlr_texture_update_from_buffer`, renderer destroy event, source buffer destroy event, `wlr_buffer_*` core API.
- **Integration role**: Bridge between protocol/client-provided buffer data and renderer texture lifetime; keeps buffer alive until safe release (`lock` then immediate `drop` pattern).
- **Risks**: Null `source`/`texture` after async destroys; update denied when extra locks exist; listener cleanup correctness is critical to avoid stale links.
- **Study notes**: Accessors (`get_dmabuf`, `get_shm`, data-ptr access) are pure forwarders to `source` when present.

## `sources/graphics/wlroots/types/buffer/dmabuf.c`
- **Purpose**: Concrete `wlr_buffer` implementation backed by `wlr_dmabuf_attributes`.
- **Important symbols/config**: `dmabuf_buffer_impl`; `dmabuf_buffer_create`; `dmabuf_buffer_get_dmabuf`; `dmabuf_buffer_drop`; `saved` flag and `wlr_dmabuf_attributes_copy/finish`.
- **Dependencies**: Core `wlr_buffer_*`; dmabuf attribute copy/finalize helpers; logging.
- **Integration role**: Provides exportable DMA-BUF metadata to consumers while handling drop semantics safely if still locked.
- **Risks**: Copy failure during drop while locked causes metadata invalidation (`n_planes=0` via zeroed struct path), reducing later access; ownership/lifetime of fds depends on correct save/finish flow.
- **Study notes**: If unlocked at drop time, no save-copy path is needed; backend destroy handles cleanup only when `saved` was set.

## `sources/graphics/wlroots/types/buffer/readonly_data.c`
- **Purpose**: Read-only CPU-memory-backed buffer implementation exposing data pointer access for reads only.
- **Important symbols/config**: `readonly_data_buffer_impl`; `readonly_data_buffer_create`; `readonly_data_buffer_begin_data_ptr_access`; `readonly_data_buffer_drop`; `saved_data` fallback.
- **Dependencies**: Core buffer API, malloc/memcpy/free, logging (`wlr_log_errno`).
- **Integration role**: Simple software buffer path for immutable pixel data; supports continued safe reads after producer drop by copying when locked.
- **Risks**: On copy-allocation failure during locked drop, `data` is nulled permanently to prevent UAF, causing future access failures; size uses `stride * height` (overflow concerns are not guarded here).
- **Study notes**: Write access is explicitly rejected; end-access is a no-op by design.

## `sources/graphics/wlroots/types/buffer/resource.c`
- **Purpose**: Registry and conversion path from Wayland `wl_resource` (`wl_buffer`) to internal `wlr_buffer`.
- **Important symbols/config**: global `buffer_resource_interfaces` (`wl_array`), `wlr_buffer_register_resource_interface`, `wlr_buffer_try_from_resource`, interface hooks `is_instance`/`from_resource`.
- **Dependencies**: Wayland server protocol/resource APIs, wl_array iteration, core `wlr_buffer_lock`.
- **Integration role**: Extensible dispatch layer for multiple wl_buffer-backed implementations; central entrypoint for “resource -> locked `wlr_buffer`”.
- **Risks**: Global mutable registry has no visible synchronization; unknown/unregistered types return errors; duplicate registration only logged/debug-handled.
- **Study notes**: `try_from_resource` first validates resource class equals `wl_buffer`; returned buffer is already locked, so callers must `unlock`.

