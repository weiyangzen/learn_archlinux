# Research: sources/graphics/drm/freedreno/libdrm_freedreno.pc.in

Source group: `group-020518-bee7f31c02b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/drm/freedreno/freedreno-symbols.txt`
- **Purpose:** Export allowlist for ABI/symbol checks; defines the public surface of `libdrm_freedreno`.
- **Important symbols/config:** Covers device lifecycle (`fd_device_*`), pipe lifecycle/queries (`fd_pipe_*`), BO lifecycle/import/export/mapping (`fd_bo_*`), and ringbuffer submission/reloc APIs (`fd_ringbuffer_*`).
- **Dependencies:** Used by Meson `symbols_check` test to compare built library exports against expected list.
- **Integration role:** Acts as ABI guardrail so internal refactors do not accidentally add/remove exported symbols.
- **Risks:** If implementations diverge from this list, CI/build tests fail; if list is stale, accidental ABI breaks can slip in or legitimate new API cannot ship.
- **Study notes:** Keep this file synchronized whenever adding/removing public functions in headers or C files.

## `sources/graphics/drm/freedreno/freedreno_bo.c`
- **Purpose:** Core buffer-object management: allocation, import/export, mapping, naming, refcounting, and destruction.
- **Important symbols/config:** `fd_bo_new`, `fd_bo_from_handle/name/dmabuf`, `fd_bo_dmabuf`, `fd_bo_map`, `fd_bo_cpu_prep/fini`, `fd_bo_del`; internal handle/name hash tables and BO reuse mode (`NO_CACHE/BO_CACHE/RING_CACHE`).
- **Dependencies:** Relies on backend ops via `fd_bo_funcs` and `fd_device_funcs`, libdrm GEM/Prime ioctls, shared `table_lock`, and BO cache helpers.
- **Integration role:** Central BO identity layer preventing duplicate “evil twin” wrappers for same GEM handle/name and routing BOs into cache or final destroy path.
- **Risks:** Global lock contention; size inference in `fd_bo_from_dmabuf` uses `lseek` (can fail for some FDs); cache-state transitions (`bo_reuse`) are subtle and easy to regress; TODO around bucket-list/table interaction hints potential maintenance hazard.
- **Study notes:** Track lock/refcount ordering carefully (`fd_bo_del` + `fd_device_del_locked`), and follow import paths to understand dedup semantics.

## `sources/graphics/drm/freedreno/freedreno_bo_cache.c`
- **Purpose:** Time/bucket-based BO reuse cache to reduce allocation/mmap/madvise overhead.
- **Important symbols/config:** `fd_bo_cache_init`, `fd_bo_cache_alloc`, `fd_bo_cache_free`, `fd_bo_cache_cleanup`; bucket sizing strategy (coarse vs fine) up to 64 MiB; idle check via `fd_bo_cpu_prep(...NOSYNC)`.
- **Dependencies:** Uses shared `table_lock`, BO backend `madvise`, list utilities, and `bo_del` from BO module.
- **Integration role:** Connected to device-owned caches (`bo_cache`, `ring_cache`) and BO lifecycle in `fd_bo_del`/`bo_new`.
- **Risks:** Locking spans cross-file internals; only head-of-bucket candidate is probed (possible missed reuse opportunities); stale/invalidated pages require retry path; cache retention heuristic is coarse (>=1s).
- **Study notes:** Understand how cache drops device refs and how cleanup timing interacts with memory pressure and submit latency.

## `sources/graphics/drm/freedreno/freedreno_device.c`
- **Purpose:** Device object creation, backend selection (`msm`/`kgsl`), refcounting, and teardown.
- **Important symbols/config:** `fd_device_new`, `fd_device_new_dup`, `fd_device_ref/del`, `fd_device_version`; kernel version gating (`msm` major must be 1).
- **Dependencies:** libdrm version query/hash tables, BO cache init/cleanup, backend constructors (`msm_device_new`, optional `kgsl_device_new`).
- **Integration role:** Root object for all pipes/BOs; owns fd, lookup tables, and both BO caches.
- **Risks:** Uses a file-local `table_lock` separate from BO module’s global lock name, which is subtle and can complicate concurrency reasoning; incorrect backend/version handling hard-fails device init.
- **Study notes:** Verify lifecycle invariants between device destroy and outstanding BO/pipe refs when auditing race safety.

## `sources/graphics/drm/freedreno/freedreno_drmif.h`
- **Purpose:** Public C API for consumers of `libdrm_freedreno`.
- **Important symbols/config:** Public enums (`fd_pipe_id`, `fd_param_id`, `fd_version`), BO flags and PREP flags, exported function prototypes for device/pipe/BO.
- **Dependencies:** Depends on `xf86drm.h` and stdint types; pairs with implementation files and ringbuffer header.
- **Integration role:** Stable contract boundary between userspace clients (Mesa/etc.) and this library.
- **Risks:** Version enum aliases (`FD_VERSION_MADVISE` and `FD_VERSION_UNLIMITED_CMDS` both `1`) require careful interpretation by callers.
- **Study notes:** Cross-check against `freedreno-symbols.txt` when evaluating ABI/API changes.

## `sources/graphics/drm/freedreno/freedreno_pipe.c`
- **Purpose:** Pipe/channel creation and synchronization/query wrappers.
- **Important symbols/config:** `fd_pipe_new/new2`, `fd_pipe_get_param`, `fd_pipe_wait/_timeout`; priority gating by device version.
- **Dependencies:** Delegates to backend `fd_pipe_funcs` for real behavior.
- **Integration role:** Lightweight abstraction binding command submission context to a device and GPU id.
- **Risks:** Priority validation is strict and version-dependent; misuse can fail at runtime on older kernels/backends.
- **Study notes:** `fd_pipe_new` defaults to priority `1`; compare with backend semantics if debugging queue behavior.

## `sources/graphics/drm/freedreno/freedreno_priv.h`
- **Purpose:** Internal shared definitions for backend/frontend implementation glue.
- **Important symbols/config:** Core structs (`fd_device`, `fd_pipe`, `fd_bo`, caches), function-vtable interfaces (`fd_*_funcs`), debug macros, valgrind instrumentation hooks.
- **Dependencies:** Pulls in libdrm atomics/lists/math, public headers, and DRM headers.
- **Integration role:** Private ABI across all freedreno source units and backend-specific modules (`msm`, optional `kgsl`).
- **Risks:** Internal coupling is high; changing struct layout or vtable contracts can break multiple compilation units; compile-time feature macros (`HAVE_VALGRIND`, `HAS_ATOMIC_OPS`) alter behavior significantly.
- **Study notes:** Start architecture study here: it defines ownership, refcount, caching, and backend dispatch model.

## `sources/graphics/drm/freedreno/freedreno_ringbuffer.c`
- **Purpose:** Ringbuffer lifecycle and submission helpers, including reloc emission and fence-capable flush.
- **Important symbols/config:** `fd_ringbuffer_new_flags/new/new_object`, `fd_ringbuffer_flush/flush2`, `fd_ringbuffer_grow`, `fd_ringbuffer_reloc/reloc2`, `fd_ringbuffer_emit_reloc_ring_full`.
- **Dependencies:** Backend `fd_ringbuffer_funcs` implementations; pipe id/gpu id checks; ringbuffer header inline emit API.
- **Integration role:** Command stream builder/submission bridge between higher-level users and backend submit paths.
- **Risks:** Assertions enforce assumptions (object ring size, gpu_id path, grow support); behavior differs across backends (e.g., grow unsupported on kgsl).
- **Study notes:** Distinguish one-shot vs state-object ringbuffers; `flush2` is key for fence integration.

## `sources/graphics/drm/freedreno/freedreno_ringbuffer.h`
- **Purpose:** Public ringbuffer API and exposed struct for inline emission performance.
- **Important symbols/config:** `fd_ringbuffer` layout, `fd_ringbuffer_flags` (`OBJECT`, `STREAMING`), `fd_reloc`, inline `fd_ringbuffer_emit`.
- **Dependencies:** Includes public DRM IF header; function implementations in ringbuffer C/backends.
- **Integration role:** Gives clients direct write access (`cur` pointer) while preserving lifecycle through API calls.
- **Risks:** Non-opaque struct increases ABI fragility and misuse risk; deprecated markers indicate evolving API surface.
- **Study notes:** Consumers must not assume stable struct size/layout despite visibility; use helper APIs for lifecycle/refcount.

## `sources/graphics/drm/freedreno/libdrm_freedreno.pc.in`
- **Purpose:** `pkg-config` template for downstream build integration.
- **Important symbols/config:** Package name/version, `Libs: -ldrm_freedreno`, include paths (`libdrm`, `freedreno`), `Requires.private: libdrm`.
- **Dependencies:** Substituted at build/install time by Meson/autotools tooling.
- **Integration role:** Enables external projects to discover compile/link flags correctly.
- **Risks:** Incorrect include/lib flags cause consumer build failures or ODR/link issues.
- **Study notes:** Keep synchronized with installed headers and actual dependency graph.

## `sources/graphics/drm/freedreno/meson.build`
- **Purpose:** Build definition for `libdrm_freedreno`, headers, pkg-config metadata, and symbol-export test.
- **Important symbols/config:** Source list (core + `msm` + optional `kgsl`), dependency wiring (`threads`, `rt`, atomic ops, valgrind), install headers, `meson.override_dependency`.
- **Dependencies:** Meson build system, parent `libdrm` target, `symbols_check` utility, `prog_nm`.
- **Integration role:** Assembles all freedreno components into shipped shared library and enforces exported ABI list.
- **Risks:** Feature toggles (`with_freedreno_kgsl`) change compiled surface/backends; missing symbol list updates will fail `freedreno-symbols-check`.
- **Study notes:** This file is the quickest map of module boundaries and backend composition.

