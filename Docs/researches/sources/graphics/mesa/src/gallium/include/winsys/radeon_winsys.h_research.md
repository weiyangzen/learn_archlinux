# Research: sources/graphics/mesa/src/gallium/include/winsys/radeon_winsys.h

Source group: `group-021218-5860955fa472`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/include/winsys/radeon_winsys.h`

### Purpose
Public Gallium winsys contract for Radeon drivers. It defines:
- Buffer object domains/flags and canonicalization rules.
- Command submission and synchronization interfaces.
- Surface metadata/layout hooks.
- Backend factory entry points (`amdgpu_winsys_create`, `radeon_drm_winsys_create`).

This is an interface boundary, not an implementation.

### Important symbols and configuration
- Flush/control flags:
  - `RADEON_FLUSH_*` (including secure-submission toggle and immediate-next-IB behavior).
  - `RADEON_FLUSH_ASYNC_START_NEXT_GFX_IB_NOW` combines Gallium async flush with Radeon behavior.
- Memory placement and BO policy:
  - `enum radeon_bo_domain` (`GTT`, `VRAM`, `GDS`, `OA`, `DOORBELL`).
  - `enum radeon_bo_flag` (CPU access constraints, sparse, encryption/TMZ, GL2 bypass, no-VMA, etc.).
  - `RADEON_SPARSE_PAGE_SIZE` fixed at 64 KiB.
- Usage/priorities:
  - `RADEON_PRIO_*` bits (0..23) for BO list prioritization.
  - `RADEON_USAGE_*` upper bits for read/write/sync semantics.
- Telemetry/query IDs:
  - `enum radeon_value_id` exposes memory usage, IB counters, clocks, temperature, faults, etc.
- Context/GPU behavior:
  - `enum radeon_ctx_pstate` for stable pstate requests.
  - `enum radeon_feature_id` for legacy feature toggles.
- Core interface object:
  - `struct radeon_winsys` vtable: lifecycle, BO ops, VM reservation/assignment, CS creation/flush/validation, fences/syncobj import-export, surface init, register reads, secure/pstate/userqueue hooks.
- Helper logic in header:
  - Refcount helpers: `radeon_bo_reference`, `radeon_bo_set_reference`, `radeon_bo_drop_reference`.
  - Heap encoding helpers: `radeon_domain_from_heap`, `radeon_flags_from_heap`, `radeon_get_heap_index`.
  - Flag normalization: `radeon_canonicalize_bo_flags`.

### Dependencies
Direct includes:
- `amd/common/ac_cmdbuf_base.h`
- `amd/common/ac_gpu_info.h`
- `amd/common/ac_surface.h`
- `pipebuffer/pb_buffer.h`

Referenced external types/APIs imply dependence on Gallium/pipe infrastructure (`pipe_screen`, `pipe_resource`, `pipe_fence_handle`, `pipe_map_flags`, reset statuses, `pipe_reference`, etc.).

### Integration role
This header is the ABI-like glue between Gallium Radeon frontends and kernel-specific winsys backends:
- Frontend drivers call through `struct radeon_winsys` only.
- Backends implement this vtable for AMDGPU DRM and legacy Radeon DRM.
- It centralizes BO lifetime, VM mapping model, scheduling dependencies, and cross-process sharing/sync semantics.

### Risks and sharp edges
- Bitfield correctness is critical:
  - Priority bits and usage bits share `priority_usage`; misuse can corrupt scheduling intent.
- Canonicalization mutates caller intent:
  - `RADEON_DOMAIN_VRAM_GTT` collapses to `VRAM`; some flags are forcibly added/cleared.
- Allocation-path bifurcation:
  - `radeon_get_heap_index` rejects many flag combos (`SPARSE`, `NO_SUBALLOC`, `DISCARDABLE`, etc.), forcing non-cached allocator paths.
- Explicit sync caveats:
  - `buffer_commit` warns there is no automatic CS synchronization.
  - `buffer_wait(timeout=0)` may be expensive unless `RADEON_USAGE_DISALLOW_SLOW_REPLY` is used.
- Refcount helper assumptions:
  - `radeon_bo_reference` assumes valid non-null objects per calling convention; misuse can crash.
- Backend capability asymmetry:
  - Some calls documented as amdgpu-only or unsupported on amdgpu (`cs_lookup_buffer`), so callers must branch by capability.

### Study notes
- Read in this order:
  1. BO domain/flag enums and `radeon_canonicalize_bo_flags`.
  2. Heap-index conversion helpers (`radeon_get_heap_index` and reverse mapping).
  3. `struct radeon_winsys` grouped by subsystem (BO, VM, CS, sync, surfaces, userqueue).
- Track places where comments define semantic contracts (not enforced by types), especially synchronization and timeout behavior.
- For implementation follow-up, map each vtable function to backend implementations in AMDGPU vs Radeon DRM to identify feature gaps.

