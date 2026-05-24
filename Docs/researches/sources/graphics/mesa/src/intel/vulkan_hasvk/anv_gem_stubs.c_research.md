# Research: sources/graphics/mesa/src/intel/vulkan_hasvk/anv_gem_stubs.c

Source group: `group-021575-5e713621e1bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_device.c`

- **Purpose:** Core hasvk runtime file for Vulkan instance/physical-device/logical-device lifecycle, capability advertisement (extensions/features/properties), memory model setup, queue families, context creation, and key object APIs (memory/buffer/event/sampler-related pieces shown here).
- **Important symbols/configuration:**
  - `anv_dri_options[]` (runtime knobs via driconf).
  - API version gates: `ANDROID_STRICT`, `ANV_API_VERSION_1_2/1_3`.
  - Extension/feature/property builders: `get_device_extensions`, `get_features`, `get_properties[_1_1/_1_2/_1_3]`.
  - Env/debug overrides: `HASVK_QUEUE_OVERRIDE`, `HASVK_ALWAYS_BINDLESS`, `HASVK_DISABLE_SECONDARY_CMD_BUFFER_CALLS`, `INTEL_DEBUG(...)`.
  - Device bring-up path: `anv_physical_device_try_create` -> `anv_CreateDevice`.
- **Dependencies:** DRM/i915 ioctls, `intel_device_info`, ISL, ELK compiler, WSI entrypoints, syncobj (`vk_drm_syncobj`), Mesa disk cache/build-id/BLAKE3, perf subsystem.
- **Integration role:** Central coordinator that binds kernel capability probing + Mesa internals + Vulkan-facing limits/features into one consistent device contract.
- **Risks:** Very branch-heavy hardware/version logic; many feature claims depend on subtle kernel/ISA checks; env overrides can produce spec-risk behavior; large failure-unwind chains are easy to regress.
- **Study notes:** Trace init/error paths first (`try_create`, `CreateDevice`, destroy paths), then map each advertised feature/extension back to concrete checks (`devinfo`, kernel params, debug options).

---

## `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_formats.c`

- **Purpose:** Vulkan format database and capability policy for hasvk: VkFormat -> ISL mapping, per-plane metadata, tiling/modifier constraints, and format property queries.
- **Important symbols/configuration:**
  - Format tables: `main_formats`, `_4444_formats`, `ycbcr_formats`, `maintenance5_formats`.
  - Lookup and plane resolution: `anv_get_format`, `anv_get_format_plane`, `anv_get_format_aspect`.
  - Capability evaluators: `anv_get_image_format_features2`, `get_buffer_format_features2`.
  - Query entrypoints: `anv_GetPhysicalDeviceFormatProperties2`, `anv_GetPhysicalDeviceImageFormatProperties2`, external-memory property constants.
- **Dependencies:** ISL format/layout/modifier helpers, Vulkan format utilities (`vk_format_*`), DRM fourcc/modifiers, Android AHB helpers.
- **Integration role:** Source of truth for whether image/buffer creations are legal and what usage/tiling/external-handle combos are exposed to apps.
- **Risks:** Easy to introduce correctness gaps in format-feature masking, especially with multi-planar YCbCr + DRM modifiers + mutable format lists; hardware-version-specific fallbacks (e.g., NPOT/RGB->RGBX) are subtle.
- **Study notes:** Validate behavior by following `anv_get_image_format_properties` decision gates in order (format -> tiling/modifier -> usage -> flags -> external handle compatibility).

---

## `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_gem.c`

- **Purpose:** Real i915 GEM wrapper layer used by hasvk for BO lifecycle, mapping, wait/exec, context params, reset stats, and PRIME fd conversion.
- **Important symbols/configuration:**
  - Allocation/mapping: `anv_gem_create`, `anv_gem_mmap` (`_offset` vs `_legacy` path), `anv_gem_munmap`.
  - Submission/sync: `anv_gem_execbuffer`, `anv_gem_wait`.
  - Context priority/reset: `anv_gem_set_context_param`, `anv_gem_has_context_priority`, `anv_gem_context_get_reset_stats`.
- **Dependencies:** `intel_ioctl`, i915 DRM ioctl structs/constants, device info feature flags (`has_mmap_offset`, `has_tiling_uapi`, local memory).
- **Integration role:** Thin kernel boundary abstraction consumed by device/memory/queue code.
- **Risks:** Return conventions differ (`0`, `-1`, errno-based); mmap path split can hide platform bugs; tiling ioctls are absent on some platforms.
- **Study notes:** Cross-check each wrapper’s error contract against callers in `anv_device.c` and BO allocation/import paths.

---

## `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_gem_stubs.c`

- **Purpose:** Stub/fake GEM backend (anonymous files + mmap) for builds/tests without real i915 GEM behavior.
- **Important symbols/configuration:** Stubbed implementations of `anv_gem_*`; many advanced/context functions are `UNREACHABLE("Unused")`.
- **Dependencies:** `os_create_anonymous_file`, POSIX `mmap/munmap/close`.
- **Integration role:** Keeps higher layers linkable/runnable in non-i915 contexts, but only for limited code paths.
- **Risks:** Behavioral mismatch versus real GEM (no real submission/wait/context semantics); accidental use of `UNREACHABLE` paths can crash.
- **Study notes:** Treat as compatibility scaffolding, not fidelity model for performance/reset/priority behavior.

---

## `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_genX.h`

- **Purpose:** Gen-templated declaration header for architecture-specific implementations included via `anv_private.h` with `genX(...)` macro expansion.
- **Important symbols/configuration:** Prototypes for per-gen device init, state base address/flush logic, L3/URB setup, command emission helpers, timestamp capture, BLORP execution, and pipeline emission helpers.
- **Dependencies:** Relies on generated per-gen C units and shared structs (`anv_device`, `anv_cmd_buffer`, pipeline structs, ISL/BLORP types).
- **Integration role:** Contract layer between generic hasvk code and generation-specific command programming.
- **Risks:** Signature drift between declarations and per-gen definitions can break builds or cause subtle ABI/logic errors.
- **Study notes:** Use this file as an index of where gen-specific behavior exists; then inspect matching `genX(...)` definitions when debugging platform-specific rendering/flush issues.

