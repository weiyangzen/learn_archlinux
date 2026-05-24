# Research: sources/graphics/mesa/src/gallium/drivers/iris/iris_resource.c

Source group: `group-021051-7ddd15bc7da4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/iris/iris_resource.c`
- **Purpose:** Core Iris resource lifecycle and access logic for buffers/images: creation, import/export (dma-buf/GEM/memobj/userptr), aux compression setup (CCS/MCS/HiZ), CPU/GPU map paths, invalidation/reallocation, and Gallium screen/context resource hook wiring.
- **Important symbols/configuration:** `modifier_is_supported`, `select_best_modifier`, `iris_resource_configure_main`, `iris_resource_configure_aux`, `iris_resource_init_aux_buf`, `iris_transfer_map`, `iris_resource_get_handle`, `iris_resource_get_param`, `iris_flush_resource`; modifier priority tables and many `PIPE_BIND_*`/usage flags; Xe2+ behavior changes (`devinfo->ver >= 20`) for aux/compression decisions.
- **Dependencies:** Heavy coupling to ISL (`isl_surf_*`, aux usage/state), bufmgr/BO APIs (`iris_bo_*`, `iris_bufmgr_*`), Gallium transfer helper (`u_transfer_helper_*`), BLORP copy path (`iris_copy_region`), and Intel device info/workarounds/debug flags.
- **Integration role:** Serves as the resource backend used by `iris_screen`/`pipe_context`; exports function pointers via `iris_init_screen_resource_functions` and `iris_init_resource_functions`; bridges Gallium abstractions to Intel memory layout + KMD handle semantics.
- **Risks:** Complex feature matrix by GPU generation/modifier/format can regress sharing or compression correctness; aux disable-on-export paths are subtle (explicit flush vs implicit); staged vs direct mapping and busy checks are concurrency-sensitive; plane handling for multi-planar + clear-color planes is fragile if assumptions drift.
- **Study notes:** Trace the flow in this order: `resource_create*` -> `configure_main` -> `configure_aux` -> BO alloc/layout offsets -> map/unmap/export. Pay attention to `external_format`/`mod_info` state transitions and when aux state map is created/disabled.

### `sources/graphics/mesa/src/gallium/drivers/iris/iris_resource.h`
- **Purpose:** Public Iris resource model and API surface for resource state, aux tracking, surface/view state containers, transfer objects, and access/resolve helpers.
- **Important symbols/configuration:** `struct iris_resource` (main `surf`, `bo`, `offset`, `aux` sub-struct, `external_format`, `mod_info`, damage tracking), memzone flags (`IRIS_RESOURCE_FLAG_*`), `iris_resource_prepare_access`/`finish_write`, aux state getters/setters, texture/render/image aux usage helpers.
- **Dependencies:** Gallium `pipe_*`, threaded context transfer, util range tracking, ISL formats/aux types, bufmgr BO types.
- **Integration role:** Contract layer between resource implementation and other Iris modules (draw/clear/blit/state). Defines what other subsystems assume about compression state and resource identity.
- **Risks:** `iris_resource` carries many invariants (aux pointers/offsets/state consistency); misuse of raw access helpers can desync aux state tracking.
- **Study notes:** Treat this header as the canonical resource invariant map; cross-check every writer of `aux.usage`, `aux.state`, and `external_format/mod_info`.

### `sources/graphics/mesa/src/gallium/drivers/iris/iris_screen.c`
- **Purpose:** Screen/device initialization and capability publication: creates `iris_screen`, detects kernel/device features, sets Gallium `pipe_screen` callbacks/caps, initializes compiler/cache/queues, and handles teardown.
- **Important symbols/configuration:** `genX_call` dispatch macro (per `verx10`), `iris_screen_create`, `iris_init_screen_caps`, `iris_init_shader_caps`, `iris_init_compute_caps`, `iris_detect_kernel_features`; driconf parsing (`bo_reuse`, throttle/workaround/prefetch/threaded-context flags).
- **Dependencies:** bufmgr + Intel device info/GEM helpers, util queue/slab/disk cache, compiler setup, monitor/perf/fence/resource subsystems, glsl singleton, transfer helper.
- **Integration role:** Top-level wiring point: installs screen hooks (format support, resource funcs, context creation, timestamp, memory info, damage region), and initializes generation-specific state blocks used later by command emission.
- **Risks:** Capability mismatches can cause API-visible regressions; kernel feature gating (context isolation/protected context/syncobj) is critical; thread count heuristics affect compile latency/throughput.
- **Study notes:** Follow `iris_screen_create` linearly; it is the runtime dependency graph for the whole driver instance.

### `sources/graphics/mesa/src/gallium/drivers/iris/iris_screen.h`
- **Purpose:** Declares global Iris screen state and generation vtable interfaces, plus shared constants and screen-level APIs.
- **Important symbols/configuration:** `struct iris_vtable` (gen-specific ops including state upload, register/memory ops, rebind, shader key population), `struct iris_screen` fields (FDs, `devinfo`, `isl_dev`, `bufmgr`, driconf, kernel feature bits, shader queue, workaround BOs), constants like `IRIS_MAX_TEXTURES`, `IRIS_MAP_BUFFER_ALIGNMENT`.
- **Dependencies:** Gallium screen API, Intel device/ISL/virtio, Iris binder/measure/resource subsystems.
- **Integration role:** Defines ABI between generic Iris code and generation-specific implementations (`gfx8/gfx9/...`), and shared screen object lifetime/refcount semantics.
- **Risks:** Vtable completeness/compatibility across generations is essential; incorrect feature bit interpretation can break protected context/sync flows.
- **Study notes:** Pair this header with `iris_screen.c` and per-gen `init_screen_state` implementations to understand runtime dispatch boundaries.

### `sources/graphics/mesa/src/gallium/drivers/iris/iris_utrace.c`
- **Purpose:** Implements u_trace/intel_ds timestamp tracing for Iris batches, including timestamp BO allocation, command emission for TS capture, readback normalization, and flush queue integration.
- **Important symbols/configuration:** `union iris_utrace_timestamp` (multiple hardware layouts), `iris_utrace_record_ts`, `iris_utrace_read_ts`, `iris_utrace_flush`, `iris_utrace_init`, `iris_utrace_pipe_flush_bit_to_ds_stall_flag`.
- **Dependencies:** `u_trace_gallium`, Intel driver DS (`intel_ds_*`), batch vtable hooks (`rewrite_compute_walker_pc`, register stores), BO map/wait APIs.
- **Integration role:** Hooks tracing into each batch queue; supports end-of-pipe and compute-walker post-sync timestamp capture; translates pipe-control flush bits into DS stall taxonomy.
- **Risks:** Timestamp format reconstruction is generation-sensitive; 32-bit post-sync rollover reconstruction relies on ordered reads; incorrect flush-bit mapping impacts tooling diagnostics.
- **Study notes:** Verify read/write timestamp path symmetry by generation (`ver >= 20` vs `gfx125` layout), then inspect where tracepoints set `INTEL_DS_TRACEPOINT_FLAG_*`.

### `sources/graphics/mesa/src/gallium/drivers/iris/iris_utrace.h`
- **Purpose:** Minimal public interface for Iris utrace lifecycle, flush submission, and flush-flag translation.
- **Important symbols/configuration:** `iris_utrace_init`, `iris_utrace_fini`, `iris_utrace_flush`, `iris_utrace_pipe_flush_bit_to_ds_stall_flag`.
- **Dependencies:** forward declarations for `iris_context`, `iris_batch`, and DS stall enum type.
- **Integration role:** Small boundary header consumed by context/batch code to enable tracing without exposing implementation internals.
- **Risks:** Low by itself; correctness depends on caller sequencing (init/fini/flush timing).
- **Study notes:** Use alongside `iris_utrace.c` to map exactly where tracing is entered in batch submission flow.

### `sources/graphics/mesa/src/gallium/drivers/iris/meson.build`
- **Purpose:** Build orchestration for Iris: source lists, per-hardware-version static libs, final `libiris`, and declared dependency `driver_iris`.
- **Important symbols/configuration:** `files_libiris`; per-gen loop over `['80','90','110','120','125','200','300','350']` with `-DGFX_VERx10`; optional skip of `80` when `with_intel_elk` is off; link set includes `libisl`, `libintel_perf`, and Intel compiler/blorp/decoder deps.
- **Dependencies:** libdrm, valgrind headers, genxml/nir headers, Intel common/dev/compiler/blorp/driver_ds libs, mesautil.
- **Integration role:** Encodes modular split between common Iris code and generation-specialized state/query/blorp code, then exposes one Gallium driver dependency target.
- **Risks:** Build-flag or per-gen dependency drift can silently remove generation support; mismatch between source lists and headers can break link-time gen dispatch.
- **Study notes:** For architecture understanding, map `genX_call` users to per-gen libraries produced here.

