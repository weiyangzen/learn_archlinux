## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/validation_object_device_methods.h` (chunk `00001/00003`)

- **Purpose**
  - Auto-generated virtual hook surface for `vvl::BaseDevice` covering Vulkan *device/queue/command* entry points.
  - Defines 3-phase interception methods per API (`PreCallValidate*`, `PreCallRecord*`, `PostCallRecord*`) used by validation layer chassis.

- **Important symbols / structure**
  - `PreCallValidate*` methods return `bool` and default to `false` (no validation error).
  - `PreCallRecord*` and `PostCallRecord*` default to no-op.
  - Signature pattern includes Vulkan params plus framework context objects:
    - `const ErrorObject&` for validate stage.
    - `const RecordObject&` for record stages.
  - Includes core Vulkan commands and many extension/KHR variants (often duplicated aliases).
  - File header explicitly says generated and “ONLY be included into `validation_object.h`”.

- **Configuration / compile-time gates**
  - Platform-guarded blocks such as `#ifdef VK_USE_PLATFORM_WIN32_KHR` for Win32 handle APIs.
  - Generation source is `layer_chassis_generator.py`; direct edits are intended to be overwritten.

- **Dependencies**
  - Vulkan C API types (`VkDevice`, `VkCommandBuffer`, `Vk*CreateInfo`, extension structs, etc.).
  - Validation framework types (`ErrorObject`, `RecordObject`, `vvl::BaseDevice` class context).
  - Inclusion contract with `validation_object.h`.

- **Integration role**
  - Acts as the common base interface that concrete validation components override selectively.
  - Enables chassis dispatch to run validation before calls and state tracking before/after calls without hard-coding per-check class behavior.

- **Risks / maintenance concerns**
  - **Generated-file trap:** manual edits will be lost.
  - **Silent pass-through risk:** default `false`/no-op means missed overrides can unintentionally disable checks.
  - **API growth pressure:** very large vtable-like surface (core + aliases + extensions) increases compile/runtime maintenance burden.
  - **Alias drift risk:** core and `KHR`/`EXT` variants require consistent override strategy to avoid uneven behavior.

- **Study notes**
  - Treat this as interface glue, not logic.
  - For real behavior, inspect subclasses overriding these hooks and chassis dispatch call sites.
  - For schema changes/new commands, inspect generator inputs and `layer_chassis_generator.py`.
  - This chunk ends mid-declaration (`PostCallRecordWaitForPresent2KHR`), so later chunks are needed for full file coverage.
