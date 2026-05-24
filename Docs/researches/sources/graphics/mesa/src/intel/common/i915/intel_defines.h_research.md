# Research: sources/graphics/mesa/src/intel/common/i915/intel_defines.h

Source group: `group-021467-eb04c3ab7029`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/common/i915/intel_defines.h`
- Purpose: Shared i915 context-priority constants for Intel Mesa components (notably GL/Vulkan paths) to avoid duplicating priority policy.
- Important symbols/configuration:
  - `INTEL_CONTEXT_LOW_PRIORITY`, `INTEL_CONTEXT_MEDIUM_PRIORITY`, `INTEL_CONTEXT_HIGH_PRIORITY` derived from kernel UAPI bounds/default.
  - `INTEL_CONTEXT_REALTIME_PRIORITY` mapped to `I915_CONTEXT_MAX_USER_PRIORITY` with comment clarifying this is a convention, not strict RT semantics.
- Dependencies: `drm-uapi/i915_drm.h` for `I915_CONTEXT_*_PRIORITY` values; C/C++ compatibility guards.
- Integration role: Normalizes priority tiers at Mesa side while staying aligned with kernel-exposed numeric limits.
- Risks:
  - Priority mapping is policy-by-convention; kernel scheduling behavior may differ from user-space expectations.
  - Future kernel priority model changes could make midpoint formulas less meaningful.
- Study notes:
  - Track where these macros are consumed during context creation/param set flows.
  - Compare with any per-driver overrides in other Intel backends.

### `sources/graphics/mesa/src/intel/common/i915/intel_engine.c`
- Purpose: Convert between i915 engine-class enums and Mesa Intel enums; query engine topology; gate a GuC semaphore capability check.
- Important symbols/configuration:
  - `i915_engine_class_to_intel()` and `intel_engine_class_to_i915()` provide bidirectional enum translation with invalid fallback.
  - `i915_engine_get_info(fd)` calls `intel_i915_query_alloc(...DRM_I915_QUERY_ENGINE_INFO...)`, copies engine class/instance into `intel_query_engine_info`.
  - `i915_engines_is_guc_semaphore_functional()` queries `DRM_I915_QUERY_GUC_SUBMISSION_VERSION`; enables feature only for mainline branch (`branch==0`) and version `>= 1.1.3`.
- Dependencies:
  - Internal: `i915/intel_engine.h`, `i915/intel_gem.h` (for query helper).
  - UAPI: engine-class and query structs/constants from `i915_drm.h`.
  - libc: `calloc/free`.
- Integration role:
  - Feeds engine selection and scheduling decisions upstream (context engine masks, queue setup).
  - Provides conservative runtime capability detection for GuC semaphore use.
- Risks:
  - `gt_id` is hardcoded to `0` in copied engine info; multi-GT nuance may be lost in this layer.
  - Unknown/new kernel engine classes map to `INVALID`, potentially disabling functionality until Mesa updates.
  - GuC feature check intentionally pessimistic for non-mainline branch values.
- Study notes:
  - Audit all callers handling `INTEL_ENGINE_CLASS_INVALID`.
  - Check whether any caller expects nonzero `gt_id`.

### `sources/graphics/mesa/src/intel/common/i915/intel_engine.h`
- Purpose: Public i915-specific engine helper interface for enum translation, engine discovery, and GuC semaphore capability query.
- Important symbols/configuration:
  - `intel_engine_class_to_i915(...)`
  - `i915_engine_get_info(int fd)`
  - `i915_engines_is_guc_semaphore_functional(int fd, const struct intel_device_info *info)`
- Dependencies:
  - `common/intel_engine.h` for shared engine data types.
  - `drm-uapi/i915_drm.h` for i915 enum types.
- Integration role: Thin boundary header between common Intel code and i915-specific implementation.
- Risks:
  - `info` parameter in GuC function signature is not used in current implementation, which can mislead callers about dependency on device-info state.
- Study notes:
  - Verify whether `info` is reserved for future per-platform gating or can be removed.

### `sources/graphics/mesa/src/intel/common/i915/intel_gem.c`
- Purpose: i915 GEM/context utility implementation: context lifecycle, extended context creation, context params, render timestamp read, capability probes, and dma-buf sync-file support probe.
- Important symbols/configuration:
  - Context ops: `i915_gem_create_context`, `i915_gem_destroy_context`, `i915_gem_set/get_context_param`.
  - Engine-aware creation: `i915_gem_create_context_engines(...)`
    - Asserts `num_engines <= 64`, uses `I915_DEFINE_CONTEXT_PARAM_ENGINES`.
    - Round-robin per requested class via `last_engine_idx`.
    - Adds extension chain using `intel_i915_gem_add_ext`.
    - Optional params from flags: protected, recoverable, low-latency; optional VM via `I915_CONTEXT_PARAM_VM`.
    - Retries `CREATE_EXT` on `EIO` only for protected contexts with `usleep(1000)`.
  - Protected-content support probe: `i915_gem_supports_protected_context` first checks `I915_PARAM_PXP_STATUS`, then fallback creation test for older kernels.
  - Sync-file support probe: `i915_gem_supports_dma_buf_sync_file` allocates GEM BO, exports dma-buf FD, tests export/import sync-file ioctls, cleans up handles/fds.
- Dependencies:
  - Internal helpers: `intel_ioctl`, `intel_engines_count`, `intel_engine_class_to_i915`, `intel_i915_gem_add_ext`, `intel_gem_get_param`.
  - UAPI: i915 GEM/context/query structs/constants, dma-buf sync-file ioctls.
  - libc/syscalls: `errno`, `close`, `usleep`, `assert`, fcntl-related flags.
- Integration role:
  - Central low-level execution/context plumbing for Intel userspace driver paths.
  - Bridges policy (engine class requests, protected/recoverable behavior) into kernel ioctl contracts.
- Risks:
  - Heavy use of `assert` for invariants; debug/release behavior differs and invalid caller input can become undefined behavior in release.
  - Engine class support list in `last_engine_idx`/`engine_counts` excludes classes like `VIDEO_ENHANCE`; requested unsupported classes fail/assert.
  - Retry logic is narrowly scoped (`EIO` + protected flag), so transient failures outside that case are not retried.
  - Capability probes perform real object/context creation, which is robust but can have side effects/cost.
- Study notes:
  - Trace callsites to understand flag combinations and fallback behavior on older kernels.
  - Validate cleanup/error paths under injected ioctl failures (especially sync-file probe).

### `sources/graphics/mesa/src/intel/common/i915/intel_gem.h`
- Purpose: i915 GEM helper API + inline ioctl/query/extension-chain utilities used broadly by Intel common code.
- Important symbols/configuration:
  - Function declarations mirror `intel_gem.c` implementation.
  - Inline query wrappers:
    - `intel_i915_query_flags` normalizes ioctl error semantics (`-errno` vs negative `item.length`).
    - `intel_i915_query` convenience wrapper.
    - `intel_i915_query_alloc` two-phase size query + allocation + data fetch.
  - Extension chaining helper: `intel_i915_gem_add_ext` appends `i915_user_extension` nodes.
  - Exec wrapper: `i915_gem_execbuf_ioctl`
    - Skips submission on `info->no_hw`.
    - Retries on `ENOMEM` up to `INTEL_EXEC_IOCTL_MAX_RETRIES`, warns at `INTEL_EXEC_IOCTL_RETRY_WARN`, sleeps via `intel_exec_ioctl_sleep_us`.
- Dependencies:
  - `common/intel_gem.h` and `util/os_time.h` for shared ioctl/retry utilities and sleep.
  - i915 UAPI headers and standard integer/bool types.
- Integration role:
  - Provides common, safer call patterns around fragile kernel ioctl semantics.
  - Used as foundational utility layer by higher Intel driver components.
- Risks:
  - `intel_i915_query_alloc` asserts allocation/query expectations; runtime behavior depends on build asserts.
  - `intel_i915_gem_add_ext` mutates linked extension chain in-place; misuse/order mistakes can silently alter ioctl payload composition.
  - Exec retry loop only handles `ENOMEM`; other transient kernel errors pass through immediately.
- Study notes:
  - Map all users of `intel_i915_query_alloc` to ensure free ownership is always respected.
  - Review how extension chain ordering affects kernel behavior in context creation paths.

