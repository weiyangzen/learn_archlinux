# Research: sources/graphics/mesa/src/amd/meson.build

Source group: `group-020674-58fa06013a22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/meson.build`

### Purpose
Top-level Meson build dispatcher for Mesa’s AMD subtree. It conditionally includes AMD-related subcomponents (shared libs, compiler, Vulkan, Gallium extras, tools) based on feature flags.

### Important symbols / configuration
- `inc_amd = include_directories('.')`
  - Exposes current AMD source dir as an include root for child targets.
- `with_tools.contains('drm-shim')`
  - Enables AMD DRM shim tooling via `subdir('drm-shim')`.
- `with_amd_vk or with_gallium_radeonsi`
  - Shared AMD stack gate: pulls in `addrlib`, `common`, optional `llvm`, and `compiler`.
- `amd_with_llvm`
  - If true: includes `subdir('llvm')`; if false: sets `libamd_common_llvm = []` as a no-op fallback dependency value.
- `with_amd_vk`
  - Adds Vulkan backend (`subdir('vulkan')`) and optional ACO compiler tests (`with_aco_tests` -> `subdir('compiler/tests')`).
- `with_gallium_radeonsi`
  - Adds Gallium-specific libs: `vpelib`, `gmlib`, `lanczoslib`.

### Dependencies
- Internal subdirs only in this file: `drm-shim`, `addrlib`, `common`, `llvm`, `compiler`, `vulkan`, `compiler/tests`, `vpelib`, `gmlib`, `lanczoslib`.
- Depends on externally defined Meson options/variables (`with_amd_vk`, `with_gallium_radeonsi`, `amd_with_llvm`, `with_aco_tests`, `with_tools`).

### Integration role
This file is the AMD build feature matrix entry point: it decides which AMD modules are in the build graph and ensures shared compiler/common pieces are built before API-specific consumers (Vulkan, Gallium).

### Risks
- Feature-flag coupling: invalid combinations can silently skip required pieces if parent options are misconfigured.
- `libamd_common_llvm = []` fallback must match downstream expectations; consumers must tolerate empty dep lists.
- Test coverage depends on `with_aco_tests`; disabled tests may hide compiler regressions.

### Study notes
- To understand concrete artifacts/targets, inspect each referenced subdir’s `meson.build`.
- Trace where the controlling options are declared (likely top-level Mesa Meson options) to map valid configuration combinations.

