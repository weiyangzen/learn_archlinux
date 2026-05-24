# Research: sources/graphics/mesa/src/vulkan/vulkan-icd-android-symbols.txt

Source group: `group-021821-a54f9090e9fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/vulkan/meson.build`
- Purpose: Top-level Meson build orchestration for Mesa Vulkan components (`util`, `runtime`, `wsi`, optional layers) and Vulkan ICD symbol/export policy.
- Important symbols/configuration: `vk_api_xml`, `vulkan_icd_link_args`, `vulkan_icd_link_depends`, `vulkan_icd_symbols`, `vulkan_wsi_deps`, `vulkan_wsi_list`, `idep_vulkan_wsi_defines`; platform gates like `with_platform_android/x11/wayland/windows/macos`, `with_ld_version_script`, `system_has_kms_drm`, `with_xlib_lease`.
- Dependencies: X11/XCB stack, Wayland client, DRM/display-info, Apple frameworks (`QuartzCore`, `Metal`), plus optional X11 lease/keysyms deps. Also consumes symbol/version-script files in this directory.
- Integration role: Central point that maps platform feature flags into compile defs (`VK_USE_PLATFORM_*`) and link/export controls, then propagates via `declare_dependency` to downstream Vulkan subdirs/layers.
- Risks: Mis-set platform flags can cause missing WSI macros/deps; mismatch between exported-symbol lists and version scripts can break loader/ICD discovery; conditional layer subdirs can silently exclude expected runtime behavior.
- Study notes: Track how global Meson options are defined upstream; verify which targets consume `vulkan_icd_symbols` and `vulkan_api.def`; compare Linux/Android/Windows export handling paths.

## `sources/graphics/mesa/src/vulkan/vulkan-android.sym`
- Purpose: Linker version script for Android Vulkan HAL module exports.
- Important symbols/configuration: Exposes only `HMI` globally; demotes all others via `local: *;`.
- Dependencies: Used when `with_platform_android` and `with_ld_version_script` are enabled.
- Integration role: Enforces narrow ELF symbol visibility so Android HAL loader can find required module symbol while avoiding broad public exports.
- Risks: If `HMI` name/signature changes or isn’t emitted, HAL loading fails; over-restrictive/incorrect script can hide required entrypoints.
- Study notes: Comment references `HAL_MODULE_INFO_SYM` mapping to `HMI`; confirm actual symbol emission in Android Vulkan module source.

## `sources/graphics/mesa/src/vulkan/vulkan-icd-android-symbols.txt`
- Purpose: Android ICD symbol allowlist file containing required HAL global symbol.
- Important symbols/configuration: Single symbol `HMI`.
- Dependencies: Selected in `meson.build` for Android path (`vulkan_icd_symbols`).
- Integration role: Metadata source for symbol export/verification tooling in the Android Vulkan build path.
- Risks: Drift versus version script (`vulkan-android.sym`) can cause inconsistent export expectations.
- Study notes: Keep in sync with HAL symbol conventions and any loader/toolchain logic consuming this list.

## `sources/graphics/mesa/src/vulkan/vulkan-icd-symbols.txt`
- Purpose: Non-Android Vulkan ICD interface symbol list aligned with Vulkan loader/ICD interface evolution.
- Important symbols/configuration: `vk_icdGetInstanceProcAddr`, `vk_icdNegotiateLoaderICDInterfaceVersion`, optional `vk_icdGetPhysicalDeviceProcAddr`; comments tie these to interface versions.
- Dependencies: References Khronos Vulkan-Loader and `vk_icd.h` contract (documented in comments).
- Integration role: Declares loader-visible entrypoints expected from Mesa ICDs on non-Android platforms.
- Risks: Missing required symbol or wrong optionality can break compatibility with specific loader interface versions.
- Study notes: Validate against current loader/ICD interface docs and Mesa implementation coverage for each exported function.

## `sources/graphics/mesa/src/vulkan/vulkan.sym`
- Purpose: Non-Android linker version script controlling exported ICD symbols.
- Important symbols/configuration: Global exports for the three ICD functions; `local: *;` to hide everything else.
- Dependencies: Applied when non-Android + `with_ld_version_script`.
- Integration role: Hardens ABI surface to exactly loader-facing Vulkan ICD entrypoints, mitigating symbol collisions (explicitly called out for static LLVM cases).
- Risks: Export set mismatch with loader expectations or with `vulkan-icd-symbols.txt` can cause runtime load failures.
- Study notes: Cross-check with actual compiled symbols and platform linker behavior (GNU ld/lld differences if relevant).

## `sources/graphics/mesa/src/vulkan/vulkan_api.def.in`
- Purpose: Windows `.def` template for Vulkan ICD exports with stdcall-decorated names on 32-bit GCC ABI.
- Important symbols/configuration: `vk_icdNegotiateLoaderICDInterfaceVersion@4`, `vk_icdGetInstanceProcAddr@8`, `vk_icdGetPhysicalDeviceProcAddr@8`.
- Dependencies: Converted by `custom_target('vulkan_api.def', ...)` using `gen_vs_module_defs_normal_command`.
- Integration role: Ensures correct exported symbol names for Windows loader linking/lookup across calling-convention/name-decoration differences.
- Risks: Wrong suffix arity or calling-convention assumptions can break symbol resolution on 32-bit builds.
- Study notes: Verify generated `vulkan_api.def` consumption in Windows Vulkan ICD targets and confirm consistency with actual function prototypes.

