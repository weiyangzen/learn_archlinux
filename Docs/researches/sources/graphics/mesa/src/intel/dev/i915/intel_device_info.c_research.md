# Research: sources/graphics/mesa/src/intel/dev/i915/intel_device_info.c

Source group: `group-021521-7e7a438b79c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/dev/i915/intel_device_info.c`

**Purpose**
- Populates and refines `intel_device_info` at runtime using i915 DRM ioctls/query uAPIs.
- Translates kernel-reported topology/memory-region/hwconfig data into Mesa’s internal masks, counts, memory capabilities, and feature flags.
- Handles generation-specific fallbacks (legacy `getparam` paths vs modern query APIs).

**Important symbols / configuration**
- Topology builders:
  - `update_from_topology(...)`: direct copy from `drm_i915_query_topology_info`.
  - `update_from_single_slice_topology(...)`: XeHP+/`verx10 >= 125` workaround rebuilding slice/subslice layout from single-slice topology plus geometry-subslice query.
  - `intel_device_info_i915_update_from_masks(...)`: synthesizes topology from legacy `SLICE_MASK/SUBSLICE_MASK/EU_TOTAL`.
- Query plumbing:
  - `getparam(...)`, `get_context_param(...)`, `query_topology(...)`, `getparam_topology(...)`.
  - `intel_device_info_i915_query_hwconfig(...)` + `intel_hwconfig_process_table(...)`.
  - `intel_device_info_i915_query_regions(...)` for system/device memory classes and free/size accounting.
- Capability probes:
  - `has_bit6_swizzle`, `has_get_tiling`, `has_userptr`, aperture/GTT queries.
- Main entry:
  - `intel_device_info_i915_get_info_from_fd(...)` orchestrates all probing, fallback behavior, feature toggles, and memory alignment policy.

**Dependencies**
- Internal Intel/Mesa helpers: `intel_device_info_*`, `intel_i915_query_alloc`, `intel_ioctl`, `intel_hwconfig_process_table`.
- Kernel UAPI types/ioctls: `drm-uapi/i915_drm.h` (`DRM_IOCTL_*`, `I915_PARAM_*`, topology/memory structs).
- Utility libs: `util_last_bit`, logging (`mesa_logw/mesa_loge`), bit helpers/macros (`DIV_ROUND_UP`, `MAX2`).

**Integration role**
- Acts as the i915-specific runtime detection layer feeding the shared `intel_device_info` model used by higher Intel Mesa drivers.
- Converts unstable/heterogeneous kernel interfaces into normalized driver-facing fields (topology counts, VRAM/SRAM mapping, API capability booleans).

**Risks / edge cases**
- Strong dependence on kernel version/uAPI availability; behavior shifts between hard-fail and silent degradation by GPU generation.
- Several `assert(...)` assumptions on topology dimensions; malformed kernel data would abort in debug builds.
- Legacy mask synthesis assumes uniform EU distribution and may not reflect fused asymmetries.
- Notable suspicious line:
  - `if (getparam(fd, getparam(fd, I915_PARAM_HAS_CONTEXT_ISOLATION, &val), &val))`
  - Nested `getparam` return used as param ID is likely erroneous and may mis-set `supports_low_latency_hint`.
- Runtime probing uses create/set/get/close ioctl sequences; failures are often treated as capability absence, which can mask root causes.

**Study notes**
- Read this alongside `intel/dev/intel_device_info.[ch]` to see how mask/count fields are consumed.
- Trace `ver` vs `verx10` conditionals carefully; they gate topology path, PAT support, and alignment.
- For debugging device mis-detection, focus first on `query_topology`, `intel_device_info_i915_query_regions`, and the final capability flags in `intel_device_info_i915_get_info_from_fd`.

---

### `sources/graphics/mesa/src/intel/dev/i915/intel_device_info.h`

**Purpose**
- Public i915-facing header declaring runtime device-info population APIs used by other Intel Mesa components.

**Important symbols**
- `intel_device_info_i915_get_info_from_fd(...)`: top-level population entrypoint.
- `intel_device_info_i915_query_regions(...)`: memory-region query/update path.
- `intel_device_info_i915_update_from_masks(...)`: legacy topology-from-masks helper.
- `intel_device_info_i915_query_hwconfig(...)`: raw hwconfig blob fetcher.

**Dependencies**
- Forward-declares `struct intel_device_info`; concrete layout lives elsewhere (`intel/dev/intel_device_info.h`).
- Uses fixed-width integer types and `bool`.

**Integration role**
- Defines the boundary between i915 backend probing logic and generic Intel device-info consumers.
- Keeps callers decoupled from i915 implementation details in the `.c` file.

**Risks / study notes**
- API is thin and procedural; correctness depends on call ordering and initialization discipline in callers.
- `query_regions(..., update)` implies two-phase usage (initial fill vs refresh/assert path); consumers should understand update semantics before periodic refresh use.

