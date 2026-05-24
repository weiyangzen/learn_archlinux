# Research: sources/gaming/mangohud/subprojects/packagefiles/vulkan-utility-libraries/meson.build

Source group: `group-017912-3726eb295c70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/mangohud/subprojects/packagefiles/vulkan-utility-libraries/meson.build`

### Purpose
Defines a minimal Meson project wrapper for `vulkan-utility-libraries` and exposes it as a Meson dependency target consumable by parent builds (likely via subproject fallback).

### Important Symbols / Configuration
- `project(...)`
  - Name: `vulkan-utility-libraries`
  - Language: `c`
  - License metadata: `Apache-2.0`
  - Version: `1.4.346`
  - Meson requirement: `>=0.56.0`
- `vulkan_utility_libraries_dep = declare_dependency(...)`
  - Exposes only `include_directories('include')`
  - No libraries, compile args, or link args declared.
- `meson.override_dependency('VulkanUtilityLibraries', vulkan_utility_libraries_dep)`
  - Globally overrides Meson dependency resolution for the name `VulkanUtilityLibraries` with this local declaration.

### Dependencies
- Build system dependency: Meson.
- Functional dependency shape: header-only style exposure (include path only), implying consumers use headers from `include/`.

### Integration Role
Acts as a packaging shim in `subprojects/packagefiles`: when parent code requests `dependency('VulkanUtilityLibraries')`, this file supplies include paths from the vendored source tree instead of system-provided package metadata.

### Risks / Caveats
- If upstream adds required compiled components, this declaration may become incomplete because it currently exports no linkable targets.
- Version is hardcoded (`1.4.346`); drift between this metadata and actual checked-in source contents is possible.
- Dependency name matching is case-sensitive in practice workflows; consumers must request `VulkanUtilityLibraries` consistently to benefit from override.

### Study Notes
- Verify downstream consumers only need headers and not generated or compiled artifacts.
- Check whether sibling packagefiles pin related Vulkan components to compatible versions.
- If build failures occur around missing symbols at link time, revisit this file first to see whether `declare_dependency` needs library/link args.

