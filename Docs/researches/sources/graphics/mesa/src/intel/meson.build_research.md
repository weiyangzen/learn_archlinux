# Research: sources/graphics/mesa/src/intel/meson.build

Source group: `group-021461-fccb3c090a4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/meson.build`

### Purpose
Top-level Meson build orchestrator for Mesa’s Intel backend subtree. It defines Intel-specific include paths, feature flags, and conditionally includes Intel component subdirectories based on build options and enabled drivers/tools.

### Important symbols / configuration
- `inc_intel = include_directories('.')`
- `inc_intel_compiler = include_directories('compiler')`  
  - Shared include roots used by Intel submodules.
- `with_intel_elk = get_option('intel-elk')`
- `intel_common_args` with optional `-DINTEL_USE_ELK`  
  - Central compile define toggling ELK usage.
- Guardrail:
  - If `intel-elk` is `false` and either `with_gallium_crocus` or `with_intel_hasvk` is enabled, Meson errors out:
  - `"Cannot build Crocus or Hasvk with meson option -Dintel-elk=false set."`

### Dependencies and conditional composition
Unconditional subdirs:
- `mda`, `genxml`, `dev`, `isl`, `common`, `compiler`, `decoder`

Conditional subdirs:
- `blorp`: when any of `with_intel_hasvk`, `with_intel_vk`, `with_gallium_crocus`, `with_gallium_iris`
- `shaders`: when `with_intel_vk` or `with_gallium_iris`
- `perf`: when any of `with_intel_hasvk`, `with_intel_vk`, `with_gallium_crocus`, `with_gallium_iris`, `with_intel_tools`
- `ds`: when any of `with_intel_hasvk`, `with_intel_vk`, `with_gallium_iris`
- `tools`, `executor`: when `with_intel_tools`
- `nullhw-layer`: when `get_option('vulkan-layers').contains('intel-nullhw')`
- `vulkan`: when `with_intel_vk`
- `vulkan_hasvk`: when `with_intel_hasvk`

### Integration role
This file is the feature gate and dependency hub for Intel’s Mesa build graph. It ensures only valid option combinations proceed, and maps high-level Meson options into concrete module inclusion, controlling which Intel driver stacks (Gallium, Vulkan, tools, perf infrastructure) are built.

### Risks / gotchas
- Option coupling is strict: disabling `intel-elk` breaks Crocus/Hasvk configurations early.
- Many subdirs are included via overlapping conditions; mis-set feature flags can silently alter build surface area.
- `vulkan-layers` string membership check (`contains('intel-nullhw')`) can introduce non-obvious optional behavior in Vulkan-layer-enabled builds.

### Study notes
- Track where `with_*` booleans are defined (likely parent Meson files/options) to understand full configuration matrix.
- Follow `intel_common_args` usage in subdirs to see compile-time behavior differences under `INTEL_USE_ELK`.
- For dependency mapping, inspect each conditional subdir’s `meson.build` to see produced libraries/binaries and link relationships.

