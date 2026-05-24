## CHUNK: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp` (bytes 0-262144)

**Purpose**
This is a generated Vulkan layer “chassis” file: a large set of API entry-point wrappers that standardize validation flow around core Vulkan calls. It exposes layer metadata/extensions, then wraps each Vulkan command with validate/record/dispatch hooks.

**Important symbols and configuration**
- `kInstanceExtensions`, `kDeviceExtensions`: layer-exposed extension lists.
- `global_layer`: `VkLayerProperties` for the validation layer (`OBJECT_LAYER_NAME`, `VK_HEADER_VERSION_COMPLETE`).
- Exported layer enumeration functions:
  - `EnumerateInstanceVersion`
  - `EnumerateInstanceLayerProperties`
  - `EnumerateDeviceLayerProperties`
  - `EnumerateInstanceExtensionProperties`
  - `EnumerateDeviceExtensionProperties`
- Core wrapper pattern uses:
  - `vvl::GetDispatchInstance(...)` / `vvl::GetDispatchDevice(...)`
  - `ErrorObject`, `RecordObject`
  - `VVL_ZoneScoped` / `VVL_ZoneScopedN` profiling scopes
  - `intercept_vectors[InterceptId...]` dispatch slots
  - `ReadLock()` for validate, `WriteLock()` for pre/post record
- Error handling convention:
  - If any `PreCallValidate*` returns skip, wrapper returns early (`VK_ERROR_VALIDATION_FAILED_EXT` for `VkResult` APIs, `return` for `void` APIs).
  - `record_obj.result` set after dispatch for result-returning commands.
  - On `VK_ERROR_DEVICE_LOST` in several result paths, sets `vo->is_device_lost = true`.
- Optional GPU profiling integration:
  - `#if defined(VVL_TRACY_GPU)` and `TracyVkCollector::*`.

**Dependencies**
- Chassis/dispatch framework: `chassis/chassis.h`, `chassis/dispatch_object.h`, `chassis/validation_object.h`.
- Generated routing IDs: `generated/dispatch_vector.h`.
- Layer utility helpers: `utils/vk_layer_extension_utils.h`, `layer_options.h`.
- Profiling macros/helpers: `profiling/profiling.h`.
- Uses Vulkan types/enums and layer utility funcs (`util_GetLayerProperties`, `util_GetExtensionProperties`).

**Integration role**
This file is the central interception glue between Vulkan loader calls and the layer’s validation objects/underlying dispatch table. It does not implement validation logic itself; it orchestrates call sequencing, synchronization, and bookkeeping so specialized validation components can enforce rules.

**Risks / maintenance concerns**
- Generated artifact (`DO NOT EDIT`): manual edits will be overwritten; fixes belong in `layer_chassis_generator.py` or source templates.
- Extremely large wrapper surface means any generator bug propagates broadly.
- Correctness relies on `InterceptId*` mapping consistency with generated vectors.
- Locking strategy is pervasive; mistakes in lock mode or ordering would be high impact.
- High call-frequency wrappers can add measurable overhead (profiling/lock/loop cost).
- Chunk ends mid-file/mid-function, so full coverage (later APIs and teardown details) is not visible here.

**Study notes**
- Learn one canonical wrapper lifecycle and apply it everywhere:
  1. Acquire dispatch object
  2. `PreCallValidate*`
  3. `PreCallRecord*`
  4. Dispatch to next layer/driver
  5. `PostCallRecord*`
- For actual rule logic, inspect `ValidationObject` implementations, not this file.
- For routing and hook population, inspect `generated/dispatch_vector.h` and generator script.
