## `sources/gaming/wine/dlls/winevulkan/vulkan_thunks.c` (chunk `7c648919a0bf-00001-of-00013`)

### Purpose
This chunk is the auto-generated ABI bridge layer for Wine Vulkan thunking, specifically the **32-bit structure definitions** (`*32`) used to marshal Vulkan data across ABI boundaries (likely WoW64-style 32-bit guest to host representation).

### Important symbols / configuration
- File header: generated from `vk.xml` + `video.xml`; marked **DO NOT EDIT**.
- Includes:
  - `config.h`
  - `vulkan_private.h`
- Debug channel setup:
  - `WINE_DEFAULT_DEBUG_CHANNEL(vulkan);`
- Core pattern:
  - `PTR32` for 32-bit pointer fields
  - `DECLSPEC_ALIGN(8)` to preserve Vulkan-required alignment for 64-bit handles/sizes.
- Massive coverage of Vulkan structs and aliases:
  - Base/core (`VkInstanceCreateInfo32`, `VkDeviceCreateInfo32`, `VkMemoryAllocateInfo32`, etc.)
  - KHR/EXT/NV/ARM/QCOM/HUAWEI/VALVE/MSFT vendor/extension variants
  - Video codec std types (`StdVideo*32`)
  - Ray tracing / micromap / descriptor buffer / tensor / data graph / sync2 / maintenance feature families.
- Alias normalization examples:
  - `typedef VkAttachmentReference232 VkAttachmentReference2KHR32;`
  - Similar KHR/EXT aliasing repeated throughout.

### Dependencies
- Depends on Vulkan type universe and extension enums/types from Wine Vulkan headers.
- Depends on Wine portability macros/types (`PTR32`, `DECLSPEC_ALIGN`, Win32 types like `DWORD`, `BOOL`).
- This chunk itself has **type declarations only**; no callable thunks shown yet.

### Integration role
This is foundational schema for later thunk/conversion functions in the same generated file: conversion code will read/write these `*32` layouts when translating API calls and structure chains (`pNext`) between guest and host ABI/layouts.

### Risks
- ABI/layout drift risk when Vulkan XML updates and generated code is stale.
- High fragility around:
  - pointer-sized fields encoded as `PTR32`
  - alignment-sensitive 64-bit members
  - nested/union/pNext-heavy structures.
- Easy to break if manually edited (and edits would be overwritten by regeneration).
- Chunk ends mid-struct (`VkPhysicalDeviceVulkan14Features32`), so semantic completeness requires later chunks.

### Study notes
- Treat this file as generated artifact; investigate generator scripts for logic changes.
- Learn the naming convention:
  - `OriginalType` -> `OriginalType32` (32-bit mirror)
  - direct aliasing for KHR/EXT compatibility types.
- For debugging thunk bugs, focus on:
  - struct packing/alignment mismatches
  - `pNext` chain type coverage
  - size/count fields paired with `PTR32` pointers.
