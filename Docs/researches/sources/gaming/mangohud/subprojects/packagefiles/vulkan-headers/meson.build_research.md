# Research: sources/gaming/mangohud/subprojects/packagefiles/vulkan-headers/meson.build

Source group: `group-017911-4b255e1d6fc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/mangohud/subprojects/packagefiles/vulkan-headers/meson.build`

### Purpose
Defines a minimal Meson subproject for `vulkan-headers`, exposing Vulkan header include paths as a dependency for parent projects (likely MangoHud and related Vulkan consumers).

### Important Symbols / Configuration
- `project('vulkan-headers', 'c', ...)`
  - Name: `vulkan-headers`
  - Language: `c`
  - License: `Apache-2.0`
  - Version: `1.4.345`
  - Meson requirement: `>=0.56.0`
- `vulkan_api_xml = files('registry/vk.xml')`
  - Registers `vk.xml` as a tracked source artifact (useful for packaging/consistency even though not further referenced here).
- `vulkan_headers_dep = declare_dependency(include_directories: include_directories('include'))`
  - Creates a dependency object that only contributes header include dirs.
- `meson.override_dependency('VulkanHeaders', vulkan_headers_dep)`
  - Globally maps dependency name `VulkanHeaders` to this local subproject-provided dependency.

### Dependencies
- No external link/library dependency defined in this file.
- Depends structurally on in-tree paths:
  - `include/` for headers
  - `registry/vk.xml` for Vulkan API registry XML presence

### Integration Role
Acts as a Meson dependency shim for consumers calling `dependency('VulkanHeaders')`, ensuring they resolve to this vendored/packagefile subproject rather than system/global Vulkan headers.

### Risks / Caveats
- Version pin (`1.4.345`) can drift from other Vulkan components (loader/SDK/tools), potentially causing API mismatch expectations.
- Only include directories are exported; no compile defs/options are passed, so consumers must not assume richer Vulkan package metadata.
- `vk.xml` is declared but unused in logic; if missing, configure may fail depending on Meson file checks and packaging behavior.

### Study Notes
- Key integration mechanism is `override_dependency`, common in Meson subprojects to force deterministic dependency resolution.
- This file is intentionally lightweight: it provides headers, not a build of Vulkan libraries.

