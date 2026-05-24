# Research: sources/graphics/mesa/src/panfrost/lib/kmod/pan_kmod_backend.h

Source group: `group-021739-629306c096cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/panfrost/lib/kmod/meson.build`
- **Purpose:** Builds `pankmod_lib` (static, hidden symbols) from shared kmod abstraction + both backend implementations.
- **Important symbols/configuration:** `libpankmod_lib_files`, `static_library('pankmod_lib', ...)`, `build_by_default: false`, `gnu_symbol_visibility: 'hidden'`, `libpankmod_dep`.
- **Dependencies:** `dep_libdrm`, `idep_mesautil`, `idep_pan_packers`, `libpanfrost_model_dep`, include dirs `inc_include/inc_src/inc_panfrost`.
- **Integration role:** Packaging boundary for panfrost/panthor kernel-mode-driver abstraction used by higher Panfrost userspace code.
- **Risks:** `build_by_default: false` can hide breakage unless explicitly enabled in build targets.
- **Study notes:** Track where `libpankmod_dep` is consumed to understand API exposure vs internal linkage.

### `sources/graphics/mesa/src/panfrost/lib/kmod/pan_kmod.c`
- **Purpose:** Backend-agnostic runtime dispatch and shared BO/device sync lifecycle logic.
- **Important symbols/configuration:** `drivers[]` maps DRM name to ops (`panfrost`, `panthor`); `pan_kmod_dev_create/destroy`; BO refcount/import table (`handle_to_bo`); deferred mmap sync queue with `MAX_PENDING_SYNC_OPS=4096`.
- **Dependencies:** libdrm (`drmGetVersion`, PRIME fd/handle helpers, GEM close), Mesa utils (`util_sparse_array`, `util_dynarray`, atomics, cache ops, mutexes).
- **Integration role:** Core glue that normalizes behavior across different Mali DRM backends and feeds backend vtables.
- **Risks:** Concurrency is subtle (lockless first insertion assumption, refcount races intentionally tolerated); import uses `lseek` for dma-buf size and fails hard on invalid/unsupported fd behavior.
- **Study notes:** Pair with backend `bo_import/bo_free/flush_bo_map_syncs` implementations to validate lifecycle invariants.

### `sources/graphics/mesa/src/panfrost/lib/kmod/pan_kmod.h`
- **Purpose:** Public kmod abstraction API/types for device, VM, BO, sync, flags, and backend vtable contract.
- **Important symbols/configuration:** `struct pan_kmod_ops` (required/optional methods), enums for BO/VM/device flags, `PAN_KMOD_VM_MAP_AUTO_VA`, `PAN_KMOD_VM_MAP_FAILED`, inline wrappers (`bo_export`, `bo_mmap`, `vm_bind`, etc.).
- **Dependencies:** libdrm + many Mesa utility headers (atomics, logging, cache ops, mmap, locks, dynarray, sparse array), includes `kmod/panthor_kmod.h`.
- **Integration role:** Stable interface between frontend Panfrost userspace and backend-specific KMD adapters.
- **Risks:** Large inline surface means behavior changes here propagate broadly; several semantics depend on backend honoring optional ops and flag contracts.
- **Study notes:** Focus on `pan_kmod_ops` requirements and BO flag semantics first; most backend behavior is shaped by this contract.

### `sources/graphics/mesa/src/panfrost/lib/kmod/pan_kmod_backend.h`
- **Purpose:** Internal helper layer for backend implementations (init/cleanup/allocation/object initialization/VM op validation).
- **Important symbols/configuration:** `pan_kmod_dev_init/cleanup`, allocator wrappers, `pan_kmod_bo_init/cleanup`, `pan_kmod_vm_init`, `pan_kmod_vm_op_check`.
- **Dependencies:** `pan_kmod.h`, Mesa sync/container utilities.
- **Integration role:** Reduces duplicated backend boilerplate and enforces shared invariants (locks, arrays, default BO flags, VM op checks).
- **Risks:** `pan_kmod_bo_cleanup` forces global pending-sync flush when BO has pending deferred syncs, which may impact latency unexpectedly.
- **Study notes:** Useful anchor for understanding what each backend must do vs what common helpers already guarantee.

### `sources/graphics/mesa/src/panfrost/lib/kmod/panfrost_kmod.c`
- **Purpose:** Panfrost DRM backend implementing `pan_kmod_ops` for older/legacy panfrost kernel interface.
- **Important symbols/configuration:** `panfrost_query_raw`, property probing with arch/version fallbacks; single-VM model; auto-VA-only mapping; BO create/import/wait/sync/madvise/label; VA range fixed to `[32MB, 4GB)`.
- **Dependencies:** `drm-uapi/panfrost_drm.h`, libdrm ioctls, `pan_props.h` (`pan_arch`), backend helpers.
- **Integration role:** Adapts panfrost-specific ioctls into generic kmod API expected by upper Panfrost code.
- **Risks:** Hard constraints (one VM, full-BO mapping only, no async VM bind path); assert-heavy error paths; known FIXME around missing `DMA_BUF_IOCTL_SYNC` for imported foreign BO cache consistency.
- **Study notes:** Version gates are critical (`>=1.1`, `>=1.3`, `>=1.4`, `>=1.6`); verify runtime behavior under mixed kernel versions.

### `sources/graphics/mesa/src/panfrost/lib/kmod/panthor_kmod.c`
- **Purpose:** Panthor DRM backend with richer VM management, timeline sync integration, and explicit/implicit sync reconciliation.
- **Important symbols/configuration:** `panthor_kmod_vm` auto-VA heap + deferred VA GC list; VM activity sync timeline (`TRACK_ACTIVITY`); BO sync tracking (`read_point/write_point`); complex `panthor_kmod_vm_bind` translation to DRM bind/sync ops.
- **Dependencies:** `drm-uapi/panthor_drm.h`, `drm-uapi/dma-buf.h`, libdrm syncobj APIs, Mesa `util_vma`, list/mutex/time helpers.
- **Integration role:** Main modern backend for panthor; bridges generic kmod API to Panthor async VM bind + synchronization model.
- **Risks:** High complexity in bind/sync/VA-collection paths (easy regression surface); shared-BO sync-file roundtrips are costly; same FIXME about missing explicit dma-buf CPU cache sync for foreign imports.
- **Study notes:** Read `panthor_kmod_vm_bind` with a state-machine lens (mode, auto_va, track_activity, shared vs private BO) to reason about correctness.

### `sources/graphics/mesa/src/panfrost/lib/kmod/panthor_kmod.h`
- **Purpose:** Exposes Panthor-specific extensions not in generic `pan_kmod.h` (sync-point attach/query, VM sync lock API, flush-id and CSIF accessors).
- **Important symbols/configuration:** `panthor_kmod_bo_attach_sync_point`, `panthor_kmod_bo_get_sync_point`, `panthor_kmod_vm_sync_{handle,lock,unlock}`, `panthor_kmod_get_flush_id`, `panthor_kmod_get_csif_props`.
- **Dependencies:** Forward declarations for kmod types and `drm_panthor_csif_info`.
- **Integration role:** Allows Panthor-aware higher layers to access advanced synchronization and HW interface properties.
- **Risks:** Uses `bool` in function signatures without directly including `<stdbool.h>`; relies on transitive includes/order in consumers.
- **Study notes:** Use this header to locate Panthor-only callsites and separate generic kmod flow from backend-specific fast paths.

