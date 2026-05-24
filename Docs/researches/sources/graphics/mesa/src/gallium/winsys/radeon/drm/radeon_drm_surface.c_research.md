# Research: sources/graphics/mesa/src/gallium/winsys/radeon/drm/radeon_drm_surface.c

Source group: `group-021364-8d1ed0dd4355`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/winsys/radeon/drm/meson.build`
- **Purpose:** Builds `libradeonwinsys` (static) from BO/CS/surface/winsys sources for Gallium Radeon DRM backend.
- **Important symbols/config:** `with_gallium_radeonsi` gates `-DHAVE_GALLIUM_RADEONSI`, extra generated-header dependency, and link to `libamd_common`.
- **Dependencies:** `idep_mesautil`, `dep_libdrm`, optionally `idep_amd_generated_headers` and `libamd_common`.
- **Integration role:** Entry point for compiling this winsys module and wiring include paths/symbol visibility.
- **Risks:** Build-time feature skew if `with_gallium_radeonsi` doesn’t match runtime expectations.
- **Study notes:** This file defines the module boundary; check this first when tracing missing symbols or conditional code paths.

## FILE: `sources/graphics/mesa/src/gallium/winsys/radeon/drm/radeon_drm_bo.c`
- **Purpose:** Core BO lifecycle: create/destroy/map/unmap/wait, import/export handles, userptr, slab suballocation, VM VA management, metadata tiling IOCTLs.
- **Important symbols/config:** `radeon_winsys_bo_create`, `radeon_create_bo`, `radeon_bo_wait`, `radeon_bomgr_find_va/free_va`, `radeon_bo_get/set_metadata`, `radeon_drm_bo_init_functions`; flags/domains logic (`RADEON_FLAG_*`, `RADEON_DOMAIN_*`), VM path via `r600_has_virtual_memory`.
- **Dependencies:** DRM ioctls (`DRM_RADEON_GEM_*`, `DRM_IOCTL_GEM_*`), pb cache/slabs, Mesa hash tables, util threading/time/mmap.
- **Integration role:** Implements `radeon_winsys` buffer vtable used by command submission and higher Gallium drivers.
- **Risks:** Concurrency-sensitive counters/locks (`num_active_ioctls`, fence arrays, handle hash maps), VA hole fragmentation, potential leak of VA space on allocation failure (`FIXME` comment), busy-wait timeouts.
- **Study notes:** Track dual BO model (`real` handle-backed vs `slab` entry) first; many branches pivot on `bo->handle == 0`.

## FILE: `sources/graphics/mesa/src/gallium/winsys/radeon/drm/radeon_drm_bo.h`
- **Purpose:** Defines Radeon BO data structures and BO/slab API surface.
- **Important symbols/config:** `struct radeon_bo` union (`real` cache/map state vs `slab` suballoc state), `num_cs_references`, `num_active_ioctls`; `radeon_ws_bo_reference` helper.
- **Dependencies:** `radeon_drm_winsys.h`, `pb_slab`, thread primitives.
- **Integration role:** Shared contract between BO management and CS submission code.
- **Risks:** Lifetime/refcount correctness is spread across helpers; misuse of `radeon_ws_bo_reference` can corrupt typed pointers.
- **Study notes:** Keep mental model of reference ownership and slab fence lists before modifying CS/BO interactions.

## FILE: `sources/graphics/mesa/src/gallium/winsys/radeon/drm/radeon_drm_cs.c`
- **Purpose:** Command stream implementation replacing libdrm CS path; relocation tracking, validation, flush/submit, fence handling, context reset reporting.
- **Important symbols/config:** `radeon_drm_cs_add_buffer`, `radeon_drm_cs_validate`, `radeon_drm_cs_flush`, double-buffered `csc1/csc2`, reloc hash (`reloc_indices_hashlist`), async submit queue integration.
- **Dependencies:** BO layer (`radeon_drm_bo.h`), DRM CS ioctl, util queue/fence/time/atomics.
- **Integration role:** Implements `radeon_winsys` CS/fence vtable and mediates BO usage domains/priorities for kernel submission.
- **Risks:** Complex synchronization across async submit and slab fences; validation rollback path must keep refcounts consistent; SDMA duplicate-reloc special case is easy to break.
- **Study notes:** Follow lifecycle per flush: build `csc` -> swap -> submit `cst` -> completion cleanup; most race-prone logic sits there.

## FILE: `sources/graphics/mesa/src/gallium/winsys/radeon/drm/radeon_drm_cs.h`
- **Purpose:** CS private structs and inline reference-query helpers.
- **Important symbols/config:** `struct radeon_cs_context`, `struct radeon_drm_cs`, `radeon_bo_is_referenced_by_cs*` helpers, `radeon_lookup_buffer` declaration.
- **Dependencies:** BO header, DRM CS structs.
- **Integration role:** Shared internal API between CS implementation and BO map/wait paths needing CS-reference checks.
- **Risks:** Inline shortcuts depend on `num_cs_references` heuristics; stale assumptions here can cause missed sync.
- **Study notes:** Read with `radeon_drm_cs.c`; field semantics (especially `slab_buffers` + hashlist) are defined by implementation behavior.

## FILE: `sources/graphics/mesa/src/gallium/winsys/radeon/drm/radeon_drm_surface.c`
- **Purpose:** Winsys-facing surface initialization bridge: converts Gallium `radeon_surf` <-> libdrm `radeon_surface`, computes SI-era FMASK/CMASK/HTILE layout extras.
- **Important symbols/config:** `radeon_winsys_surface_init`, conversion helpers (`surf_winsys_to_drm`, `surf_drm_to_winsys`), `si_compute_cmask`, `si_compute_htile`.
- **Dependencies:** `radeon_surface.h` allocator logic, format helpers, `radeon_info` tiling parameters.
- **Integration role:** Connects generic resource descriptions to concrete tiling/layout metadata consumed by BO metadata and rendering paths.
- **Risks:** Generation-conditional logic (especially `DRV_SI` paths) and alignment math can silently mis-size auxiliary buffers.
- **Study notes:** Distinguish “surface allocator result” from “winsys-added metadata allocations” (`meta/fmask/cmask offsets`).

## FILE: `sources/graphics/mesa/src/gallium/winsys/radeon/drm/radeon_drm_winsys.c`
- **Purpose:** Winsys bootstrap and teardown: DRM capability probing, GPU family mapping, feature flags, queue/cache/slab/surface-manager setup, shared FD-instance management.
- **Important symbols/config:** `do_winsys_init`, `radeon_drm_winsys_create`, `radeon_winsys_unref`, query hooks (`query_info/query_value/read_registers`), feature ownership (`HyperZ/CMASK`).
- **Dependencies:** DRM info ioctls, pci ID tables, util hash/queue/thread APIs, BO/CS/surface init functions.
- **Integration role:** Root object wiring all winsys vtables and resources; single source of hardware capability state (`radeon_info`).
- **Risks:** Large hardware matrix with many fallback defaults; incorrect capability detection propagates widely. FD table lifetime and mutex discipline are critical.
- **Study notes:** Start debugging from `radeon_drm_winsys_create`: it defines all subsystem initialization order and failure unwinding.

## FILE: `sources/graphics/mesa/src/gallium/winsys/radeon/drm/radeon_drm_winsys.h`
- **Purpose:** Declares `radeon_drm_winsys` state and core constants for this backend.
- **Important symbols/config:** `enum radeon_generation`, slab size logs, VM heaps (`vm32/vm64`), BO tracking hash tables, ownership mutexes, CS queue.
- **Dependencies:** public `radeon_winsys`, pb cache/slab, queue/list, DRM uapi.
- **Integration role:** Shared state contract across BO/CS/surface/winsys modules.
- **Risks:** Struct is highly shared and mutable; field coupling (locks + hash tables + counters) makes refactors risky.
- **Study notes:** Use as map of cross-file ownership boundaries and lock domains.

## FILE: `sources/graphics/mesa/src/gallium/winsys/radeon/drm/radeon_surface.c`
- **Purpose:** Legacy Radeon surface layout engine (R6xx/EG/SI/CIK): validates requests, selects tiling params, computes per-mip offsets/pitches/sizes/alignment.
- **Important symbols/config:** family-specific init/best functions (`r6_*`, `eg_*`, `si_*`, `cik_*`), `radeon_surface_manager_new`, `radeon_surface_init`, `radeon_surface_best`; extensive tile-mode decode macros.
- **Dependencies:** DRM `RADEON_INFO_*` queries, pci ID includes, shared `radeon_surface.h` ABI.
- **Integration role:** Backend allocator used by winsys surface bridge to derive concrete memory layout compatible with kernel/hardware expectations.
- **Risks:** Dense generation-specific math and conditionals; subtle alignment or tile-mode mistakes can cause rendering corruption/hangs.
- **Study notes:** Read by generation path; don’t treat as one algorithm. Entry dispatch in `radeon_surface_manager_new` is the key guide.

## FILE: `sources/graphics/mesa/src/gallium/winsys/radeon/drm/radeon_surface.h`
- **Purpose:** Public interface/types for the surface layout library.
- **Important symbols/config:** surface flags/mode/type bitfields (`RADEON_SURF_*`), `struct radeon_surface_level`, `struct radeon_surface`, API (`manager_new/free`, `surface_init/best`).
- **Dependencies:** standard integer types only (portable ABI header style).
- **Integration role:** Contract between winsys code and standalone surface allocator implementation.
- **Risks:** Bitfield misuse or inconsistent flag combinations can route to invalid layout paths; ABI-like struct evolution must stay compatible.
- **Study notes:** Keep this header open while reading `radeon_surface.c`; many assumptions are encoded in flag semantics.

