# Research: sources/graphics/vulkan-headers/tests/integration/CMakeLists.txt

Source group: `group-021896-b66123f23d57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-headers/tests/integration/CMakeLists.txt`

**Purpose**
- Defines an integration test CMake project for Vulkan-Headers that verifies consumer-facing targets and basic compilability of non-core API headers (`vk_icd.h`, `vk_layer.h`, `vulkan.hpp`, optional C++ module path).

**Important symbols / configuration**
- `FIND_PACKAGE_TESTING`: Switches between `find_package(VulkanHeaders REQUIRED CONFIG)` and local `add_subdirectory(...)` consumption.
- Required targets:
  - Always: `Vulkan::Headers`
  - Conditional: `Vulkan::HppModule` when `VULKAN_HEADERS_ENABLE_MODULE` is enabled.
- Backcompat checks (non-`find_package` path):
  - `Vulkan-Headers`
  - `Vulkan-HppModule` (conditional)
- Installation leakage guard in subdirectory mode:
  - Fails if `CMAKE_INSTALL_INCLUDEDIR` is defined in parent scope.
- Language/diagnostics:
  - C standard forced to C99 (`CMAKE_C_STANDARD 99`, required, no extensions).
  - GNU/Clang: `-Wpedantic -Wall -Wextra -Werror`
  - MSVC: `/W4 /permissive- /WX`
- Test targets:
  - `vk_icd` from `../vk_icd.c`
  - `vk_layer` from `../vk_layer.c`
  - `vk_hpp` from `../vk_hpp.cpp` (`cxx_std_11`)
  - `vk_hpp_module` from `../vk_hpp_module.cpp` with `CXX_SCAN_FOR_MODULES ON` (conditional)

**Dependencies**
- CMake >= 3.22.1.
- Vulkan-Headers package config or local source tree.
- Optional C++ module support path tied to `VULKAN_HEADERS_ENABLE_MODULE`.

**Integration role**
- Serves as a contract test for packaging and embedding modes:
  - Confirms exported namespace targets exist for package consumers.
  - Confirms legacy target names still exist for compatibility.
  - Confirms subdirectory integration does not pollute parent install variables.
  - Confirms headers/module compile under strict warnings.

**Risks**
- `-Werror`/`/WX` can cause toolchain-version-specific failures (noise from warnings).
- C++ module test may be fragile across compilers due to evolving module support (`CXX_SCAN_FOR_MODULES` behavior).
- Backcompat target checks can break if aliases are removed during refactors.
- Guard on `CMAKE_INSTALL_INCLUDEDIR` may fail if parent projects predefine install dirs for unrelated reasons.

**Study notes**
- This file is primarily a consumer-compatibility gate, not runtime API behavior testing.
- Distinguish clearly between modern namespaced targets (`Vulkan::...`) and legacy hyphen targets.
- The conditional module branch indicates module support is optional and separately validated.

