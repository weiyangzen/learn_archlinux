# Research: sources/graphics/mesa/src/gallium/winsys/amdgpu/drm/amdgpu_surface.c

Source group: `group-021350-ee7d9ecac2f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/winsys/amdgpu/drm/amdgpu_bo.c`
- **Purpose:** Core BO lifecycle and memory-management implementation for AMDGPU winsys: allocate/map/wait/export/import/destroy, plus slab suballocation and sparse residency management.
- **Important symbols/configuration:** `amdgpu_bo_wait`, `amdgpu_bo_map/unmap`, `amdgpu_bo_create`, `amdgpu_bo_from_handle`, `amdgpu_bo_get_handle`, sparse path (`amdgpu_bo_sparse_create/commit/destroy`), slab path (`amdgpu_bo_slab_alloc/free`). Uses `RADEON_FLAG_*`, `RADEON_DOMAIN_*`, `AMDGPU_VA_OP_*`, `DEBUG_SPARSE_COMMITS`.
- **Dependencies:** `ac_drm_*` BO/VA/metadata ioctls, fence helpers from `amdgpu_cs`, pb cache/slabs, Mesa util atomics/mutexes/hash tables/lists/time.
- **Integration role:** Implements most `radeon_winsys` buffer callbacks via `amdgpu_bo_init_functions`; synchronization bridges BO state with CS/fence rings and userqueue VM timeline syncobj.
- **Risks:** High synchronization complexity (`bo_fence_lock`, `commit_lock`, `bo_export_table_lock`, `vm_ioctl_lock`), shared-vs-local fence semantics (`alt_fence`, shared BO wait fallback), sparse allocator fragmentation/linear best-fit cost, correctness depends on strict refcount + `num_active_ioctls` invariants.
- **Study notes:** Trace 3 paths separately: real BO, slab entry BO, sparse BO. Then trace userqueue-specific VM timeline behavior in `amdgpu_bo_va_op_common` and shared-handle flows (`from_handle`/`get_handle`).

### `sources/graphics/mesa/src/gallium/winsys/amdgpu/drm/amdgpu_bo.h`
- **Purpose:** BO type system/data structures and low-level inline helpers for fence tracking, type casting, and BO references.
- **Important symbols/configuration:** `enum amdgpu_bo_type`, `amdgpu_winsys_bo`, `amdgpu_bo_real`, `amdgpu_bo_sparse`, `amdgpu_bo_slab_entry`, `get_fence_from_ring`, `add_seq_no_to_list`, `pick_latest_seq_no`.
- **Dependencies:** `amdgpu_winsys.h`, `pb_slab`, `radeon_bo_*` ref helpers.
- **Integration role:** Contract layer used by both BO and CS implementations; defines how per-BO queue sequence numbers map to queue fence rings.
- **Risks:** Fence-ring lookup logic relies on wraparound-safe sequence arithmetic and valid mask maintenance; misuse of type helpers can corrupt memory assumptions.
- **Study notes:** Understand `NUM_BO_LIST_TYPES` collapsing reusable-real types into `REAL` list semantics, and `alt_fence` as special path for IPs without practical per-queue seqno tracking.

### `sources/graphics/mesa/src/gallium/winsys/amdgpu/drm/amdgpu_cs.cpp`
- **Purpose:** Command submission engine: contexts, IB allocation/chaining/padding, fence creation/wait/export/import, dependency resolution, kernel-queue and userqueue submits.
- **Important symbols/configuration:** `amdgpu_fence_*`, `amdgpu_ctx_*`, `amdgpu_cs_flush`, `amdgpu_cs_check_space`, templated `amdgpu_cs_submit_ib<queue_type>`, queue modes `KERNELQ/KERNELQ_ALT_FENCE/USERQ`, `IB_MAX_SUBMIT_BYTES`.
- **Dependencies:** BO layer (`amdgpu_bo_*`), DRM submit ioctls/chunks/syncobjs/userq ioctls, util_queue async submit thread, PM4 packet macros for userq packet stream.
- **Integration role:** Central scheduler/synchronizer tying BO usage, per-queue fence rings, syncobj dependencies, and actual kernel/userqueue submission.
- **Risks:** Most bug-prone area: dependency construction across BO types, dual-CS-context swap model, async flush lifecycle, error-to-reset-status mapping, userq packet sequencing/barrier correctness.
- **Study notes:** Read in order: add-buffer path -> flush path -> submit template path; then compare kernelq vs userq dependency handling and why `alt_fence` exists.

### `sources/graphics/mesa/src/gallium/winsys/amdgpu/drm/amdgpu_cs.h`
- **Purpose:** Shared CS/fence/context declarations and inline reference/lookup helpers.
- **Important symbols/configuration:** `amdgpu_ctx`, `amdgpu_cs`, `amdgpu_cs_context`, `amdgpu_fence`, `amdgpu_ib`, `BUFFER_HASHLIST_SIZE`, `amdgpu_csc_get_current/submitted/swap`, `get_buf_list_idx`.
- **Dependencies:** `amdgpu_bo.h`, DRM UAPI types, Mesa memory helpers.
- **Integration role:** ABI between C and C++ winsys units; formalizes in-memory state used by submit thread and front-end emit path.
- **Risks:** Inline ref helpers assume strict call invariants; misordered ref/drop across async submission can leak or UAF.
- **Study notes:** Map `csc[2]` double-buffering concept first; then inspect how hashlist hints accelerate repeated BO lookup.

### `sources/graphics/mesa/src/gallium/winsys/amdgpu/drm/amdgpu_surface.c`
- **Purpose:** Surface layout/tiling initialization and coordinate-to-address translation wrapper around addrlib.
- **Important symbols/configuration:** `amdgpu_surface_sanity`, `amdgpu_surface_init`, `amdgpu_surface_offset_from_coord`.
- **Dependencies:** `ac_compute_surface`, `ac_surface_addr_from_coord`, texture format helpers.
- **Integration role:** Supplies winsys surface callbacks consumed by drivers for texture/image memory layout.
- **Risks:** Strict target/dimension sanity checks reject invalid resources; incorrect metadata propagation across gfx generations can mis-tile surfaces.
- **Study notes:** Compare gfx9+ vs legacy config fields to see generation-specific layout knobs.

### `sources/graphics/mesa/src/gallium/winsys/amdgpu/drm/amdgpu_userq.c`
- **Purpose:** Userqueue setup/teardown and auxiliary packet initialization paths (preamble/shadowing), plus optional queue progress logging.
- **Important symbols/configuration:** `amdgpu_userq_init/deinit`, `amdgpu_userq_ring_init`, `amdgpu_userq_submit_cs_preamble_ib_once`, `amdgpu_userq_f32_init_reg_shadowing`, `amdgpu_userq_start_job_log_thread`.
- **Dependencies:** BO allocation/mapping, DRM userqueue create/wait/signal primitives, PM4 packet macros from `amdgpu_userq.h`.
- **Integration role:** Initializes per-IP userqueue state used by CS userq submission path in `amdgpu_cs.cpp`; ensures VM mappings are timeline-synchronized before queue creation.
- **Risks:** Threaded logging lifetime, lock coverage around one-time setup flags, resource cleanup on partial init failures.
- **Study notes:** Focus on `vm_timeline_point_to_wait` accumulation; it explains correctness link between VM map completion and userq job execution.

### `sources/graphics/mesa/src/gallium/winsys/amdgpu/drm/amdgpu_userq.h`
- **Purpose:** Userqueue constants, packet-construction macros, and `amdgpu_userq` state struct.
- **Important symbols/configuration:** `AMDGPU_USERQ_RING_SIZE*`, `AMDGPU_USERQ_DOORBELL_INDEX`, packet macros `amdgpu_pkt_begin/add_dw/end`, per-IP union fields.
- **Dependencies:** Shared winsys/BO types and `amd_ip_type`.
- **Integration role:** Macro DSL used by submit path to emit ring packets; defines persistent queue memory objects and pointers.
- **Risks:** Macro-based ring writes require strict calling pattern and lock discipline; wraparound/assert logic is safety-critical.
- **Study notes:** Verify packet macros with `next_wptr` semantics before reading userq submit code.

### `sources/graphics/mesa/src/gallium/winsys/amdgpu/drm/amdgpu_winsys.c`
- **Purpose:** Top-level winsys creation, deduplication, initialization, teardown, and common query/control callbacks.
- **Important symbols/configuration:** `amdgpu_winsys_create`, global `dev_tab`, `do_winsys_init/deinit`, `amdgpu_query_value`, `amdgpu_winsys_unref/destroy`.
- **Dependencies:** libdrm device init/query APIs, util hash/mutex/queue, BO/CS/userq/surface init hooks.
- **Integration role:** Entry point used by Gallium drivers; wires function tables and shares one `amdgpu_winsys` per GPU device cookie while supporting multiple screen winsys FDs.
- **Risks:** Cross-FD/KMS-handle correctness is subtle; global device table lifetime and lock ordering must remain consistent to avoid reuse/destruction races.
- **Study notes:** Read the long comment on file descriptions carefully; it explains why per-screen `kms_handles` cache exists and many handle-export paths behave as they do.

### `sources/graphics/mesa/src/gallium/winsys/amdgpu/drm/amdgpu_winsys.h`
- **Purpose:** Master winsys data model for queues, fence rings, stats, caches/slabs, screen linkage, and synchronization primitives.
- **Important symbols/configuration:** `amdgpu_screen_winsys`, `amdgpu_winsys`, `amdgpu_queue`, `AMDGPU_FENCE_RING_SIZE`, `enum amdgpu_queue_index`, `uint_seq_no`, `amdgpu_seq_no_fences`.
- **Dependencies:** pb cache/slab, util queue/mutex, radeon winsys base, `amdgpu_userq.h`.
- **Integration role:** Shared state backing every BO/CS/userq operation; defines the queue/fence model used throughout.
- **Risks:** Sequence-number wraparound and ring-size assumptions are central; incorrect updates can stall reclamation or break sync.
- **Study notes:** Internal comments are high value and describe core invariants; treat this file as architecture reference before diving into implementation files.

### `sources/graphics/mesa/src/gallium/winsys/amdgpu/drm/meson.build`
- **Purpose:** Build definition for static `libamdgpuwinsys`.
- **Important symbols/configuration:** Conditional `-DHAVE_AMDGPU_VIRTIO`, source file list, include dirs, dependencies (`libdrm_amdgpu`, generated headers, mesautil), hidden symbol visibility.
- **Dependencies:** Meson build graph, addrlib static link.
- **Integration role:** Collects BO/CS/surface/userq/winsys units into Gallium AMDGPU winsys library.
- **Risks:** Feature macro gating (`with_amdgpu_virtio`) changes code paths and assertions at compile time.
- **Study notes:** Use this file to confirm translation-unit boundaries and which headers are internal vs exported through winsys interfaces.

