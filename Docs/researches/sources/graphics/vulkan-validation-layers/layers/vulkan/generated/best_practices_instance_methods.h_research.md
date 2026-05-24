# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/best_practices_instance_methods.h

Source group: `group-022067-6c5285bd9fd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/.clang-format`
- **Purpose:** Formatting policy for generated Vulkan layer sources in this directory.
- **Important configuration:** `BasedOnStyle: Google`, `IndentWidth: 4`, `AccessModifierOffset: -2`, `ColumnLimit: 132`, `SortIncludes: false`.
- **Dependencies:** Used by `clang-format` tooling; comments indicate intentional alignment with repo-wide style.
- **Integration role:** Keeps generated outputs visually consistent with the rest of the project and avoids include reordering in generated files.
- **Risks:** If generator output assumptions differ from this style, diffs can become noisy; disabling include sorting may preserve generator intent but can hide include hygiene issues.
- **Study notes:** If formatting churn appears in generated diffs, check this file and generator templates together before changing style defaults.

## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/best_practices.cpp`
- **Purpose:** Generated implementations of `PostCallRecord*` hooks for Best Practices validation and instance/device state tracking.
- **Important symbols/configuration:**
  - `GetSpecialUse(vvl::Extension)` maps extensions to special-use tags (`debugging`, `devtools`, `d3demulation`, etc.).
  - Repeated `bp_state::LogResult(*this, <handle>, record_obj)` is the core post-call result logging path.
  - `ManualPostCallRecord*` calls exist for selected APIs (e.g., submit/present/pipeline creation), indicating manual augmentation points.
  - Many `KHR/EXT` entry points forward to core variants (alias unification).
  - Extensive platform/beta guards (`VK_USE_PLATFORM_*`, `VK_ENABLE_BETA_EXTENSIONS`).
- **Dependencies:** `best_practices/best_practices_validation.h`, Vulkan API types, `vvl::Extension`, `vvl::unordered_map`, chassis helper types (`chassis::*`, `PipelineStates`, etc.).
- **Integration role:** Concrete generated body that satisfies virtual hook declarations and routes post-call processing into logging/manual rule handlers across core + extension APIs.
- **Risks:**
  - Generated/manual divergence if `best_practices_generator.py` and handwritten logic expectations drift.
  - Alias forwarding can mask inconsistencies if only one side gets updated later.
  - Macro-gated sections may fail on less-tested platform configurations.
  - Large API surface increases risk of missing newly added Vulkan entry points until regeneration.
- **Study notes:** For behavior changes, inspect generator script first, then manual hook implementations in Best Practices validation code where `ManualPostCallRecord*` is invoked.

## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/best_practices_device_methods.h`
- **Purpose:** Generated declaration list of device-level `PostCallRecord*` overrides for Best Practices.
- **Important symbols/configuration:**
  - Hundreds of override signatures across memory, sync, swapchain, ray tracing, video, platform handles, vendor extensions.
  - Uses compile guards for platform/beta-specific APIs.
  - Includes signatures with chassis-side state parameters for complex create calls.
- **Dependencies:** Vulkan headers/types, owning class hierarchy (BestPractices/base virtual interface), chassis and `PipelineStates` types.
- **Integration role:** Contract header matching generated `.cpp` definitions; ensures dispatcher/base class sees complete override set for device commands.
- **Risks:**
  - Signature mismatch vs implementation/base interface breaks build.
  - Regeneration required whenever Vulkan registry/API set changes.
  - Guarded declarations can hide portability regressions if not built in all target configs.
- **Study notes:** When adding/changing a device hook, verify this header, the generated `.cpp`, and generator templates stay in sync.

## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/best_practices_instance_methods.h`
- **Purpose:** Generated declaration list of instance-level `PostCallRecord*` overrides.
- **Important symbols/configuration:**
  - Covers instance creation, physical-device queries, surface/display creation/query APIs, and many extension/platform-specific entry points.
  - Heavy use of `VK_USE_PLATFORM_*` guards for per-window-system hooks.
- **Dependencies:** Vulkan instance/physical-device types and the instance-side base interface (`bp_state::Instance` context implied by `.cpp` implementations).
- **Integration role:** Defines the instance hook surface that generated implementation files fulfill; ties physical-device/WSI post-call reporting into Best Practices flow.
- **Risks:**
  - Missing declarations for newly added instance APIs lead to incomplete interception.
  - Platform guard skew between declaration and implementation can cause compile/link failures on specific targets.
- **Study notes:** Treat as generated API coverage manifest for instance hooks; compare against Vulkan registry updates and generator output when auditing coverage.

