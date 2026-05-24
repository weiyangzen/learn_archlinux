# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/dispatch_object_instance_methods.h

Source group: `group-022070-0b5ab5d5be55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/dispatch_object_device_methods.h`

**Purpose**
- Generated declaration list for `DispatchDevice` method surface; intended to be included only by `dispatch_object.h`.
- Defines the device/queue/command-level Vulkan dispatch entrypoints the validation layer can expose/forward.

**Important symbols / configuration**
- Core loader hooks: `GetDeviceProcAddr`, `DestroyDevice`, queue submission/wait APIs.
- Full device API breadth: memory, sync, descriptors, pipelines, render/compute commands, swapchain/video/ray tracing/tensor/data-graph, plus many vendor/extension commands.
- Extension aliasing is explicit (`Foo`, `FooKHR`, `FooEXT`, `FooNV`, etc.), indicating compatibility shims and parallel entrypoints.
- Compile-time gates: many `#ifdef VK_USE_PLATFORM_*` blocks and `#ifdef VK_ENABLE_BETA_EXTENSIONS`.
- File-level constraints: generated banner, `#pragma once`, `// NOLINTBEGIN/END`.

**Dependencies**
- Vulkan C types and function signatures (`Vk*`, `PFN_vkVoidFunction`, platform types like `HANDLE`, `AHardwareBuffer`, `zx_handle_t`).
- Generator pipeline (`dispatch_object_generator.py`).
- Consuming class context from `dispatch_object.h` (this header is not standalone).

**Integration role**
- Acts as the canonical declared interface for device-side dispatch object implementation.
- Lets validation-layer dispatch code compile against a synchronized API surface that tracks core + extension command sets.

**Risks**
- Regeneration drift: stale generated output can mismatch current Vulkan headers/spec signatures.
- Platform macro mismatch can hide required prototypes or expose unavailable ones.
- Large surface area increases maintenance/testing burden; alias methods can mask subtle semantic/version differences.

**Study notes**
- Read in command-family slices (memory, sync, rendering, ray tracing, video, vendor blocks) rather than linearly.
- Track core vs extension alias pairs to understand promotion paths.
- Cross-check with generator inputs when adding/removing commands; manual edits are not durable.

---

## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/dispatch_object_instance_methods.h`

**Purpose**
- Generated declaration list for `DispatchInstance` methods, included only by `dispatch_object.h`.
- Covers instance/physical-device discovery, capability queries, surface/display integration, and instance-scoped debug/tooling entrypoints.

**Important symbols / configuration**
- Bootstrap APIs: `CreateInstance`, `DestroyInstance`, `GetInstanceProcAddr`, `CreateDevice`.
- Physical-device query surface: features/properties/memory/queue families (`GetPhysicalDevice*`, including `*2`/`*KHR` variants).
- WSI/platform surface creation and presentation support across many backends (`XLIB`, `XCB`, `WAYLAND`, `ANDROID`, `WIN32`, `METAL`, `FUCHSIA`, `QNX`, etc.) behind preprocessor guards.
- Debug/diagnostics hooks: debug report, debug utils, tool properties, timing domains.
- Same generated/no-edit/NOLINT structure as the device header.

**Dependencies**
- Vulkan instance-level declarations and platform-specific native types (`Display`, `xcb_connection_t`, window-system structs).
- Generator (`dispatch_object_generator.py`) and inclusion host (`dispatch_object.h`).

**Integration role**
- Defines the instance-side dispatch contract used by validation-layer instance wrappers.
- Centralizes all instance and physical-device entrypoint declarations so dispatch implementation can remain generator-driven.

**Risks**
- Conditional platform blocks can produce build variability across environments.
- Duplicate-era APIs (`*2`, `*KHR`, legacy variants) can create confusion if call sites do not consistently prefer promoted/core forms.
- Any spec/header update requires regeneration to avoid signature/API coverage gaps.

**Study notes**
- Group mentally into: bootstrap, physical-device queries, WSI surface/display, debug/tooling, vendor features.
- Pay attention to platform-guarded sections during portability audits.
- For behavioral understanding, pair this file with dispatch implementation and loader wiring in `dispatch_object.h` and generator outputs.

