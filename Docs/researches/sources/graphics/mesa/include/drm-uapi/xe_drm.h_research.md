# Research: sources/graphics/mesa/include/drm-uapi/xe_drm.h

Source group: `group-020661-4601e544bbe2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/include/drm-uapi/xe_drm.h`

**Purpose**
- Defines the Xe DRM userspace ABI: ioctl numbers, ioctl payload structs, query schemas, feature enums/flags, and extension-chain conventions.
- Serves as the contract between userspace drivers/runtime (Mesa, media, tooling) and kernel Xe driver.

**Important symbols / configuration**
- IOCTL namespace and mapping:
  - `DRM_XE_*` command indices and `DRM_IOCTL_XE_*` macros (`DEVICE_QUERY`, `GEM_CREATE`, `VM_*`, `EXEC_QUEUE_*`, `EXEC`, `WAIT_USER_FENCE`, `OBSERVATION`, `MADVISE`, `VM_QUERY_MEM_RANGE_ATTRS`, `VM_GET_PROPERTY`).
- Extensibility model:
  - `drm_xe_user_extension`, `drm_xe_ext_set_property`; pervasive `extensions` pointer enables per-ioctl extension chains.
- Discovery/query surface:
  - `drm_xe_device_query` + `DRM_XE_DEVICE_QUERY_*` families (engines, memory regions, config, GT/topology, OA units, EU stall, PXP, firmware version, etc.).
- Memory and VM model:
  - `drm_xe_gem_create`, `drm_xe_gem_mmap_offset`, `drm_xe_vm_create/destroy`, `drm_xe_vm_bind(_op)`, `drm_xe_madvise`, `drm_xe_vm_query_mem_range_attr`.
  - Key policy knobs: placement masks, PAT index, caching/coherency rules, fault mode, purgeable state, prefetching.
- Execution/sync model:
  - `drm_xe_exec_queue_create/destroy/get_property/set_property`, `drm_xe_exec`, `drm_xe_sync`, `drm_xe_wait_user_fence`.
- Telemetry/observation:
  - Observation stream API (`drm_xe_observation_param`), OA unit/config/stream structs, EU stall query/properties.
- Reliability/security bits:
  - PXP session/query types, VM fault reporting (`drm_xe_vm_get_property`), DRM RAS severity/component enums and name maps.

**Dependencies**
- Includes `drm.h`; relies on DRM ioctl encoding macros (`DRM_IOW/DRM_IOWR`, `_IO`) and fixed-width UAPI integer types (`__u*`, `__s*`).

**Integration role**
- Central Xe UAPI header consumed by userspace components that must:
  - Probe capabilities via query ioctls.
  - Create BOs/VMs, bind memory, create queues, submit work, synchronize.
  - Configure profiling/observation streams and memory policy behaviors.
- Design strongly favors forward-compatible growth through extension chains and reserved/MBZ fields.

**Risks / pitfalls**
- ABI strictness: struct layout/field semantics are compatibility-sensitive; callers must zero MBZ/reserved fields.
- Variable-length payload handling: many two-step queries (`size=0` probe then allocate/fetch); races may require retry (`-ENOSPC` case documented).
- Flag coupling and validity constraints are nontrivial (e.g., VM fault mode prerequisites, bind op/flag restrictions, PAT/caching coherence checks).
- Pointer-in-`__u64` usage (userptr/extension chains) demands careful lifetime/alignment/error handling.
- Purgeable-state semantics can intentionally invalidate mappings/access; misuse can lead to `-EBUSY`, `SIGBUS`, or rejected faults.
- PXP/OA/EU-stall paths are capability-gated and can return transient/init-state errors (`-EBUSY`, `-EIO`, etc.).

**Study notes**
- Read in this order: ioctl table → extension chain mechanism → `DEVICE_QUERY` families → GEM/VM/bind/madvise → exec/sync → observation/OA/EU-stall → RAS.
- Build a per-ioctl validation checklist: required zero fields, allowed flags/op combinations, two-phase query flow, and expected errno behavior.

