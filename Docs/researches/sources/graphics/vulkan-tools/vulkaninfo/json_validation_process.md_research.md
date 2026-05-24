# Research: sources/graphics/vulkan-tools/vulkaninfo/json_validation_process.md

Source group: `group-021976-cc010d71e71f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/BUILD.gn`
- Purpose: Fuchsia-side GN build and test packaging for `vulkaninfo`.
- Important symbols/configuration: `config("vulkaninfo_warnings")`, `executable("vulkaninfo")`, `VK_ENABLE_BETA_EXTENSIONS`, `VK_NO_PROTOTYPES`, Fuchsia-only `fuchsia_test_component`/`fuchsia_test_package`.
- Dependencies: Vulkan headers (`$vulkan_headers_dir:vulkan_headers`), Fuchsia Vulkan loader (`//third_party/Vulkan-Loader:libvulkan`), swapchain layer, validation layers.
- Integration role: Bridges upstream `vulkaninfo.cpp` into Fuchsia’s component/test ecosystem and Vulkan test environments (`vulkan_envs`).
- Risks: Warning suppressions can hide real issues; Fuchsia-only exception config override (`configs -= //build/config:no_exceptions`) may diverge behavior from other platforms.

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/CMakeLists.txt`
- Purpose: Primary cross-platform build definition for upstream `vulkaninfo`.
- Important symbols/configuration: `VULKANINFO_NAME`, `GENERATED`, WSI toggles (`BUILD_WSI_XCB_SUPPORT`, `...WAYLAND...`), compile defs (`VK_NO_PROTOTYPES`, platform `VK_USE_PLATFORM_*`), Windows RC-version pipeline.
- Dependencies: `Vulkan::Headers`, `CMAKE_DL_LIBS`, Linux pkg-config libs (`xcb`, `x11`, `wayland-client`, optional `directfb`), Apple frameworks (`AppKit`, `QuartzCore`).
- Integration role: Encodes platform feature selection and links platform surface stacks that drive runtime surface probing in code.
- Risks: Build option matrix can produce inconsistent capability coverage across distros/CI; Windows version metadata depends on cache variable correctness.

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/json_validation_process.md`
- Purpose: Manual procedure to validate `vulkaninfo --json` output against Vulkan Profiles schema.
- Important symbols/configuration: References schema host `https://schema.khronos.org/vulkan/` and online validators.
- Dependencies: Generated JSON output plus externally downloaded schema and third-party validator websites.
- Integration role: QA guidance to ensure JSON output remains schema-compliant for downstream profiles tooling.
- Risks: Fully manual/online workflow is non-reproducible in CI and depends on external sites’ availability/validator behavior.

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/outputprinter.h`
- Purpose: Central output formatting engine for text/HTML/JSON/vkconfig output trees.
- Important symbols/configuration: `OutputType`, `PrinterCreateDetails`, `Printer` stack model (`StackNode`, `object_stack`), RAII wrappers (`IndentWrapper`, `ObjectWrapper`, `ArrayWrapper`), JSON escaping helper.
- Dependencies: `vulkaninfo.h` types/constants (`APP_SHORT_NAME`, `APIVersion`, Vulkan structs), iostream/string stack.
- Integration role: All dump routines in `vulkaninfo.cpp` rely on this API to emit structurally consistent multi-format output.
- Risks: Header defines many non-`inline` functions/global operators (ODR/multiple-definition risk if included by multiple TUs); output validity depends on balanced `ObjectStart/End` and `ArrayStart/End` with runtime asserts; HTML is hand-built and brittle.

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/vulkaninfo.cpp`
- Purpose: Main executable logic: argument parsing, Vulkan enumeration, capability collection, and report emission.
- Important symbols/configuration: `parse_arguments`, `RunPrinter`, `Dump*` family, `ShowSettings`, `OutputCategory`, profile JSON schema injection (`profiles-0.8-latest.json`), platform-gated surface dumps (`VULKANINFO_WSI_ENABLED`).
- Dependencies: `vulkaninfo.hpp`/`vulkaninfo.h` data model, Vulkan entry points from dynamic loader, filesystem/iostream for file output.
- Integration role: Orchestrates end-to-end flow from CLI selection to instance/device/surface/group/profile sections in selected format.
- Risks: Very large monolithic dump path increases regression surface; JSON mode has some special-case filtering (e.g., portability extension handling) that can drift from schema evolution; error path depends on `FinishOutput()` for partial-valid outputs.

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/vulkaninfo.h`
- Purpose: Core shared model and platform abstraction layer for Vulkan instance/device/surface discovery.
- Important symbols/configuration: `AppInstance`, `AppGpu`, `AppSurface`, `AppVideoProfile`, `FormatRange`, `PropFlags`, `GetVector*` helpers, exception macros (`THROW_ERR`, `THROW_VK_ERR`), platform surface setup (`SetupWindowExtensions`), `VULKANINFO_WSI_ENABLED`.
- Dependencies: Vulkan C API, platform windowing headers (Win32/X11/XCB/Wayland/Metal/etc.), `vulkaninfo_functions.h`.
- Integration role: Provides stateful probing objects used by dump code; owns extension enablement policy and pNext-chain setup for deep capabilities.
- Risks: Heavy header with function definitions increases compile coupling; platform-specific code paths are broad and hard to test uniformly; custom optional implementation has unusual operator definitions and is error-prone.

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/vulkaninfo.md`
- Purpose: User-facing documentation for running `vulkaninfo` and interpreting major CLI modes.
- Important symbols/configuration: Documents `--summary`, `--html`, `--json`, `--show-*`, Windows binary naming (`vulkaninfoSDK.exe`), iOS notes.
- Dependencies: Vulkan SDK install/runtime setup and external schema link.
- Integration role: Mirrors CLI behavior/help text from source and explains multi-GPU JSON targeting workflow.
- Risks: Can drift from code as options/output semantics evolve (especially schema/version wording and platform caveats).

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/vulkaninfo.rc.in`
- Purpose: Windows resource template for embedding file/product version metadata.
- Important symbols/configuration: `VER_FILE_VERSION*`, `VER_FILE_DESCRIPTION_STR`, `VER_COPYRIGHT_STR`; values populated by CMake `configure_file`.
- Dependencies: Windows resource compiler (`winres.h`) and CMake variable injection.
- Integration role: Produces versioned PE metadata for Windows builds of `vulkaninfo`.
- Risks: Metadata accuracy depends on build-time variable discipline; `FILETYPE VFT_DLL` for an executable may be intentional legacy but is worth verifying.

## FILE: `sources/graphics/vulkan-tools/vulkaninfo/vulkaninfo_functions.h`
- Purpose: Dynamic Vulkan loader shim: global function-pointer storage and loader/init routines.
- Important symbols/configuration: `VK_NO_PROTOTYPES`, global `PFN_vk*` declarations, `load_vulkan_library`, `load_vulkan_instance_functions`, `unload_vulkan_library`, `vulkan_library` handle.
- Dependencies: OS dynamic loading APIs (`LoadLibrary`/`dlopen`), Vulkan headers/types.
- Integration role: Enables runtime dispatch without direct link-time Vulkan symbols; foundational for `AppInstance` constructor and all subsequent API calls.
- Risks: Global mutable function pointers are not thread-isolated; missing-function handling is mostly deferred (null checks vary by callsite); header-defined globals can cause linkage conflicts if included in multiple translation units.

