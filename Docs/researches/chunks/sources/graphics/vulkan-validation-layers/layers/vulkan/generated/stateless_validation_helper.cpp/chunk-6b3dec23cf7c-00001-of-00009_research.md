## CHUNK Notes: `stateless_validation_helper.cpp` (bytes 0–262144)

### Purpose
This generated source implements stateless validation helpers for Vulkan `pNext` chains, mainly for feature structs. In this chunk, the core logic is a very large `switch (header->sType)` that validates feature-struct members as legal `VkBool32` values.

### Important symbols / configuration
- `Context::IsDuplicatePnext(VkStructureType)`  
  Returns `true` for a small allowlist of `sType` values that may legally appear as duplicate `pNext` entries.
- `Context::ValidatePnextFeatureStructContents(...)`  
  Dispatches by `header->sType`, casts to the matching feature struct, and calls `ValidateBool32` for each boolean field.
- `Location`, `Struct::*`, `Field::*`  
  Used to build precise error locations for diagnostics.
- `is_const_param` gate  
  Validation in these cases is conditioned on `is_const_param`.
- Compile-time feature guards:
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS`
  - `#ifdef VK_USE_PLATFORM_ANDROID_KHR`
  - `#ifdef VK_USE_PLATFORM_SCREEN_QNX`

### Dependencies
- `stateless/stateless_validation.h` (Context class + validation helpers like `ValidateBool32`)
- `generated/enum_flag_bits.h`
- `generated/dispatch_functions.h`
- Vulkan SDK type system (`VkStructureType`, `VkBaseOutStructure`, many `VkPhysicalDevice*Features*` structs)

### Integration role
This file is part of Vulkan Validation Layers’ stateless path. It centralizes per-`sType` feature-struct field sanity checks so API entry-point validators can uniformly validate `pNext` chain contents and produce VUID-tagged diagnostics.

### Risks / maintenance concerns
- Generated-code coupling: edits must be made in `stateless_validation_helper_generator.py`, not here.
- Coverage drift risk: newly added Vulkan extensions/features must be reflected by generator inputs or validation silently lags spec growth.
- Large monolithic switch increases compile size and can make debugging/navigation harder.
- `VkBaseOutStructure*` is cast to concrete types based on `sType`; correctness depends fully on upstream `sType`/struct matching.

### Study notes
- Pattern is highly regular: `sType -> typed cast -> ValidateBool32(field...)`.
- Good anchor points for understanding behavior are:
  - duplicate-`pNext` policy in `IsDuplicatePnext`
  - `Location` path construction (`loc.pNext(...).dot(...)`)
  - conditional compilation blocks for beta/platform-specific extensions.
- This chunk is partial and ends mid-case (`VkPhysicalDeviceAccelerationStructureFeaturesKHR`), so additional validation cases/functions likely continue beyond this slice.
